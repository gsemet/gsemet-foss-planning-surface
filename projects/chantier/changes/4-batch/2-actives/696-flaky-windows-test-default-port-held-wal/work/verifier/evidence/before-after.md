# Before and after: CR-696

Before: base `2bcd978`. After: head `2e01340`. Windows 11, 16 logical processors, CPU at 100 percent from other work. No screenshot: a test-only change, nothing to see.

Interference: a separate Python process with 5 threads, each binding `127.0.0.1` port 0, holding it 0.3 s, closing it and taking another (at least 4 held at a time; about 16 ports a second).

Command of every run, in a detached worktree at the SHA: `just test -k default_port_held` (5 cases).

| Pair | Before `2bcd978` | After `2e01340` |
|---|---|---|
| 20 runs under the interference | 20 runs red; 44 case failures, 56 passes; port taken 1 to 5 above the expected one | 20 runs green; 100 case passes, 0 failures |

Wrong walk at the head (`last += 1` changed to `last += 2` in `bind` of `board/binding.py`, then reverted), 3 runs: each run, `case0`, `case1`, `case2` (one port held) fail with a port one above the expected one; `case3` (two held) and `case4` (`--port`) pass.
