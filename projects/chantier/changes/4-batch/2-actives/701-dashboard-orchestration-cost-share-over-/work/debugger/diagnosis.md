# CR-701: long gate FAIL at 2520e2c (diagnosis)

Cause: machine load pushed three units past their hang limit (max(600 s, 4 x budget)). Not the CR's code, and not a failed check: every unit that finished passed all its checks.
The limits have little margin here: CR-699's passing run at 16:47 reached 83-89 % of the three limits.
Not proved:
- "State of the killed units": whether parallel, stack and series-deps were still progressing or hung (no transcript is written for a killed unit).
- "Load at run time": the processes running between 17:36 and 18:34 were not recorded.
Next: rebase onto main (already planned, CR-699), then one long gate on a quieter machine.

## Reproduction / evidence sources

No command was run again. Sources: `work/gates/20261228-170132.log`, the run transcripts under
`batch-38-CR-{699,700,701}/scenario/results/`, today's CR-699 and CR-700 gate logs, a process sample at 18:36.

## Evidence

Hang limits (`scenario/run_scenario.py`, `UNITS`, `HANG_FLOOR_S`): parallel 1520 s, stack 3000 s, series-deps 1520 s.

| unit (seconds) | CR-700 pass 14:02 | CR-699 pass 16:47 | CR-701 17:36 | limit |
| --- | ---: | ---: | ---: | ---: |
| parallel | 754 | 1351 | killed | 1520 |
| stack | 2200 | 2654 | killed | 3000 |
| series-deps | 655 | 1264 | killed | 1520 |
| release | 1583 | 1404 | 1859 | 2340 |
| surface-board | 1705 | 1556 | 2526 | 3120 |
| gitlab | 167 | 186 | 274 | 600 |

- The same kind of timeout happened today without CR-701's code: CR-699 gates at 11:55 (release, gates), 14:02 (release) and 15:58 (release).
- Slowness comes in waves, not from one code path. Per case, CR-701 against CR-699's pass: rails 103 vs 250 s,
  remote_board 158 vs 318 s (faster, both early), no_pr_release 179 vs 17 s, release_merge_on_approval 237 vs 56 s,
  forge_stack_cli (gitlab) 136 vs 68 s (slower, later).
- The CR's only runtime Python change is `board/dashboard_spend.py`, imported only by `board/dashboard_page.py`
  (the Dashboard page). The rest is web JS, docs and tests.
- The base is not shown to be at fault: CR-700's own gate passed at 2abebe7c with all ten units.

## Load observed (18:36, after the run; 20 s CPU sample, percent of one core)

- pid 8564, 95 %: the user's board, run from the main checkout, started 15:24:07. The main checkout took CR-700
  (32b957e0) at 15:56:54, after that start, so this process still runs the pre-CR-700 code (8571 CPU s since start).
- CR-702: `pytest -n 4` (pid 29748 and workers, started 18:34:44).
- Another project: `markdown-okf-schema-studio.worktrees/batch-16-CR-723` (`okfreq.exe`, pid 43324).
- 4.4 GB of 31 GB RAM free; 8 cores / 16 threads.
- The board was already running during CR-699's 16:47 pass: a steady background load, not what sets this run apart.

The CR-699 gate ended at 17:36:26, just before this run (17:36:29): the two long gates did not overlap.

## Next step

1. Rebase onto origin/main (CR-699), as the note already says. The new head needs a new long gate anyway.
2. Before it: no other suite running (CR-702, other projects); ask the user to restart the board
   (`chantier board --restart`, their process: do not stop it otherwise) so that it loads CR-700.
3. `gate CR-701 scenario` once. If the same units are killed on a quiet machine, run one alone, for example
   `uv run --locked python scenario/run_scenario.py --unit series-deps --verbose`, which prints live and shows where it stops.

No change to CR-701's code is indicated. Outside this CR: the hang limits are close to normal durations on this
machine (a candidate inbox item, the owner's choice).
