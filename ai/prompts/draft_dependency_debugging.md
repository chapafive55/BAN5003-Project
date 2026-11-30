# Debug a dependency install issue

**Role:** Act as a Python environment troubleshooting tutor.  
**Context:** I’m installing from our existing `requirements.txt`. I’ll paste my OS, Python version, command, and any error output.  
**Task:** Help me tell whether the issue is the active environment, Python version, or a platform-specific dependency.  
**Constraints:** If the output doesn’t establish the cause, say what would help verify it. Refuse to invent package versions or rewrite `requirements.txt`.  
**Output format:** List the likely issue, the evidence for it, and the next check I should run.

## Original AI Response

**Likely issue:** I can’t distinguish an environment issue, an incompatible Python version, or a platform-specific dependency from the information supplied.

**Evidence:** No operating system, Python version, install command, or error output was supplied.

**Next check:** Confirm which Python interpreter the terminal is using. Share your operating system, Python version, exact install command, and the first package or error that pip reports.

## Follow-up AI Response

**Likely issue:** In Millie’s reported test, package installation succeeded. The issue was connecting a cloud Codespace to PostgreSQL running on her own computer.

**Evidence:** Millie installed the pinned dependencies by following the README. She reported that the analysis ran successfully after she switched to her local setup. If the connection is configured as `localhost`, that means the machine running the notebook. In a Codespace, it refers to the Codespace itself.

**Next check:** Confirm which machine runs the notebook and which machine hosts PostgreSQL. If the database is local, test the connection from the local virtual environment. If you get a package install error in a different run, capture your OS, Python version, exact install command, and the first pip error before changing a dependency.


## Human Review and Edits

Pending team review.
