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
