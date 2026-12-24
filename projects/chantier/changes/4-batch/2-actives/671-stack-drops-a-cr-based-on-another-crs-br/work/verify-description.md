# CR-671 description check, PR 718
Result: VERIFIED (the posted body matches the diff and its stated facts have proof; 4 wording points)
Head: f214b49a456f56e8740d206f9c9b21dca5b223d9
failed: none
open: none

## As posted (f214b49)
- `gh pr view 718 --json body,headRefOid`: head f214b49a, unchanged. `diff` of the posted body and `work/pr-body.md`: one trailing empty line only.
- GraphQL `bodyHTML` (edited 2026-12-24T05:09:58Z): headings, lists, task list, `<details>` fold and `<cr>` in code spans render. No image.

## Against the diff (19ec4d0..f214b49)
- Deliverables and Changes match `git diff` of the CLI, `docs/`, the size limits (`TOPICS_TOTAL`, `REFERENCES_TOTAL`, `pruning-driver` brief) and the scenario. The SVG change is one phrase in `<desc>`. `stack` refuses a batch that is not a stack (`delivery.py`), so "series and parallel keep the previous behaviour" holds. An old `take` event with no `crs` reads as None (`EventRecord.__getattr__`), so the plain overdue rule applies.
- Autonomous decisions: the owner's ask for defaults is in `02-answers.md`; Q1-Q3 and the `crs` field are listed. No `issue:` line in `STATUS.md`.

## Stated facts and boxes
- "New or changed tests fail on the previous code": the base 19ec4d0 exported (`git archive`) to a temporary folder in the worktree, the head's tests laid over it, then removed. `pytest -c <export>/pyproject.toml --rootdir <export> -o pythonpath=skills/chantier/scripts/cli/src test_study_stack.py test_stack_due.py test_watch_stack.py test_next_stack_upkeep.py` -> `16 failed, 95 passed`. The failures are the new cases: the placed study and pruning CR in the chain, the release over a placed study, the `not in the chain:` lines, the unplaced-stack overdue rows, the watcher, and `take` recording `crs`. The scenario case: `evidence/scenario-before.md`, 331/337.
- "Local gates: none is asked": AGENTS.md (the PR's CI is the pre-push gate).
- "Evidence": `evidence/scenario-before.md` (HEAD 19ec4d0, unfixed, 331/337), `evidence/scenario-after.md` (337/337, 601.5 s); my run at f214b49 337/337 (`verify.md`).
- "Review": `chantier log CR-671`: `r3 inspector approved at 19ec4d0d...`, `r3 approved at 19ec4d0, committed as f214b49a`.
- "Verified": `verify.md`, claims 1-4.
- "CI green" unchecked: `gh pr checks 718`: every Ubuntu and Windows job passes (windows 2/2 completed 05:09:21Z, before the body was posted); macOS 1/2 and 2/2 still pending.
- Unit times: saved runs in the worktree's `scenario/results/`: 863.5 s unfixed (331/337), 718.9 s wall and 718.3 s unit (second run, 337/337), 601.5 s (third run).

## Wording
Wording: Known gaps: "718.3 s on an earlier run of this change" -> "718.9 s on an earlier run of this change"
Wording: Known gaps: "When a CR joins the due ones after a stack driver's take, the 30 minutes count" -> "When a CR that was already ready before a stack driver's take joins the due ones after it, the 30 minutes count"
Wording: Deliverables: "list the open study and pruning CRs with a PR that are not placed." -> "list the open study and pruning CRs with a PR that are not placed (not one held or parked, or waiting for such a CR)."
Wording: Deliverables: "or another CR becomes ready." -> "or another CR joins the due ones."
