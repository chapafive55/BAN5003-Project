# Weekly contribution log

Name: Gavin Chapa (data lead)

## 2026-11-29

Work completed:
- Reviewed Jonathan's fix for the 998 blank-category orders in `sql/01`, `sql/02` and `sql/03`. Tested it on synthetic Olist-shaped data in PostgreSQL 16, with missing categories stored both as blank text and as NULL: files 01 and 03 gave the same rows as an independently written fix, and the eligible and excluded totals in 02 matched. Approved it.
- Found that `requirements.txt` was saved as UTF-16 from Windows and pinned `pywinpty`, a Windows-only package that fails to install on Mac and Linux. Converted it to UTF-8 and limited `pywinpty` to Windows, keeping every version from the verified run.
- Rewrote README sections 2 (install from the pinned `requirements.txt` instead of re-freezing) and 3 (data load, expected row counts per SQL file, Stage 1 reconciliation). Added `docs/data_dictionary.md`.
- Tested a clean install from `requirements.txt` in GitHub Codespaces and ran the unit tests.

Review notes for Jonathan: run Kernel > Restart & Run All before the final commit (execution counts were out of order), and label the extra blank-category check cell (for example `# A02b`).

AI assistance: Claude Opus 5.5 (Anthropic), 2026-11-29. Used to review the SQL and the shared package, test the SQL on synthetic data, find the requirements problem, and draft README sections 2 and 3, the data dictionary and this log. I reviewed every change before committing. The numbers in the README come from the team's verified notebook run, not from AI.
