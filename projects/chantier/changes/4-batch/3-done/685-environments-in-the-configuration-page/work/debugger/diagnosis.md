# CR-685 long gate fail at 26ef49a: diagnosis
Cause: the machine. CPU at 100 % for the whole run, another batch's verifier adding 8 busy loops
(21:21 to past 22:34). All 8 units were slow, not hung, and were killed at their hang limit.
Not this CR and not main, as a cause of the timeouts.
open: the checks of the 8 killed units have not run at this head ("Not proved"); the load over before the rerun ("Place to fix").

## Reproduction
`$CHANTIER gate CR-685 scenario --lease <n>` while another job holds the CPU at 100 %.
Not re-run: the load was still there at 22:38 and CR-684's gate had started (22:35:47), so a unit
run would have measured the load again and slowed that gate.

## Evidence (details: ../../evidence/long-gate-26ef49a-load.md)
- Log `../gates/20261225-211859.log`: 8 units "timed out" with 0/0 checks (a killed unit reports
  none); the 2 others passed all checks at 2.8 to 3.7 times their time in CR-689's pass at da23d6f.
- Every killed unit's leftover `%TEMP%/cs-<unit>-*` workspace was written until 2 to 16 s before its
  kill (surface-board's: even after). No deadlock, no single stuck check.
- `projects/markdown-okf-schema-studio` CR-682 `work/scratch/series-results.jsonl`: 8 busy processes
  from 21:21:43 to past 22:34 (short gaps between series), every test run at 100 % load.
- Same pattern before this code existed: CR-689's gate at 2fefcfc (16:44) had release, gates and
  stack killed; its next run at da23d6f passed.
- The base of this branch is 72474399 (CR-689's commit). The diff touches `board/config_api.py`,
  `board/write_api.py`, `core/errors.py`, `forge/schemas_config.py`, `playbook/edit*.py`, the web
  client, docs and tests; no file under `scenario/`, no new third-party import at module level.
  The units killed include ones with no board (release, gates, stack, series-deps, direct).

## Not proved
- The checks of the 8 killed units at 26ef49a: their transcripts are lost, so a real failure of this
  CR (surface-board drives the board) cannot be excluded. Only a rerun settles it.
- How much slower each load source made the run (other batch, CR-684's sweeps, a Blender render
  seen at 22:38, the gate's own 4 units) was not separated.
- main alone was not run today at 72474399; CR-689's last pass was at da23d6f.

## Place to fix
No code change. Run the long gate again at the same head when the machine is free: CR-684's gate
ended, and the CR-682 series of markdown-okf-schema-studio finished (its busy loops end by 23:55 at
the latest, by `series-results.jsonl` `ownDeadline`). Ask that batch not to start another series
during the gate.
