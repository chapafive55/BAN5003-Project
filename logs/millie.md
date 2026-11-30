# Stage 2 Contribution Log — Millie Montes

**Date:** November 29, 2026  
**Role:** Communications Lead and Independent Reproducibility Reviewer

## Contributions

- Created a fresh GitHub Codespace and successfully installed the required dependencies.
- Independently executed all four unit tests, which passed.
- Identified a database connectivity limitation because my PostgreSQL database is hosted locally.
- Downloaded a fresh copy of the repository and configured it in Windows VS Code after encountering GitHub authentication issues.
- Resolved a PowerShell environment activation issue by directly using the virtual environment's Python executable.
- Successfully connected to the local Olist PostgreSQL database.
- Executed the complete Python notebook and regenerated all seven expected output files.
- Independently verified the final analytical results against the README.

## Verified Results

| Metric | Result |
|---|---:|
| Eligible orders | 70,255 |
| Multiple-installment orders | 47,586 |
| Overall installment-use rate | 67.73% |
| Qualifying categories | 32 |
| SQL and Python agreement | True |

## Verified Pilot Categories

| Category | Installment-use rate |
|---|---:|
| Watches and gifts | 83.89% |
| Office furniture | 83.47% |
| Home comfort | 83.21% |

## Reproducibility Findings

The project successfully ran from a fresh local ZIP copy using the README and minor Windows-specific adjustments. All expected numerical results matched, and all seven output files were generated. The notebook produced non-blocking Jupyter warnings but completed successfully.

## AI Disclosure

I used ChatGPT (GPT-6.2) on November 29, 2026, to assist with environment setup, troubleshooting, interpreting terminal output, and organizing this contribution log. I personally executed the commands and verified the results against the generated output files.
