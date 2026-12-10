# CR-591: before and after

Before: base `99d463ebf37c3118f08e0aebf7eef09e6cbe1448` (detached worktree under `work/scratch/b`,
removed at the end). After: head `57ef230d661f05a8f93a0013dcab2a160de4648a`. Windows. Home paths
are written `<home>` by `../run.py`.

| Pair | Shows | Reproduce |
| --- | --- | --- |
| `test-base.txt` / `test-head.txt` | the new test: 5 failed on the base's `hub/watch.py`, 5 passed at the head | the head's `test_watch_stream.py` copied into the base worktree, `PYTHONPATH` on the base's `src` (`import-base.txt` proves which module is imported), then the same test at the head |
| `probe-ask-base.txt` / `probe-ask-head.txt` | the watcher's `forge check` lines, 13 cases | `../probe_ask.py` run as a test file in the base worktree's tests folder, `PYTHONPATH` on each `src` |
| `probe-surface-entry.txt` (one file, both) | `surface_entry`: head 0 missed, base 441 missed, in 20 s | the CR's `evidence/probe_surface_entry.py <scratch> head=<run_scenario.py> base=<run_scenario.py>` |

After only: `scenario-surface-board.txt` (395/395 at the head). Static: `scenario-ast.txt`.
No UI, so no screenshot.
