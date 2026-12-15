# Answers

Short name: `dep-alerts`

1. dep-alerts-Q1: **What to do.** A: update the lock file (`uv lock --upgrade-package` for `soupsieve` and `urllib3`), preflight green, the 9 alerts close. The alerts are in the dev group (docs build), not in the runtime dependencies.
2. dep-alerts-Q2: **Prevention.** A: only this fix; no new check.
Destination: running batch batch-02.
3. dep-alerts-Q3: **The 3 alerts left after the lock update** (`soupsieve`, alerts 8, 9, 10, which need Python 3.11.5 or later for their fix). The user: "abandonner 3.10 et 3.11". The project stops supporting Python 3.10 and 3.11; it then requires Python 3.12 or later and the lock holds one `soupsieve` version, so all 9 alerts close.
4. dep-alerts-Q4: **Split.** B: one CR. `dependency-alerts` both drops Python 3.10 and 3.11 (`requires-python`, classifiers, CI matrix, documentation, release notes, tests) and updates the lock file. The specification names every surface to change (the six surfaces of AGENTS.md).
5. dep-alerts-Q5: **Typing guideline line 46 ("Python 3.10+ typing").** A: leave it as is (checksummed copy from the registry; the typing style stays right on 3.12).
