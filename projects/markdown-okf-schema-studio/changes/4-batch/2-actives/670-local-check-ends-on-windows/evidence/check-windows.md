# Evidence 1: `just check` on Windows

2026-12-23, the owner's Windows machine, worktree of CR-670 (base `ea6babe6` plus the uncommitted
change), Chromium installed, no `out/embed/host/`.

| Run | `node` first on `PATH` | Result | Total wall time |
| --- | --- | --- | --- |
| 1 | the scoop shim | `check: passed`, 18 steps | 839.7 s |
| 2 | the `node.exe` of fnm (`fnm exec -- just check`) | `check: passed`, 18 steps | 1043.8 s |

Run 2 shared the machine with the `just check` of another worktree.

`test_copilot_plugin_publish.py` is in `release-tests` (run 2: 901 passed). Run alone, its 22 tests
pass with each of the two `node` first on `PATH`.

`unit` in run 2: 8228 tests, 8161 pass, 0 fail, 66 skipped, 1 todo.

## Processes left

Run 1: a script followed the processes under `just` (135 seen). 5 s after the end it listed one as
still running, `blender.exe`. Nothing in the repository names Blender. It was gone when looked up
after the run. The script matched processes by parent id, which Windows reuses, so whether the check
started it is not established.

Run 2: the script followed only 7 processes (it lost the tree), so its "0 still running" proves
little. Instead, two minutes after the end, each `node`, `esbuild` and `chrome-headless-shell`
process alive was traced to its root shell. They formed two trees: one started before run 2, one
during it whose `esbuild` names the worktree of another change request. None came from run 1 or
run 2, and no process's command line or program path named this worktree.
