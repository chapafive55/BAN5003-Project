# Pregrade Stage 2 against the rubric

**Role:** Act as a peer reviewer giving practice rubric feedback.  
**Context:** I’ll paste the rubric and the evidence we have, including the folder listing, run results, and commit history.  
**Task:** Identify where the submission has strong evidence, where it could lose points, and which two checks I should prioritize.  
**Constraints:** Base your feedback only on the evidence I supply. Mark anything you can’t verify. Refuse to generate results, write missing deliverables, or invent contribution evidence.  
**Output format:** Give one short row per rubric criterion and end with the two highest-priority checks.

## Original AI Response

| Criterion | Evidence and where points could be lost |
|---|---|
| Reproducibility (30 points) | The downloaded notebook ran in a fresh kernel and reproduced the five committed CSVs using an existing Python environment. A teammate’s end-to-end run after a fresh install from the pinned file was not verified in the evidence reviewed. |
| Analytical correctness (25 points) | The four tests passed, and the committed summary reports agreement between SQL and Python. The verified results were 70,255 eligible orders and 47,586 orders using multiple installments. |
| AI component (20 points) | The repo contains structured prompt drafts. Draft files alone do not show completed uses, original responses, or human review, and it is unclear whether debugging and review alone satisfy this criterion. |
| README (15 points) | All five required sections are present, including installation, SQL row counts, and where to find the results. A teammate’s run would help verify that the documented setup works as written. |
| Distributed Git history (10 points) | The history reviewed showed two contributor accounts and commits on one date. The logs provide additional evidence of individual work, but they do not establish that each member committed from their own account. |

**Highest-priority checks:** (1) Verify a teammate can install and run the entire project from a fresh clone using the README. (2) Confirm what the instructor accepts for the AI criterion and record the actual prompts and responses used.

## Follow-up AI Response

| Criterion | Evidence and remaining risk |
|---|---|
| Reproducibility (30 points) | Millie reported a fresh Codespace install using the README and a successful local run with matching numbers. Her database was local, so those were two separate checks. Confirm that the README explains the local connection path for a grader. |
| Analytical correctness (25 points) | The prior audit of the downloaded repository reproduced all five committed CSVs, and all four unit tests passed. The overall results were 70,255 eligible orders and 47,586 multiple-installment orders. This verifies the audited snapshot. |
| AI component (20 points) | The review records now include responses. The notebook debugging prompt still needs an actual error to diagnose, and human review, date, and model details should reflect what was actually done. Confirm which uses the instructor accepts for this criterion. |
| README (15 points) | All five sections are present, and the README maps the main results to notebook cells and output files. The most useful clarification is which environment can reach the course database. |
| Distributed Git history (10 points) | Millie opened two PRs under her account. Check their merge status and check each teammate’s actual commits on `main`. I can’t verify those from the evidence supplied for this follow-up. |

**Two priorities:** (1) Confirm Millie’s independent-test record is on `main` and that the local database setup is clear. (2) Complete the model, date, and human follow-up for the AI records actually used.


## Human Review and Edits

**AI tool used:** OpenAI ChatGPT through Codex. The exact model version was not recorded.

We used the rubric feedback to prioritize an independent run and document the evidence. Millie completed the setup and local run, reported that the numbers matched, and opened pull requests for her testing log and AI disclosure. The feedback also helped us identify which prompt records needed human review and model details.
