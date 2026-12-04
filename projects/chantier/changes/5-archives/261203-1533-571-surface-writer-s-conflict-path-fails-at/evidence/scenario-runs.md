# `surface_writer` alone, round 1 (uncommitted worktree on base 4e5c55ff)

Windows 11, git 2.56.0.windows.4, 2026-12-03. Each run is a copy of `scenario/run_scenario.py`
whose `surface-board` unit runs `surface_writer` only, built by `work/scratch/one_case.py` (the
copies were removed after the runs; the generator stays). Run as
`uv run --locked python <copy> --unit surface-board`, throwaway workspaces only.

| copy | sleeps | runs | result |
| --- | --- | ---: | --- |
| head's case | none | 5, one at a time | 5 of 5 ok, 9/9 checks, 17.2 to 18.6 s |
| head's case | 6 s after the surface's commit, 6 s after the clone's push | 1 | ok, 9/9, 28.8 s |
| base's case (`git show 4e5c55ff:scenario/run_scenario.py`) | 6 s between the clone's push and the surface's write | 1 | FAIL 6/8: `writer: synced, pushed 13:42 ['arrived@1']`, then `CalledProcessError: ... 'rebase', '--continue'] returned non-zero exit status 128` |
| head's case, `git rebase origin/main` replaced by `git rebase HEAD` (a rebase that does not stop) | none | 1 | FAIL 8/9, as designed: `the scripted git rebase origin/main stops on the conflict — exit 0: Current branch main is up to date.`; no CalledProcessError, the resumption check skipped |

The base copy ran against the worktree's CLI (no second checkout was made); its failure is the
case's own ordering, before any writer code differs.

Not done in round 1: the 20 one-at-a-time and 48 six-in-parallel runs of the spec's evidence
item 3.
