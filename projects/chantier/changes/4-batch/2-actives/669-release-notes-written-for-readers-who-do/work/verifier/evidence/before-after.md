# Before and after

No visible change (cards, topics, tests), so no screenshot. The pair is one command.

| What | Before (base `19ec4d0`) | After (head `f9eda22`) |
| --- | --- | --- |
| The updated `test_release_template_card.py` on the shipped cards | 4 failed, 10 passed (`test-base-19ec4d0.log`) | 14 passed (`test-head-f9eda22.log`) |

Reproduce, after: `uv run --no-sync --project <worktree> pytest <worktree>/skills/chantier/scripts/cli/tests/test_release_template_card.py -q -p no:cacheprovider`.

Reproduce, before: `git -C <worktree> archive 19ec4d0 skills docs config pyproject.toml` into an empty folder, copy the head's test file over the base's, run the same command on that copy.
