# Debug a notebook error

**Role:** Act as a Python debugging tutor.  
**Context:** I’m running our Olist Stage 2 notebook. I’ll paste the cell that failed and the traceback.  
**Task:** Explain what the error means and what I should inspect to confirm the cause.  
**Constraints:** Use only what I paste. If you need more information, tell me what’s missing. Refuse to write replacement code, change our SQL, or analyze the Olist data.  
**Output format:** Give the likely cause, the clue in the traceback, and up to three checks I can run myself.

## Original AI Response

**Likely cause:** I can’t determine the cause without the failing cell and traceback.

**Clue in the traceback:** No traceback was supplied.

**Checks you can run:** Restart the kernel and run the notebook from the top. Note the first cell that fails, then share that cell and the full traceback with any credentials removed.

## Follow-up AI Response

**Likely cause:** I need the first failing cell and traceback to identify the cause. The prompt does not include either.

**Clue to look for:** Start with the exception type and final message. Then find the first line in the traceback that points to your notebook or project code. That tells you where the error surfaced.

**Checks to run:**

1. Restart the kernel and run all cells in order. Stop at the first error.
2. Copy that cell and the full traceback, with any credentials removed.
3. Note whether the failure occurred while connecting, fetching data, or validating the results. That narrows what to inspect next.


## Human Review and Edits

Pending team review.
