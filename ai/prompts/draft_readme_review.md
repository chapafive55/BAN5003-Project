# Review the README from a new teammate’s perspective

**Role:** Act as a first-time reader of our repository.  
**Context:** I’ll paste the README and the Stage 2 instructions. A teammate should be able to follow the README from a fresh clone.  
**Task:** Point out any setup step that assumes I already know something or have a tool or file configured.  
**Constraints:** Review the existing instructions only. Refuse to rewrite the README, invent a command, or claim you ran the project.  
**Output format:** Give a short list with the README section, what’s unclear, and what I need to verify or clarify myself.

## Original AI Response

- **Install:** The README includes a Bash activation command and mentions the PowerShell equivalent. Verify that a Windows teammate can identify which line to use and confirm that their active interpreter belongs to the new virtual environment.
- **Data load:** The README assumes the reader can obtain the course database settings and reach the PostgreSQL server. Verify that a new teammate knows where to get those settings and whether they need a VPN or another connection step.
- **Run the analysis:** The README asks the reader to select the virtual environment’s notebook kernel. Verify that the kernel appears in their editor after following the install instructions and that they can tell when the run finished successfully.

## Follow-up AI Response

| README section | What a new teammate may have to guess | What to verify |
|---|---|---|
| Install | Which activation instruction applies to their shell and how to confirm they are using the new virtual environment. | Ask a Windows teammate to follow the PowerShell path and confirm the interpreter and notebook kernel are from the same environment. |
| Data load | Where the grader gets the course database settings and whether that database is reachable from the environment running Python. | Check the local PostgreSQL path and any course-hosted path separately. Millie could install in Codespaces, but she needed her local environment to run against her local database. |
| Run the analysis | Which kernel to select and what to look for when the notebook finishes. | Check that a first-time reader can find the expected SQL row counts `[70255, 1, 32]` and locate `outputs/analysis_summary.csv` to confirm the final totals. |


## Human Review and Edits

**AI tool used:** OpenAI ChatGPT through Codex. The exact model version was not recorded.

We used the feedback to check the README against Millie’s independent test. She installed the pinned dependencies in a fresh Codespace, then ran the notebook locally because her PostgreSQL database was on her computer. That helped us distinguish a successful install from a successful database-backed run. Her local results matched the repo outputs.
