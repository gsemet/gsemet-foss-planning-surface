# just check wall times, one Windows PC (16 logical cores)

Printed by `runcheck.sh` (a loop of `just check`, wall time by `date`), each run's log is `<label>-run<n>.log`.

base (detached worktree of ca022902, after `just dev`; other work on the PC not stopped):
base-warmup 374 s, base-a 282 s, base-b 296 s, base-c 243 s (median of the 3 timed: 282 s)

head 598724b (in order): head run1 157 s, head run2 150 s, headS1 196 s, 177 s, 156 s, headS2 315 s, 189 s (all exit 0; median 177 s)
