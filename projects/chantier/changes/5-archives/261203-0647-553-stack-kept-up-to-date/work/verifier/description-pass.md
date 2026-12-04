# CR-553 description pass (second)

Head: 8a74b971e81b734c7c6433ba4d70b800b6f12614 (`gh pr view 535 --repo gsemet/chantier --json body,title,headRefOid`;
worktree `git rev-parse HEAD` the same).
Base: 022626fa0dae255a3346b16ed67932465bf08ce6 (chantier/batch-33/cr-552-a-held-cr-reads-that-its-release-does-no).

Scope: the two points the first pass left open; every other claim of the description was judged matching in the first
pass at 8a74b97 and is carried from 8a74b97: body unchanged there (only these two passages were edited).

## Blast radius (the first pass's failed claim): now holds

Posted text: "The one other visible behaviour change is in a paused stack batch: the shape line no longer says `take stack`;
it says `parallel until 2 ready with a PR` with no stack standing, and `take stack at the next ready CR or merge` beside a
standing stack."

- Base, `git show 022626fa:skills/chantier/scripts/cli/src/chantier/stack_shape.py`, `next_step` checks no status:
  `if not stacked and len(forming(b_data)) >= FORMING: return "take stack"`; `if stacked and waiting: return "take stack"`;
  `if stacked: return "take stack at the next ready CR or merge"`; else `parallel until {FORMING} ready with a PR`.
  So a paused batch could print `take stack` in two cases.
- Head, `stack_shape.py` lines 19-28: `if stack_due(b_data): return "take stack"`; `if standing(b_data): return "take stack
  at the next ready CR or merge"`; else `parallel until ...`. `stacks.py:167`: `stack_due` returns [] when
  `d.status != "running"`; `standing` (`stacks.py:150`) is `any(x.stacked for x in chain(b_data))`, the base's `stacked`.
- Paused at head: no stack standing gives `parallel until 2 ready with a PR` (base: `take stack` when 2 formed); a stack
  standing gives `take stack at the next ready CR or merge` (base: `take stack` when a ready CR with a PR waited). The other
  paused cases print the same at both. The posted sentence states exactly these two cases.

## Test plan's tests box: now lists test_next_advice.py

Posted: "`test_stack_due.py`, the new `test_next_stack_upkeep.py`, `test_stack_shape.py`, `test_judge.py`,
`test_next_advice.py` (two constants), and the scenario's stack unit". `git diff 022626fa..HEAD --
skills/chantier/scripts/cli/tests/test_next_advice.py`: 4 lines, the two constants `STACK` and `LATER_STACK` (now carry
the PRs). Matches.

VERIFIED
