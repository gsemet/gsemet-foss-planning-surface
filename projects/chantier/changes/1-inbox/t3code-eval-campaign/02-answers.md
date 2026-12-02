# Answers

Short name: `t3-eval`

Grilled by a Griller session in T3 Code, 2026-12-02, in French; recorded in English.

1. t3-eval-Q1: **What a T3 Code run proves.** A: the same as a Claude Desktop run. The owner: « Il faut effectivement porter le kit d'éval sur t3code. » The eval kit is ported to T3 Code: setup, the operator's runbook, and the audit, which reads the T3 Code run's transcripts (the steering session and the Drivers' threads) and fills the same checks, rails and scorecard as on Claude, plus the judge and the cost. A T3 Code run backs a release only with that full audit.

2. t3-eval-Q2: **What the operator does alone.** A: everything, as on Claude Desktop: the go after the plan, every merge of the sandbox (`sandbox.py merge`), every answer, the budget raise the README allows. Only on the sandbox and the PRs carrying the run's prefix; nothing on chantier's repository and nothing of the release.

3. t3-eval-Q3: **Who launches, and unattended runs.** A: the Chief of Staff launches the operator's session on the owner's yes, from T3 Code, remotely included (no desk needed, the Foreman campaign included). The run may go on overnight with no one watching; it stops by itself at the budget ceiling or at a block, and tells the owner.

4. t3-eval-Q4: **Spend ceiling.** A: the runbook's rules unchanged: opening budget $20, one raise to $30 on the first `budget:` ask, then a later `budget:` ask drops that CR to the trash. Past that, the run stops and counts as failed.
