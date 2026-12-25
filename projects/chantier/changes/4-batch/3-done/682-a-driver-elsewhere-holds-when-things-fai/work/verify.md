# CR-682 verification: VERIFIED

Head: 36e84274e88e26015fc73448718eee8692d5bc83

- C1 to C12: met. No claim is UNVERIFIED. The earlier failure (C12, red ubuntu check) is fixed.
- The one-second case of the new commit is proved in-process only: one `gate` command makes one run,
  so no real flow reaches it. A Mac gate by hand is still blocked by a Windows path length
  (see "Not proved by the real flow").
- open: none

## This pass

Second pass. Judged at `36e84274e88e26015fc73448718eee8692d5bc83` (head), base
`b486bd65904e4bd5bf6d69489770556e85c28632`; the earlier pass judged `0a335d7`, base `abae305`.
`git range-diff` of the two: commit 1 differs by the base's lines only (conflicts of the restack),
commit 2 is equal, commit 3 is new (`36e8427`, `clients/gate_step.py` and `test_remote_steps.py`).

In-process run at the head, from `skills/chantier/scripts/cli` (package checked to be the
worktree's): `python -B <work>/verifier/run_with.py -q tests/test_remote_steps.py` gives
`21 passed in 117.79s`. It holds the tests named for C1 to C4 below.

## The new commit: one id per gate run

SHA `36e8427`. The id is now `<second>.<9 digits of nanoseconds>-<pid>`; the log's name is
unchanged. Nothing reads the id but by equality, and `--resend` sorts the kept files by name, which
the fixed width keeps in time order (`git grep` of `.run`, `run=`, `GateResult.run`: a plain `str`).

- At the head, `test_two_runs_within_one_second_are_two_and_in_order[False]` and `[True]` pass: with
  the second held fixed and the parts 9 ms then 10 ms, a fail then a pass are two records, in that
  order, sent at once or both kept then `--resend`.
- On the parent's `gate_step.py` (`-p old_ids`), the same two tests fail: `['fail'] ==
  ['fail', 'pass']` (the pass dropped) and `['pass'] == ['fail', 'pass']` (the fail overwritten).
- The earlier reproducer, `-p same_second -k test_gate_and_push_run_on_the_machine`: `1 passed` at
  the head; with `-p old_ids` too, `assert 0 == 4`, `1 failed`.
- The test file's other changes: `_silent_at_the_end` removed (at `e2d6164` it is defined and never
  called), and the lease test ends its command on the third beat, not after 1 s. Both lease cases
  pass, and still assert at least 3 beats.

## Claims

"Carried" transcripts of the real flow (one Windows machine, a second clone logged in as `Mac`) are
in `verifier/evidence/`, pairs in `before-after.md`.

C1 met at `36e8427`. `test_a_gate_elsewhere_waits_its_turn_on_its_own_machine[1]` and `[2]` pass in
the run above: the gate elsewhere waits behind its machine's holders and an earlier ticket, while a
main-machine lock is taken at once. The commit touches no queue. `just check (ubuntu-latest)` at
this head, with the main queue's tests: `5208 passed, 71 skipped`.

C2 met at `36e8427`. `test_the_driver_stops_its_gate_and_the_main_machine_cannot` and
`test_the_driver_stops_a_suite_whose_command_is_gone[False]`, `[True]` pass (`--stop` records
`stopped`, under the run file's id). The main machine's refusals, carried from 0a335d7:
`gate_step.py`'s delta leaves them (`head-transcript.txt`, exit 2 each: `its gate is on Mac, not
stopped from here`, `whose queue is in arrival order: nothing moved`, `held on Mac: run it there`).

C3 met at `36e8427`. `test_the_lease_lives_as_long_as_the_gates_command[False]` and `[True]` pass:
the lease stays confirmed past its 600 s while the command beats, and is `not confirmed` 660 s after
the last beat or the command's death.

C4 met at `36e8427`. `test_a_result_the_board_did_not_get_is_sent_again` (a second send records
nothing more; `no result to send for CR-101`, exit 0) and
`test_a_result_of_a_lease_taken_over_stays_there` (`claim lost`, file kept) pass; two runs keep two
files (above).

C5 met, carried from 0a335d7: the delta touches no status, `next` or `lease` code. Real flow:
`status` says `on Mac, heard 3 min ago`, `waiting: answer q7, since 11:16 UTC; lease not confirmed:
it said it waits, it is not lost`; `next --epoch 1` lists the silent Driver only (`not heard for 28
min ... message it`). Base: a `take --reclaim` item for the waiting ones too.

C6 met, carried from 0a335d7: clock code untouched. Real flow: Mac +420 s prints `clock: Mac is 7
min ahead of the Board; lease times are the Board's` on both sides, -420 s `behind`, +30 s nothing;
the lease keeps the Board's times.

C7 met, carried from 0a335d7: the CR's lines of the hand-back are unchanged (the base added other
rows beside them). Real flow: 0 journal lines, 1 after a `blocked` from the Mac, none for one from
the main machine, 2 after a `ready` from the Mac; `watch --stream` told each once (`head-watch.txt`).
Base: 0 lines.

C8 met, carried from 0a335d7: cleanup code untouched. `test_what_is_left_on_the_machine[True]` and
`[False]` passed: pushed, `worktree remove` and `branch -D`; unpushed, `holds work not pushed` and no
command; the machine's path is in no `STATUS.md`, batch record or `formerly.json`.

C9 met at `36e8427`. `just scenario (ubuntu-latest)`, job 160197327943 of run 51817756343, at the
merge of this head: `ok  remote-driver (github): 9/9 checks` (`verifier/ci-36e8427.log`). One of the
nine (`scenario/run_scenario.py:4069`): a gate ends with the Board stopped, exits 4 with its result
kept, `gate --resend` records it once with no second run. A second clone, a real Board and real
processes.

C10 met at `36e8427`. Same job and unit (`run_scenario.py:4033`): two CRs on the Mac ask for the gate
together, `status` says which runs and which waits, both are recorded one after the other.

C11 met, carried from 0a335d7: the new commit touches no card and no text; the restack changed the
base's lines in them, and the byte figures follow (391,800 and 745,800), checked by the test that
passed in `just check` at this head.

C12 met at `36e8427`. `gh pr checks 736`, PR head `36e84274`: `just check (ubuntu-latest)` pass,
`just check (windows-latest, 1/2)` and `2/2` pass, both `just eval-dry-run` pass, `just scenario
(ubuntu-latest)` pass (`verifier/ci-36e8427.log`). The Windows `scenario` run is owed by the top of
the stack alone, now CR-683; `just mod` is not owed.

## Long gate

`just scenario (ubuntu-latest)` is this CR's long gate (the project's rules: a pipeline job), green at
the head (C12). No local gate was run. `handoff CR-682` still shows both boxes open; the last local
gate log, `20261225-173623.log`, ends `stopped at d2f9bbcd...: no pass` and proves nothing.

## Not proved by the real flow

Carried from 0a335d7 (`clients/elsewhere.py` is unchanged and the scratch path is the same): a gate
run by hand on a second clone under `work/scratch` cannot start, its worktree's path being too long
for Windows (`fatal: failed to stat '<sha>..<sha>': Filename too long`, then `CR-101: no worktree at
<scratch>/mac/c.worktrees/batch-01-CR-101 on Mac`). A stop by `help verifier-scratch`: no other
folder used. The real flow of a gate elsewhere, its kept result and `--resend` is the CI scenario's
(C9, C10); the cleanup line (C8) is proved in-process.

## What no real second machine leaves unproved

A machine that sleeps or shuts down during a gate, a real network loss, proxy or VPN, real clock
drift, another OS's paths and git on the Driver's side (both clones were on one OS), the host's
messages and completion notices between machines, and a Driver agent following the cards there.
