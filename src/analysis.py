"""Descriptive analysis of the Olist installment messaging pilot."""
from pathlib import Path
from fractions import Fraction
import random
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

SEED = 42
MIN_ORDERS = 200
STAGE1_ORDERS = 71253
STAGE1_INSTALLMENT_ORDERS = 48241
ROOT = Path(__file__).resolve().parents[1]
np.random.seed(SEED)
random.seed(SEED)


def load_sql_results(root=ROOT):
    """Execute committed SQL files in one read-only database snapshot."""
    import os
    import psycopg2
    from dotenv import load_dotenv
    load_dotenv(root / '.env')
    # Use standard libpq environment variables, or a course-provided DSN.
    dsn = os.getenv('OLIST_DATABASE_URL')
    if not dsn and not all(os.getenv(k) for k in ('PGHOST', 'PGDATABASE', 'PGUSER')):
        raise RuntimeError('Configure .env with your course database connection details.')
    conn = psycopg2.connect(dsn or '', connect_timeout=15)
    try:
        conn.set_session(readonly=True, isolation_level='REPEATABLE READ')
        with conn:
            with conn.cursor() as cur:
                results = []
                for name in ('01_eligible_orders.sql', '02_data_quality_checks.sql', '03_category_summary.sql'):
                    cur.execute((root / 'sql' / name).read_text(encoding='utf-8'))
                    results.append(pd.DataFrame(cur.fetchall(), columns=[c.name for c in cur.description]))
        return tuple(results)
    finally:
        conn.close()


def validate_orders(raw):
    """Fail visibly on invalid or duplicated rows rather than silently cleaning."""
    df = raw.copy()
    required = ['order_id', 'category', 'purchase_date', 'installments', 'payment_value']
    if not set(required).issubset(df.columns):
        raise ValueError('Missing required columns: ' + str(set(required) - set(df.columns)))
    if df.empty or df[required].isna().any().any():
        raise ValueError('Extract is empty or contains missing required values.')
    if df['order_id'].duplicated().any():
        raise ValueError('Duplicate order IDs: investigate joins before continuing.')
    for col in ('order_id', 'category'):
        if df[col].astype(str).str.strip().eq('').any():
            raise ValueError(f'Blank {col} detected.')
    df['purchase_date'] = pd.to_datetime(df['purchase_date'], errors='raise')
    if not df['purchase_date'].between('2016-10-03', '2018-08-29').all():
        raise ValueError('Purchase date outside proposal window.')
    for col in ('installments', 'payment_value'):
        df[col] = pd.to_numeric(df[col], errors='raise')
        if not np.isfinite(df[col]).all():
            raise ValueError(f'Non-finite {col} detected.')
    if not ((df['installments'] >= 1) & (df['installments'] % 1 == 0)).all():
        raise ValueError('Installments must be positive integers.')
    if not (df['payment_value'] > 0).all():
        raise ValueError('Payment values must be positive.')
    df['uses_installments'] = df['installments'] > 1
    return df


def rank_categories(df):
    """Rank qualifying categories by exact rate, then count, then name."""
    all_categories = df.groupby('category', as_index=False).agg(
        eligible_orders=('order_id', 'size'),
        installment_orders=('uses_installments', 'sum'),
        median_payment=('payment_value', 'median'),
    )
    # Rate is only reported for categories satisfying the proposal's threshold.
    all_categories['qualifies'] = all_categories['eligible_orders'] >= MIN_ORDERS
    qualified = all_categories.loc[all_categories['qualifies']].copy()
    if len(qualified) < 3:
        raise ValueError('Fewer than three qualifying categories; review the extract.')
    # Fractions ensure ties are resolved using exact, unrounded ratios.
    qualified['_ratio'] = [Fraction(int(n), int(d)) for n, d in zip(
        qualified['installment_orders'], qualified['eligible_orders'])]
    qualified = qualified.sort_values(['_ratio', 'eligible_orders', 'category'],
                                      ascending=[False, False, True]).reset_index(drop=True)
    qualified['installment_use_rate'] = [float(x * 100) for x in qualified['_ratio']]
    qualified = qualified.drop(columns=['_ratio', 'qualifies'])
    qualified.insert(0, 'rank', range(1, len(qualified) + 1))
    all_categories = all_categories.merge(qualified[['category', 'installment_use_rate']],
                                          on='category', how='left', validate='one_to_one')
    return all_categories, qualified, qualified.head(3).copy()


def verify_sql(df, audit, sql_rankings, rankings):
    """Verify Python totals/ranks against independently calculated SQL results."""
    if len(audit) != 1:
        raise ValueError('Expected exactly one audit summary row.')
    counts = audit.iloc[0]
    if int(counts['eligible_orders']) != len(df):
        raise ValueError('SQL audit count disagrees with extract. Investigate join multiplicity.')
    if int(counts['installment_orders']) != int(df['uses_installments'].sum()):
        raise ValueError('SQL and Python multiple-installment totals disagree.')
    if int(counts['delivered_orders_in_window']) != int(counts['eligible_orders']) + int(counts['excluded_orders']):
        raise ValueError('SQL audit population does not reconcile.')
    for col in ('rank', 'category', 'eligible_orders', 'installment_orders'):
        if sql_rankings[col].tolist() != rankings[col].tolist():
            raise ValueError(f'SQL and Python disagree on {col}.')
    for col in ('median_payment', 'installment_use_rate'):
        np.testing.assert_allclose(sql_rankings[col].astype(float), rankings[col].astype(float),
                                   rtol=1e-10, atol=1e-8, err_msg=f'SQL vs Python: {col}')
    return pd.DataFrame([{
        'eligible_orders': len(df),
        'installment_orders': int(df['uses_installments'].sum()),
        'overall_installment_use_rate': 100 * df['uses_installments'].mean(),
        'qualifying_categories': len(rankings),
        'stage1_eligible_orders': STAGE1_ORDERS,
        'stage1_installment_orders': STAGE1_INSTALLMENT_ORDERS,
        'difference_from_stage1_eligible': len(df) - STAGE1_ORDERS,
        'difference_from_stage1_installments': int(df['uses_installments'].sum()) - STAGE1_INSTALLMENT_ORDERS,
        'sql_python_agree': True,
    }])


def save_results(df, audit, all_categories, rankings, top_three, summary, root=ROOT):
    """Save verified data and results using paths relative to the repository."""
    data, out = root / 'data', root / 'outputs'
    data.mkdir(exist_ok=True, parents=True)
    out.mkdir(exist_ok=True, parents=True)
    df.drop(columns='uses_installments').to_csv(data / 'eligible_orders.csv', index=False)
    for name, table in [('data_quality_summary', audit), ('analysis_summary', summary),
                        ('all_categories', all_categories), ('category_rankings', rankings),
                        ('top_three_categories', top_three)]:
        table.to_csv(out / f'{name}.csv', index=False)


def plot_results(rankings, root=ROOT):
    """Export two reproducible charts based only on verified rankings."""
    out = root / 'outputs'
    out.mkdir(exist_ok=True, parents=True)
    top = rankings.head(10).iloc[::-1]
    fig, ax = plt.subplots(figsize=(10, 6))
    bars = ax.barh(top['category'], top['installment_use_rate'],
                   color=['#315B85' if r <= 3 else '#AAB5BF' for r in top['rank']])
    ax.bar_label(bars, labels=[f'{v:.1f}%' for v in top['installment_use_rate']], padding=3)
    ax.set(xlim=(0, 110), xlabel='Eligible orders using multiple installments (%)',
           title='Top qualifying Olist categories by installment use')
    ax.spines[['top', 'right']].set_visible(False)
    fig.tight_layout()
    fig.savefig(out / 'installment_rates.png', dpi=200, bbox_inches='tight')
    plt.close(fig)
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.scatter(rankings['eligible_orders'], rankings['installment_use_rate'], alpha=.65, label='Qualifying categories')
    top3 = rankings.head(3)
    ax.scatter(top3['eligible_orders'], top3['installment_use_rate'], color='#C45C32', label='Top three', zorder=3)
    for row in top3.itertuples():
        ax.annotate(str(row.rank), (row.eligible_orders, row.installment_use_rate), xytext=(5, 5), textcoords='offset points')
    ax.set(xlabel='Eligible order count (log scale)', ylabel='Installment-use rate (%)', xscale='log',
           title='Installment use versus category order volume', ylim=(0, 105))
    ax.legend()
    fig.tight_layout()
    fig.savefig(out / 'volume_vs_installment_rate.png', dpi=200, bbox_inches='tight')
    plt.close(fig)
