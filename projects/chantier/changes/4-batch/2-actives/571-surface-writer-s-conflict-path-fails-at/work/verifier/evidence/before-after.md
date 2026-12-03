# CR-571: before and after

Before: base `96d1a29478ff488ab9c7098c277f5a8caa1e9621` (origin/main, the merge base), in a detached worktree removed at the end. After: pushed head `6aad16b9ce100fb58b15258f9cf1dd3020a4200b`. Windows 11, git 2.56.0.windows.4, throwaway repositories and surfaces only.

| Pair | Files | Shows | Reproduce |
| --- | --- | --- | --- |
| Writer tests | `base-writer-tests.txt`; head run in `../../verify.md` | the head's 2 writer test files: 8 failed on the base, 24 passed at the head | in the base worktree, copy the head's `test_writer_cycle.py` and `test_writer_unmerged.py`, then `uv run --locked --group dev pytest -q <both>` |
| Each fix taken out | `fix-taken-out.txt`, `mutate.py` | with one fix removed at the head, its test fails | `python mutate.py <worktree at head>` |
| Cycle by cycle | `probe-cycles.txt`, `test_probe_cycles.py` | base: markers on the origin at cycle 3, `synced`; head: `blocked (unmerged)`, no markers | copy the probe into `skills/chantier/scripts/cli/tests/` of a worktree at each SHA, `pytest -s` |
| Scenario case with a 6 s sleep | `scenario-forced-sleep.txt` | base 6/8 with exit 128; head 9/9 | `work/scratch/one_case.py <run_scenario.py> <scenario folder> <out> base` or `head`, then `uv run --locked python <out> --unit surface-board` |

Head only: `scenario-repeats.txt` (`repeat.py`), `scenario-failure-branches.txt` (`branches.py`), `flow-publish.txt`, `flow-unpublished.txt`, `flow-stop.txt` (`hand.py`, `stopboard.py`), `probe-edges.txt` (`test_probe_edges.py`).

No screenshot: nothing visual changes.
