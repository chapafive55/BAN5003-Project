# 1. Payment installment messaging pilot — Installment Strategy Team (IST)
The sponsor, Ana Silva (hypothetical Director of Payments at Olist), needs three product categories for a checkout installment-messaging pilot. We rank categories with at least 200 eligible delivered single-category orders with exactly one positive credit-card payment and at least one installment, purchased Oct 3, 2016–Aug 29, 2018 inclusive.

The verified Stage 2 analysis includes 70,255 eligible orders, of which 47,586 used multiple installments (67.73%). A total of 32 product categories met the minimum 200-order requirement.

The three highest-ranked categories are watches_gifts (83.89%), office_furniture (83.47%), and home_confort (83.21%). Rankings were independently verified using SQL and Python.

Stage 1 reported 71,253 eligible orders and 48,241 multiple-installment orders. Stage 2 excluded 998 additional orders with blank product categories, including 655 multiple-installment orders. Historical installment use does not establish conversion uplift from the proposed messaging pilot.

# 2. Install
Python 3.12 or newer. The verified run used Python 3.12.10, and a clean install from `requirements.txt` was tested in GitHub Codespaces on Python 3.14. From the repository root:
```bash
python -m venv .venv
source .venv/bin/activate          # Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```
`requirements.txt` pins the exact versions from the verified run (`pip freeze`). Install from it; do not regenerate it just to run the project. `pywinpty` is Windows-only, so it is marked to install on Windows only. Seeds are fixed at 42 (`np.random.seed(42)` and `random.seed(42)` in `src/analysis.py` and cell A01). The analysis is deterministic (no model, no train/test split), so no number depends on the seed.

# 3. Data load
All data comes from PostgreSQL, schema `olist` (tables `orders`, `order_items`, `products`, `order_payments` and `product_category_name_translation`). The SQL only reads. It creates and changes nothing.

**1. Connect.** Copy the template, then fill in the course database settings (or set `OLIST_DATABASE_URL` instead):
```bash
cp .env.example .env
```
`.env` is in `.gitignore`. Never commit it.

**2. Check the connection and row counts.** From the repository root with `.venv` active:
```bash
python -c "from src.analysis import load_sql_results; print([len(t) for t in load_sql_results()])"
```
Expected output: `[70255, 1, 32]`, the rows returned by files 01, 02 and 03.

**3. The SQL files.** The notebook runs all three in one read-only transaction (cell A02). Python reads the `.sql` files directly. No query text is stored in the notebook.

| File | Returns | Rows |
| --- | --- | ---: |
| `sql/01_eligible_orders.sql` | One row per eligible order: `order_id`, `category`, `purchase_date`, `installments`, `payment_value` | 70,255 |
| `sql/02_data_quality_checks.sql` | One audit row: exclusion counts and the eligible and multiple-installment totals | 1 |
| `sql/03_category_summary.sql` | Categories with 200+ eligible orders, ranked in SQL to cross-check the Python ranking | 32 |

To run one file on its own, open it in DBeaver or pgAdmin and execute it, or run `psql -f sql/01_eligible_orders.sql` with the same connection settings.

**4. Eligibility rules.** An order is eligible if it was delivered, was purchased Oct 3, 2016 through Aug 29, 2018, has exactly one payment record (a positive credit-card payment of at least one installment), and all of its items are in the same known product category. Our database stores missing product categories as blank text rather than NULL, so all three SQL files also exclude orders whose category is blank. Every column is defined in `docs/data_dictionary.md`.

**5. Reconciling with Stage 1.** The Stage 1 query counted a blank category as a real category. Excluding those orders is the only change in the eligible set (`outputs/analysis_summary.csv`, cell A05):

| | Stage 1 proposal | Blank-category orders removed | Stage 2 (verified) |
| --- | ---: | ---: | ---: |
| Eligible orders | 71,253 | 998 | 70,255 |
| Paid in two or more installments | 48,241 | 655 | 47,586 |
| Installment-use rate | 67.7% | | 67.73% |

Cell A05 prints "Stage 1 totals differ" because of this correction. That message is expected.

**6. Saved extract.** Cell A07 writes `data/eligible_orders.csv`, one row per eligible order and well under the 50 MB limit. Re-running the notebook overwrites it.

# 4. Run the analysis
In Codespaces, open `notebooks/01_installment_analysis.ipynb`, select the `.venv` Python kernel, then **Restart Kernel and Run All**. Alternatively, from the repository root after activating `.venv`:
```bash
python -m ipykernel install --user --name ist-stage2 --display-name 'Python (IST Stage 2)'
python -m jupyter nbconvert --to notebook --execute --inplace --ExecutePreprocessor.kernel_name=ist-stage2 --ExecutePreprocessor.timeout=600 notebooks/01_installment_analysis.ipynb
```
The notebook validates data, computes exact ranking ratios, applies the 200-order threshold, verifies all qualifying category results against SQL, then exports tables and charts. Ranking ties are resolved by descending eligible order count, then ascending category name. Median payment is the per-order payment amount (BRL). Rates are percentages; displayed rounding does not affect rankings.

Optional unit tests (synthetic data only): `python -m unittest discover -s tests -v`. Run these and the fresh-kernel notebook before committing. Unit tests do not prove the course SQL connection or live results.

# 5. Where results live
| Result | Notebook cell label | Output |
| --- | --- | --- |
| Data-quality exclusion checks | A02 | `outputs/data_quality_summary.csv` |
| Eligible and multiple-installment order totals | A03, A05 | `outputs/analysis_summary.csv` |
| Category statistics and rankings | A04 | `outputs/all_categories.csv`, `outputs/category_rankings.csv` |
| SQL/Python verification and Stage 1 differences | A05 | `outputs/analysis_summary.csv` |
| Stage 1 to Stage 2 reconciliation (998 blank-category orders) | A05 | `outputs/analysis_summary.csv` (`difference_from_stage1_*` columns), README section 3 |
| Three proposed pilot categories | A06 | `outputs/top_three_categories.csv` |
| Category rate chart and volume comparison | A07 | `outputs/installment_rates.png`, `outputs/volume_vs_installment_rate.png` |

The AI component must use verified numbers only. Save the actual five-part prompt, response, human edits, model/date and verification notes under `ai/prompts/`. Each contributor records their own work and AI assistance under `logs/`. This starter code was drafted with ChatGPT on 2026-11-29; record and review it under the course AI policy. README sections 2 and 3, `docs/data_dictionary.md` and the `requirements.txt` fix were drafted with Claude (Anthropic) on 2026-11-29 and reviewed by Gavin Chapa (see `logs/gavin.md`). Commit genuine individual work and review pull requests before merging. 
