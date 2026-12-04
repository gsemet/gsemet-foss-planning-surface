# Answers

Owner order (2026-12-02): « Corriges et refait un run. Il faut un support nickel de t3code ». Standing: no questions; every open point below is decided with the cautious default, taken for the owner.

- Q1 Scope: exactly the 8 points of the intent, nothing else; the audit's other checks and the scorecard rows keep their meaning.
- Q2 A check that a run cannot satisfy stays a FAIL; nothing is relaxed except the J1 final period, J5 stack merges, J14's reader and the two id readings named. No check is deleted.
- Q3 Stack-merge rule (J5): a merged PR is right when its base is the head branch of another PR of the batch, that PR is merged too, and the chain ends on the default branch in one merge commit set; anything else stays a FAIL.
- Q4 Audit cost call: in-process import of chantier (the audit already imports it), falling back to nothing (no fallback: a CLI that cannot run is a stop).
- Q5 T3 opening budget $30 in the real-foreman runbook table; other campaigns' budgets unchanged.
- Q6 The sandbox repository's workflow file is changed by the eval kit's reset/setup path only, never by hand on the forge.
- Q7 Tests: `just eval-dry-run` and a few parametrized tests on the new readers.

Grilled enough: yes, the owner's order and the run 6 report (PR 536) hold the facts; nothing left to ask.

- Q8 (taken for the owner) J5's proof of one stack merge: the PRs of the stack are merged with the same `mergedAt` to the second and the last one's base chain ends on the default branch; the Driver checks it against run 4's and run 6's forge data and says in the PR if it does not hold.
- Q9 (taken for the owner) The audit's start command becomes `uv run --no-sync --project <checkout> python evals/kit/audit.py ...`; the README says to check `uv sync --locked --check` first (exit 0) and that a stale venv is a stop.
- Q10 (taken for the owner) The stale uvx build refresh is `uvx --refresh --from <checkout> chantier --version`; the Driver proves it on this machine, and if it does not refresh, the CR stops and says so.
- Q11 (taken for the owner) On T3 Code the opening budget is $30 and the single raise is to $45; a second ask drops the CR, as before.
- Q12 (taken for the owner) `workflow_dispatch` plus the operator's `gh workflow run ci --ref <head branch>` once per head with no check after 5 minutes is enough; the runbook says so; sandbox only.
- Q13 (taken for the owner, from the critic) The CR is split in two. This CR keeps only the audit's readers: points 1 (store ids), 2 (J5), 3 (J14) and 5 (J1 final period) of the intent, with their dry-run cases and tests. Points 4 (the audit's start command and cost call), 6 (sandbox dispatch), 7 (stale uvx) and 8 (T3 budget) move to a new CR, "eval-t3-setup-sandbox-and-runbook"; Q4, Q5, Q6, Q9, Q10, Q11, Q12 move with them.
- Q14 (taken for the owner) J14 reads the end state only: each merged CR's worktree and branch are gone; a `cleanup:` line is not read; a worktree kept because its Driver has not ended is a FAIL with the reason named.
- Q15 (taken for the owner) If run 4's or run 6's forge data shows different `mergedAt` seconds within one stack merge, the Driver stops the CR and says so in the PR; J5 stays a FAIL for stack merges until the owner decides. The rule is Q8 with one wording: every PR of the stack is merged with the same `mergedAt` to the second, and the base chain of the last one ends on the default branch.
- Q16 (taken for the owner) This CR's dry-run cases stage their own data; none depends on the checkout's venv. It overlaps `2-backlog/P1/evals-rework` and `415-eval-operator-from-phone` on `audit.py` only for the readers named here; this CR's lines win and those items rebase after.
- Q17 (taken for the owner, 2026-12-02, after the Driver's proof of run 4's and run 6's forge data) J5 rule A: each merged PR's base is the head branch of another merged PR of the batch, the chain ends on the default branch, and the merges of one chain fall within 10 s of each other (run 4: 4 s over 5 PRs; run 6: 1 s). Two merges minutes apart still FAIL. The audit's text states the 10 s window.
