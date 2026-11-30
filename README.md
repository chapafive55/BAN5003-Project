# 1. Payment installment messaging pilot — Installment Strategy Team (IST)
The sponsor, Ana Silva (hypothetical Director of Payments at Olist), needs three product categories for a checkout installment-messaging pilot. We rank categories with at least 200 eligible delivered single-category orders with exactly one positive credit-card payment and at least one installment, purchased Oct 3, 2016–Aug 29, 2018 inclusive.

The verified Stage 2 analysis includes 70,255 eligible orders, of which 47,586 used multiple installments (67.73%). A total of 32 product categories met the minimum 200-order requirement.

The three highest-ranked categories are watches_gifts (83.89%), office_furniture (83.47%), and home_confort (83.21%). Rankings were independently verified using SQL and Python.

Stage 1 reported 71,253 eligible orders and 48,241 multiple-installment orders. Stage 2 excluded 998 additional orders with blank product categories, including 655 multiple-installment orders. Historical installment use does not establish conversion uplift from the proposed messaging pilot.

# 2. Install
From the repository root in GitHub Codespaces (Bash):
```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.in
python -m pip freeze > requirements.txt
```
The provided `requirements.in` is a dependency bootstrap list, not the required pinned `requirements.txt`. Generate and commit `requirements.txt` from the team's actual working environment. For subsequent clean environments, use `python -m pip install -r requirements.txt` instead of installing from `requirements.in`. The analysis was executed and verified using Python 3.12.10. NumPy and Python seeds are 42; no stochastic model or train/test split is used.

# 3. Data load
Copy `.env.example` to `.env` only if you do not already have a configured environment. Fill in the actual course PostgreSQL credentials (or use the course DSN as `OLIST_DATABASE_URL`). Keep `.env` private; never commit credentials. Use any required course VPN or SSL configuration. SQL files are PostgreSQL and assume the `olist` schema and table/column names in the Stage 1 proposal. The notebook executes all three SQL files through psycopg2 in a read-only repeatable-read transaction.

- `sql/01_eligible_orders.sql`: one row per eligible order; explicit inclusive proposal date window.
- `sql/02_data_quality_checks.sql`: overlapping exclusion flags scoped to delivered orders in the window, eligible and multiple-installment totals. Previous quality-check counts may not share this scope.
- `sql/03_category_summary.sql`: independent SQL calculation of qualifying category statistics and rankings.

The final extract is saved to `data/eligible_orders.csv` after verification. Check its size before committing; if over 50 MB, add that exact file to `.gitignore` and document this regeneration process. Confirm permission to share even small course data with repository collaborators. The notebook prints the observed counts and differences from Stage 1; resolve unexplained differences and record the final counts here before submission.

Stage 2 validation confirmed 70,255 eligible orders and 47,586 multiple-installment orders, representing a 67.73% installment use rate. The analysis excluded 998 additional orders with blank product categories compared with Stage 1, including 655 multiple-installment orders. All three SQL queries were updated to apply consistent category eligibility rules. SQL and Python verification passed, with 32 product categories meeting the minimum 200-order requirement. 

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
| Three proposed pilot categories | A06 | `outputs/top_three_categories.csv` |
| Category rate chart and volume comparison | A07 | `outputs/installment_rates.png`, `outputs/volume_vs_installment_rate.png` |

The AI component must use verified numbers only. Save the actual five-part prompt, response, human edits, model/date and verification notes under `ai/prompts/`. Each contributor records their own work and AI assistance under `logs/`. This starter code was drafted with ChatGPT on 2026-11-29; record and review it under the course AI policy. Commit genuine individual work and review pull requests before merging. 
