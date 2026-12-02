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

## Open points of the specification, decided by the Chief of Staff (the owner said "Stop les questions"; cautious defaults, taken for the owner, 2026-12-02)

11. t3-eval-Q11: **How the audit reaches the T3 store reader.** A: the audit runs in the root project's environment, as `quiz.py` and the dry run do: the runbooks' audit command becomes `uv run --project <this checkout> python evals/kit/audit.py ...`. The audit carries no second copy of the store reading.

12. t3-eval-Q12: **How the owner is told when an unattended run stops.** A: the operator ends its turn with one line saying why (its last message in its thread, naming the run, the workspace, the reason and the budget spent), and the launching Chief of Staff, which watches that thread, tells the owner at once. No other channel is built in this CR.

13. t3-eval-Q13: **What is "complete".** A: a CR dropped to the trash after a second `budget:` ask makes the run incomplete (it does not count for the release). A judge row `not run` (a CR with no hidden test) is not a failure and does not make the run incomplete, as the evals README says.

14. t3-eval-Q14: **Where a host row's `proved` mark goes.** A: in the operator's report PR, the same PR as the report and `claims-v0.16.0.md`: the mark sits next to its proof, and the owner merges one PR. The operator runs `just check` in that worktree before the PR, since the host file is under `skills/`.

15. t3-eval-Q15: **The preparation on T3 Code.** A: the owner's yes to launch covers the Chief of Staff running the whole preparation, `sandbox.py reset --yes` included, but only on the eval sandbox that `sandbox.py` names on its first line, after reading the plan it prints (it refuses a repository that is not a chantier eval sandbox). Never on chantier's own repository; a plan that names anything else stops the launch.

## Points of the spec critic, decided by the Chief of Staff (cautious defaults, taken for the owner, 2026-12-02)

16. t3-eval-Q16: **CR-524 and `claims-v0.16.0.md`.** A: the operator's report PR is the only writer of `evals/results/claims-v0.16.0.md`. CR-524 (the release) no longer writes "no eval ran": it waits for this CR and for the proving run, and takes the claims file from the operator's merged PR (the owner's word of 2026-12-02 supersedes card-release-Q1 « B. Aucun avant »). A note on CR-524 says so; this CR's spec changes nothing of CR-524's folder.

17. t3-eval-Q17: **This CR and `evals-rework`.** A: this CR does not port `ticket-summary` (the owner's answers of 2026-11-15 in `evals-rework` delete it with its kit and setup case; it is also the only campaign no release needs), and it names its report and claims files as `main` has them today (`results/<campaign>-<date>-run<n>.md`, `results/claims-v0.16.0.md`). `evals-rework` stays its own CR and rebases on this one when it is taken. The campaigns ported here are `real-foreman`, `real-direct`, `full` and `claude-planted`. This narrows Q7's "all the campaigns" by the one campaign the owner already decided to delete.

18. t3-eval-Q18: **One CR, not three.** A: kept as one CR, as the owner chose (Q7 C, Q9 "nothing is cut"): the port is meant to land whole before the proving run. The Driver may work the audit, the dry run, `setup.py`, the runbooks and the docs in parallel through its workers. If the CR blocks on rounds it stays in the batch and the rounds rule applies.

19. t3-eval-Q19: **No change to the CLI.** A: the clause that allows a public name in `costs/t3code.py` is deleted: the names the audit needs are already public (`T3Store`, `open_store`, `StoreError`, `Part`, `Task`, `store_dir`). This CR changes nothing under the CLI's `src/`; if the implementer finds it must, it stops and says so (the long gate and the tests are then owed by AGENTS.md).

20. t3-eval-Q20: **The main checkout during a run.** A: AGENTS.md says the main checkout does not change during an eval. The Chief of Staff starts the proving run only when no PR of any batch of this machine's chantier checkout can merge meanwhile: batch-33 holds no other open PR to merge, and the owner merges nothing on chantier's repository until the run ends. The launch checks `status` first and states this in its yes ask. The report PR is merged only after the run.

21. t3-eval-Q21: **How the stop of an unattended run reaches the owner.** A: the host rows relied on are `run-watcher` (the Chief of Staff's 30-minute scheduled check, which reads the operator's thread with `t3_thread_read`) and `message-session`, all `untested` today; the run puts them to the test (Q10). A stop that the Chief of Staff did not notice at its next check is a step not done as the runbook says: the run fails.
