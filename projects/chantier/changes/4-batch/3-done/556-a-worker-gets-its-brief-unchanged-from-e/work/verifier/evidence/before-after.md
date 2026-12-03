# Before and after, CR-556

Before: base ee292cad514415157529887a7c42a2b5d3b5027b (detached worktree at `work/scratch/base`, removed after).
After: head 1fbcdebb8f1e6bf789d6f35d3fcc4428738f0997 (the CR worktree).

| Pair | Before (base code and cards, head's test files) | After (head) |
| --- | --- | --- |
| `test_card_homes.py::test_every_starter_passes_the_brief_unchanged` | 7 of 9 fail: stack-driver.md, topics/retro-critic.md, topics/retro-route.md, chief-of-staff.md, topics/grill-specify.md, topics/grill-critic-steps.md, topics/demo.md (`brief[^.]*unchanged` not found) | 9 pass |
| `test_driver_prompt.py` (the `work:` assertions) | 3 fail: `[change]`, `[release]` (no `work:` line in the facts) and `test_a_round_prints_the_workers_line...` (the line after `folder:` is not `work:`) | pass |

Reproduce the before: `git -C <clone> worktree add --detach <scratch>/base ee292cad`; `git show 1fbcdebb:<test path> > <scratch>/base/<test path>` for the two files; in `<scratch>/base`: `uv run --locked --group dev pytest -q -p no:cacheprovider -rfE skills/chantier/scripts/cli/tests/test_card_homes.py::test_every_starter_passes_the_brief_unchanged skills/chantier/scripts/cli/tests/test_driver_prompt.py` -> `10 failed, 14 passed in 6.65s`.
Reproduce the after: same command in the CR worktree (plus `test_brief_bytes.py`) -> `44 passed in 18.74s`.
