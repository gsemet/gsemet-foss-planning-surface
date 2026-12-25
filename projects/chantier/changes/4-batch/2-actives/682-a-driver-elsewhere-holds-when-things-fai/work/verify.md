# CR-682 verification: NOT VERIFIED

Head: 0a335d73c33b9be0f5ddaeabf7b640a175d4bd11

- Failed, C12 (the PR's checks): `just check (ubuntu-latest)` is red at this head on this CR's own
  test, `test_gate_and_push_run_on_the_machine_and_are_recorded` (`assert 0 == 4`). Reproduced.
- C1 to C11: met. No claim is UNVERIFIED. C1, C3, C4 and C8 were proved in-process and by the long
  gate, not by the real flow (see "Not proved by the real flow").

## Claims

Judged SHA: `0a335d73c33b9be0f5ddaeabf7b640a175d4bd11` for every claim; "base" is
`abae30528555b4245a6c2e8c54379b23becdf86a`. Transcripts of the real flow (one Windows machine, a
second clone logged in as `Mac`) are in `verifier/evidence/`, pairs in `before-after.md`.

In-process run, in the worktree, used by several claims:
`.venv/Scripts/python.exe -m pytest -p no:cacheprovider -q tests/test_remote_driver.py
tests/test_remote_seen.py tests/test_remote_steps.py` gives `51 passed in 179.49s`.

C1 met. `test_a_gate_elsewhere_waits_its_turn_on_its_own_machine[1]` and `[2]` pass: the gate
elsewhere waits behind its machine's holders and an earlier ticket, while a main-machine lock is
taken at once with those slots full. The unit tests of the main queue are not touched
(`git diff --stat abae305..0a335d7` changes four test files, none of them the queue's), and CI's
ubuntu job ran them: `1 failed, 5177 passed`, the one failure being the C12 test. The head commit
edits the scenario's `gate_parallel` check (releases one gate at a time, adds `took == ["a3"]`):
stricter, not weaker.

C2 met. Real flow, `head-transcript.txt`, exit 2 each:
`gate CR-101 --stop`: `its gate is on Mac, not stopped from here: its Driver there runs gate CR-101
--stop`; `gate CR-101 --first --epoch 1`: `its gate is on Mac, whose queue is in arrival order:
nothing moved`; `gate CR-101 ok`: `held on Mac: run it there`. No gate was running in this flow;
the Driver's own `--stop` recording `stopped` is
`test_the_driver_stops_its_gate_and_the_main_machine_cannot` and
`test_the_driver_stops_a_suite_whose_command_is_gone` (pass).

C3 met. `test_the_lease_lives_as_long_as_the_gates_command[False]` and `[True]` pass: with the
clock moved 300 s at each beat the lease stays confirmed past its 600 s, and 660 s after the last
beat (or the command's death) it is `not confirmed`.

C4 met. `test_a_result_the_board_did_not_get_is_sent_again` (a second send records nothing more,
one `gate` event; then `no result to send for CR-101`, exit 0) and
`test_a_result_of_a_lease_taken_over_stays_there` (`claim lost`, file kept) pass. See C12 for a
defect of the run id these sends rely on.

C5 met. Real flow: `status` says `on Mac, heard 3 min ago`, `waiting: answer q7, since 11:16 UTC;
lease not confirmed: it said it waits, it is not lost`, `waiting: the forge is down, since 11:16
UTC; ...`. `next --epoch 1` lists only the silent `CR-101's Driver on Mac: not heard for 28 min,
lease not confirmed since 11:26 UTC: message it; ... help remote-driver` (and the main machine's
own CR-103). After `inbox --read all`, CR-104's blocked message is read, so CR-104 is silent and
gets the item. Base: a `take --reclaim` item for the waiting CRs too.

C6 met. Real flow, the Mac's clock +420 s: `clock: Mac is 7 min ahead of the Board; lease times are
the Board's` on the Driver's stderr and in `status`; -420 s: `behind`; +30 s: nothing. The lease
keeps the Board's times (`live until 11:26:31 UTC, 9 min left` with +420 s) and is `not confirmed`
660 s later. Base: no clock line.

C7 met. Real flow: the journal holds 0 hand-back lines, 1 after `handback CR-101 blocked` from the
Mac, still 1 after `handback CR-103 blocked` from the main machine, 2 after a `ready` from the Mac.
`watch --stream --after 5`, running, told seq 8 (`hand-back blocked no network here`) and seq 9
(`ready`) once each (`head-watch.txt`). Base: 0 lines. The watcher was the Chief of Staff's, in
direct mode; no Foreman session ran.

C8 met. `test_what_is_left_on_the_machine[True]` and `[False]` pass: pushed, the line gives
`worktree remove` and `branch -D`; unpushed, `holds work not pushed (head <sha7>, 0 files)` and no
command. It asserts the machine's path is in no `STATUS.md`, `STATUS.json`, batch record or
`formerly.json`. Base fails both (`base-tests.log`).

C9 met. Long gate, not rerun: `work/gates/20261225-114918.log`, first line `gate CR-682 branch
chantier/batch-37/cr-682-... head 40ee33fc0f926205dd92bf5e873dce75123e57f5`, `ok  remote-driver
(github): 9/9 checks`, `result: pass`. `git rev-parse 40ee33f^{tree}` and `0a335d73^{tree}` are both
`af4771f7857f0ec5fab40939c6333dba13b71c00`; `handoff CR-682`: `long gate passed carried from
40ee33f`. The run's `remote-driver-github.md` line 369 is checked: `exits 4 with its result kept;
gate --resend records it once, with no second run (CR-682 C9)`.

C10 met. Same run and unit, line 273 checked: `two CRs on the Mac ask for the gate together: status
says which runs and which waits there, and both are recorded, one after the other (CR-682 C10)`.

C11 met. `remote-driver.md`, `lease.md`, `lost-silent.md` and both `trouble-gate` cards read at the
head match the lines and refusals seen above and in the client. Sizes (CRLF counted as LF):
`references/topics` 391,716 bytes (figure 391,800), `references` 745,733 (745,800).
`CONSTITUTION.md` covers the queue, the kept results, the renewal and the hand-back's line.

C12 failed. `gh pr checks 736` at this head: `just check (ubuntu-latest)` fail; `just check
(windows-latest, 1/2)` pass, `2/2` pending; both `eval-dry-run` jobs pass; `just scenario
(ubuntu-latest)` pass. The prompt left C12 to the Driver; it is reported because the red test is
this CR's. Job log (`verifier/ci-ubuntu-check.log`): `tests/test_remote_steps.py:107: assert 0 ==
4`, `1 failed, 5177 passed, 71 skipped`.

## The C12 failure

- Cause: a run elsewhere is named `<YYYYmmdd-HHMMSS>-<pid>` (`clients/gate_step.py:232-233`), and
  this CR records a sent run once by that name (`was_recorded`, `commands/gate.py:117-121` and
  `:173`; the base has no such check). The test runs two gates in one process; on a fast runner
  both fall in one second, the second (failing) run is taken for a resend, is not recorded, and
  the command exits 0.
- Reproduced here, with the second held fixed by `verifier/same_second.py`:
  `PYTHONPATH=<work>/verifier python -m pytest -p same_second -q tests/test_remote_steps.py -k
  test_gate_and_push_run_on_the_machine` gives the same `assert 0 == 4` at line 107, `1 failed`.
  Without it the test passed here (slower machine).
- Outside tests each `gate` is its own process, so a clash needs a reused pid within one second.
  The check is red all the same, and a run name unique per run would end both.

## Not proved by the real flow

A gate run on the Mac, its kept result, `--resend` and the cleanup line (C1, C3, C4, C8). In the
scratch project under `work/scratch`, once the Mac's worktree existed, the Mac's commands answered:

`warning: the worktree <scratch>/mac/c.worktrees/batch-01-CR-101 could not be read (git rev-list
--count 44cb301d73e9db4e425914ba5d3394083d156cdf..7d33f2e86cd5de41bbe14a312142f0f86cb38291: fatal:
failed to stat '44cb301d73e9db4e425914ba5d3394083d156cdf..7d33f2e86cd5de41bbe14a312142f0f86cb38291':
Filename too long): the Board answers from what it was told before`

``error: CR-101: no worktree at <scratch>/mac/c.worktrees/batch-01-CR-101 on Mac: create it first
(`git worktree add -b chantier/batch-01/cr-101-on-the-mac <worktree> <base>`)``

A long path on Windows: a stop by `help verifier-scratch`, so no shorter folder was used. The code
that reads the worktree is not this CR's. Worth knowing: the second message says there is no
worktree when it exists and could not be read.

## What no real second machine leaves unproved

A machine that sleeps or shuts down during a gate, a real network loss, proxy or VPN, real clock
drift, another OS's paths and git (both clones were Windows), the host's messages and completion
notices between machines, and a Driver agent following the cards there.
