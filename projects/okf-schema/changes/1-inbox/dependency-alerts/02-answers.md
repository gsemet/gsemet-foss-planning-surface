# Answers

Short name: `dep-alerts`

1. dep-alerts-Q1: **What to do.** A: update the lock file (`uv lock --upgrade-package` for `soupsieve` and `urllib3`), preflight green, the 9 alerts close. The alerts are in the dev group (docs build), not in the runtime dependencies.
2. dep-alerts-Q2: **Prevention.** A: only this fix; no new check.
Destination: running batch batch-02.
