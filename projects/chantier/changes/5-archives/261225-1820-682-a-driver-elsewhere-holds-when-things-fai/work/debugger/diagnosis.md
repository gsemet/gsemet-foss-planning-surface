# CR-682: long gate red at 90b9cb4, one check of surface-board
Cause: a timing race in the scenario, present on the base 819fd0a; CR-682 does not cause it.
The planning sync counts paths once per 30 s cycle; `status` prints that stored count. A cycle fell
between the remote `status` and the local one (9, then 10). `status` writes no published path.
Fix place: `scenario/run_scenario.py`, the check at the end of `remote_cli`'s status reads (~3786).
Not proved: "Why the run was slow".

## Reproduction (about 50 s, no worktree file changed)
`uv run --no-sync --project <checkout> python <this folder>/repro_remote_status.py <checkout> --cycle`
`--cycle` waits for one more sync cycle before `status --profile local`. Output: `evidence/debugger-remote-status-race.txt`.

| checkout | options | result |
| --- | --- | --- |
| base 819fd0a (CR-681 worktree) | `--cycle` | 11 passed, 1 failed (the same check, 9 against 10) |
| head 90b9cb4 | `--cycle` | 11 passed, 1 failed (the same) |
| head 90b9cb4 | none | 12 passed, 23.8 s |
| head 90b9cb4 | `--cycle --fixed` | 12 passed |

## Evidence
- The case's world sets `CHANTIER_PLANSYNC_TEST_TIMES=30:...` (`SurfaceWorld.__init__`): a cycle every 30 s.
  `plansync/cycle.py` `_pending` stores the count; `plansync/lines.py` `_pending` prints the stored one.
- In the repro, git lists the same 10 files at every `status`, none new, while the stored count goes
  from 9 to 10 with `last_cycle`: the first count was stale.
- Failed run: `remote_cli` took 96.6 s. Base runs: 21.1 s and 18.6 s, under one 30 s cycle.
  The base run of 07:30 printed 9 at every read.
- The case logs in with no `--environment`: no `caller` is sent (`clients/remote.py`), so
  `board/cli_run.py` `_heard` does not run; `_clock_lines` and `away.row_words` add nothing for a CR
  with no environment. CR-682 changes nothing in this case's code.

## Proposed fix (not applied)
A second figure of the same output moves too: `figures: ... started N min ago`. It did not differ in
the failed run; it did in the forced repro. Mask both in the check:

    def steady(lines):  # the path count and the age may move between the two reads
        return [re.sub(r"\d+ (paths changed|min ago)", r"N \1", x) for x in lines]

and compare `steady(remote) == steady(kept)`. A long cycle time alone would not do: it leaves the
minute figure (tried: still red on 0 against 1 min ago).

## Why the run was slow
Not proved. Cases that use none of CR-682's code slowed too (`board_and_web` 9.9 to 65.8 s,
`outside_poller` 13.9 to 59.2 s), and `remote_cli` alone at the head takes its usual time: machine
load is the likely reason, not measured.
