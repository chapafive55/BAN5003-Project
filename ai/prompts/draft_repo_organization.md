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

## Human Review and Edits

Pending team review.

