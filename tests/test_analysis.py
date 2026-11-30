"""Synthetic unit tests. These fixtures are NOT Olist findings."""
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
import pandas as pd
import matplotlib
matplotlib.use('Agg')
from src.analysis import validate_orders, rank_categories, verify_sql, save_results, plot_results


def fixture():
    rows = []
    # Same rates for B and C; C wins on volume. A wins overall.
    # D and E have same rate/count; D wins alphabetically. F is too small.
    for category, count, multi in [('A', 200, 180), ('B', 200, 160), ('C', 250, 200),
                                   ('D', 200, 100), ('E', 200, 100), ('F', 199, 199)]:
        for i in range(count):
            rows.append((f'{category}{i}', category, '2017-01-01', 2 if i < multi else 1, 100.0))
    return pd.DataFrame(rows, columns=['order_id', 'category', 'purchase_date', 'installments', 'payment_value'])


class TestAnalysis(unittest.TestCase):
    def test_rank_ties_threshold_and_exports(self):
        df = validate_orders(fixture())
        all_cats, ranks, top = rank_categories(df)
        self.assertEqual(ranks.category.tolist(), ['A', 'C', 'B', 'D', 'E'])
        self.assertEqual(top.category.tolist(), ['A', 'C', 'B'])
        self.assertEqual(ranks.installment_use_rate.tolist(), [90., 80., 80., 50., 50.])
        self.assertTrue(all_cats.loc[all_cats.category.eq('F'), 'installment_use_rate'].isna().all())
        expected = pd.DataFrame({'rank': [1,2,3,4,5], 'category': ['A','C','B','D','E'],
            'eligible_orders': [200,250,200,200,200], 'installment_orders': [180,200,160,100,100],
            'median_payment': [100.]*5, 'installment_use_rate': [90.,80.,80.,50.,50.]})
        audit = pd.DataFrame([{'eligible_orders': 1249, 'installment_orders': 939,
                              'delivered_orders_in_window': 1250, 'excluded_orders': 1}])
        summary = verify_sql(df, audit, expected, ranks)
        self.assertTrue(summary.loc[0, 'sql_python_agree'])
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            save_results(df, audit, all_cats, ranks, top, summary, root)
            plot_results(ranks, root)
            self.assertEqual(len(pd.read_csv(root/'outputs/top_three_categories.csv')), 3)
            self.assertTrue((root/'outputs/installment_rates.png').stat().st_size > 0)
            self.assertTrue((root/'outputs/volume_vs_installment_rate.png').stat().st_size > 0)

    def test_duplicate_rejected(self):
        raw = fixture()
        with self.assertRaisesRegex(ValueError, 'Duplicate'):
            validate_orders(pd.concat([raw, raw.iloc[:1]], ignore_index=True))

    def test_bad_payment_and_date_rejected(self):
        raw = fixture()
        raw.loc[0, 'payment_value'] = 0
        with self.assertRaisesRegex(ValueError, 'positive'):
            validate_orders(raw)
        raw = fixture()
        raw.loc[0, 'purchase_date'] = '2018-08-30'
        with self.assertRaisesRegex(ValueError, 'outside'):
            validate_orders(raw)

    def test_audit_mismatch_rejected(self):
        df = validate_orders(fixture())
        _, ranks, _ = rank_categories(df)
        with self.assertRaisesRegex(ValueError, 'audit count'):
            verify_sql(df, pd.DataFrame([{'eligible_orders': 1}]), ranks, ranks)

if __name__ == '__main__':
    unittest.main()
