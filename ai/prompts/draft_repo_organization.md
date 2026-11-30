# Check how the files are organized

**Role:** Act as a repo organization reviewer.  
**Context:** I’ll paste our current folder tree and the Stage 2 folder requirements.  
**Task:** Tell me which required files and folders are visible, which are missing, and which you can’t verify from the listing.  
**Constraints:** Refuse to create files, move anything, or assume that an existing file contains the required work.  
**Output format:** Use a table with three columns: requirement, what you can see, and what I should check.

## Original AI Response

| Requirement | What I can see | What you should check |
|---|---|---|
| Data and setup | `data/`, `.env.example`, and `.gitignore` are present. The reviewed snapshot had a folder marker in `data/`. | Confirm the README makes clear how the extract is regenerated and what database access is required. |
| SQL and analysis | `sql/` contains three SQL files. `src/`, `notebooks/`, and `tests/` are present. | File names alone cannot verify that the code runs or that the queries use matching eligibility rules. |
| Results | `outputs/` contains CSV tables and charts. | Check that a fresh run regenerates the same results. |
| Installation and instructions | `README.md` and `requirements.txt` are present. | Verify the dependencies install in a new environment by following the README. |
| AI documentation and contributions | `ai/prompts/` contains prompt drafts, and `logs/` contains teammate logs. | Confirm each prompt actually used has its original response, model details, date, and reviewer notes. Check Git history separately for each teammate’s contributions. |

## Follow-up AI Response

| Requirement | What I can see | What I should check |
|---|---|---|
| Setup and data | `README.md`, `requirements.txt`, `.env.example`, `.gitignore`, and `data/` are present. The audited snapshot had only a marker in `data/`. | Confirm the README makes it clear that the notebook generates `data/eligible_orders.csv` from the SQL queries. |
| Analysis and tests | There are three committed SQL files, a Python module in `src/`, a notebook in `notebooks/`, and tests in `tests/`. | Confirm that `main` contains the final notebook and that all cells run in order. |
| Results | `outputs/` contains five CSV tables and two charts. | Compare regenerated tables with the committed files, especially the overall summary and the top-three table. |
| Documentation | `docs/` contains the data dictionary, and `logs/` contains contribution records. | Check that the dictionary matches the current columns and that each teammate records what they actually did. |
| AI records | `ai/prompts/` contains the prompt and response drafts. | Check the execution date, model details, and actual human follow-up for each record you submit. A directory listing cannot verify those details. |


## Human Review and Edits

**AI tool used:** OpenAI ChatGPT through Codex. The exact model version was not recorded.

We used the organization feedback to check where each artifact belonged. We kept the notebook’s tables and charts in `outputs/` and the AI review records in `ai/prompts/`. We updated the three review records with follow-up answers and removed the two debugging drafts from the current prompt folder.
