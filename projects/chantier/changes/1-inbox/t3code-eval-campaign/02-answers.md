# Answers

Short name: `t3-eval`

Grilled by a Griller session in T3 Code, 2026-12-02, in French; recorded in English.

1. t3-eval-Q1: **What a T3 Code run proves.** A: the same as a Claude Desktop run. The owner: « Il faut effectivement porter le kit d'éval sur t3code. » The eval kit is ported to T3 Code: setup, the operator's runbook, and the audit, which reads the T3 Code run's transcripts (the steering session and the Drivers' threads) and fills the same checks, rails and scorecard as on Claude, plus the judge and the cost. A T3 Code run backs a release only with that full audit.

2. t3-eval-Q2: **What the operator does alone.** A: everything, as on Claude Desktop: the go after the plan, every merge of the sandbox (`sandbox.py merge`), every answer, the budget raise the README allows. Only on the sandbox and the PRs carrying the run's prefix; nothing on chantier's repository and nothing of the release.

3. t3-eval-Q3: **Who launches, and unattended runs.** A: the Chief of Staff launches the operator's session on the owner's yes, from T3 Code, remotely included (no desk needed, the Foreman campaign included). The run may go on overnight with no one watching; it stops by itself at the budget ceiling or at a block, and tells the owner.

4. t3-eval-Q4: **Spend ceiling.** A: the runbook's rules unchanged: opening budget $20, one raise to $30 on the first `budget:` ask, then a later `budget:` ask drops that CR to the trash. Past that, the run stops and counts as failed.

5. t3-eval-Q5: **A failed or half-run campaign.** A: the release waits. A failed or incomplete run does not count; it is fixed or run again, and the v0.16.0 release goes only on a complete run that passes (the audit and the judge). Nothing is published on a run that did not follow its runbook.

6. t3-eval-Q6: **The report and the claims afterwards.** A: as on Claude Desktop. The operator writes the report (`results/real-foreman-<date>-run<n>.md`, naming the host `t3code`) and fills `evals/results/claims-v0.16.0.md`, in a worktree of chantier's repository on its own branch, and opens the PR; merging that PR stays the owner's.

7. t3-eval-Q7: **Scope of the port.** C (not the recommended A): all the campaigns. The common kit (setup, the operator, the audit, the judge, the cost) and every campaign's runbook (`full`, `real-foreman`, `real-direct`, `claude-planted`, `ticket-summary`) run from T3 Code in this CR, real-foreman's modes included; the proving run before v0.16.0 is real-foreman in stack mode. `evals-rework` (host-named campaigns) stays a CR of its own.

8. t3-eval-Q8: **Claude Desktop after the port.** A: both hosts stay supported. Each runbook says, for each host-specific step (Auto-fix, the folder's trust, the 10-message limit, starting the Foreman), what to do on Claude Desktop and on T3 Code; the report names its host, and only runs of the same host compare line by line.

9. t3-eval-Q9: **Timing.** A: nothing is cut. The CR is meant to join batch-33; the v0.16.0 release (CR-524) waits for the whole port and then the real-foreman stack run, even if that goes past tonight.

10. t3-eval-Q10: **The untested T3 Code host rows.** A: the run puts them to the test. The report lists each T3 Code host row the run exercised: one done as the row says turns `proved`, with the report as its proof; one that fails is a finding, and the run fails when a runbook step cannot be done as the runbook says.

Grilled enough (2026-12-02, the owner): yes, after the full restatement. The Chief of Staff marks it for the running batch, has it specified and has it join.

Destination: running batch batch-33.
