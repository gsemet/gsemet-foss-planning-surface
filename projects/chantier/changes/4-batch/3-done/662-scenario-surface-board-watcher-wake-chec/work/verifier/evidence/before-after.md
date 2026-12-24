# Before and after, CR-662

Before (base, origin/main): 312e962ae20e305a9d48601b5ddefb156d367c37. After (head):
7beae20767dbd51fb79bdaae9defa4fbf2c46f4b. Windows. The change cannot be seen on a page or in a
diagram, so there is no screenshot.

## Pair 1: the new cases of the watcher net test

- `net-test-base.log`: the head's `tests/test_watch_foreman.py` on the base sources, 4 failed and
  10 passed. `net-test-head.log`: the same cases at the head, 14 passed.
- Reproduce: `uv run --locked --group dev pytest skills/chantier/scripts/cli/tests/test_watch_foreman.py -k hubs_read_is_stale`.
  On the base, copy the head's test file first and import `STALE_CYCLES` from
  `chantier.forge.lines`, where the base defines it.

## Pair 2: a slow forge

- `slow-base.txt`: 399/413, 14 failed. `slow-head.txt`: 413/413.
- Reproduce: on a detached worktree, add `__import__("time").sleep(5)` as the first line of the
  `api graphql` branch of `scenario/fake_gh.py`, uncommitted, then
  `just scenario --unit surface-board --verbose` at each SHA, one after the other.
