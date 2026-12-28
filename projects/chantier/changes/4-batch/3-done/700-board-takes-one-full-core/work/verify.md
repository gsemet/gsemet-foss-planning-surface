# CR-700 verification

Result: VERIFIED

Head: 2abebe7c6ba9dcff038e16860d5b4925953ec8c0

open: none

PR wording faults: 3, at the end of this file.

## Claims

All judged at `2abebe7c6ba9dcff038e16860d5b4925953ec8c0`, base `3988a0c7`, Windows 11, on a machine
at 100 % CPU from other sessions. Surface: `scratch/measure/build_surface.py` (25724 files under
the large project's `4-batch`, 24003 of them in `work/scratch/`, five small projects), its own git
repository with no remote; boards on `--port 0`, ended by `board.stop` or their own process handle.
The surface is removed now.

C1: PASS. `scratch/measure/measure.py <worktree> <surface> verifier/measures after idle scratch`,
then `... after gate status`; 90.1 s each, 3 web pages, 5 watchers and `--seat`, no refusal, exit 0.
Percent of one core (before is the Coder's run at the base, `coder/measures/`):

| Case | Before | After | PushThread | PlanSync | Event loop | FileWatch |
|---|---|---|---|---|---|---|
| no changes | 9.34 | 2.05 | 1.41 | 0.29 | 0.21 | 0.02 |
| scratch file every 5 s | 58.88 | 2.31 | 1.66 | 0.21 | 0.14 | 0.12 |
| growing gate log | 5.79 | 2.58 | 1.96 | 0.23 | 0.14 | 0.03 |

Topics: pages `[board, project:big]`, `[board, project:big, costs:big, prs:big]`,
`[board, history:*, events:big]`; watchers `events:big`, `events:p1` to `p4`. All three at most 3 %.

C2: PASS (reported, no target). Same command, case `status`: 65.52 before, 4.24 after (PushThread
3.21, FileWatch 0.40, PlanSync 0.29, event loop 0.19); each web page got 8 `project` events.

C3: PASS. `scratch/measure/walk.py <surface>`: "one fingerprint: median 0.020 s wall, 0.016 s CPU
(min 0.019, max 0.022)"; 22.248 s at the base (Coder); limit 0.5 s.

C4: PASS. `pytest tests/test_board_quiet.py tests/test_board_relisten.py -v`: "8 passed in 74.87s"
(`verifier/tests-head.log`; run here because the CR adds these tests). Also on the running Board
(`verifier/probes/probe.py`, `verifier/probe.log`): scratch file new, changed, deleted and a gate log
growing or appended: "no event in 8 s"; gate file appears +1.55 s, goes +3.91 s; CR document +1.24 s,
held open 4 s then closed +1.41 s; `.lease-hold.CR-101.run` +2.03 s.

C5: PASS. Same run: `test_the_walk_checks_no_path_per_entry_and_leaves_out_a_link_that_leaves`
passed.

C6: PASS. Same run: `test_after_a_failed_accept_the_port_serves_and_an_open_socket_still_gets_events`
passed. On the base (`-k serves -o pythonpath=<base worktree>/.../src`): "1 failed, 3 deselected",
asyncio "Accept failed on a socket", WinError 64 (`verifier/tests-c6-base.log`). On the running Board
with one injected failure (`probes/serve.py`): stderr "board: an accept failed ([WinError 64] ...);
the board still listens", new client served on the same port, the earlier socket got its event
+1.27 s later, stop 200, exit 0, port free.
Without injection (`verifier/probes/reset.py`: clients that ask then reset their connection): at the
base, after 21 clients every new one is refused while the process runs (`reset-base.log`: 2 x
"OSError: [WinError 64]", 1 "Accept failed on a socket"); at the head, 300 clients, then a new one
gets 200, one "the board still listens" line (`reset-head.log`).

C7: PASS. Same test run: `test_failures_in_a_row_keep_it_listening_and_it_then_stops_and_frees_its_port`
passed.

C8: PASS. `gh pr checks 762` at head `2abebe7c6ba9`: just check (ubuntu-latest), (windows-latest,
1/2) and (2/2) pass. `git diff 3988a0c 2abebe7` changes no settle constant of `watch_files.py`;
`test_board_stop.py`, `test_server_api_ws.py` and `test_store_conformance.py` are unchanged,
`test_file_watch.py` changes only for `feed`'s signature. (The Coder's local `check-changed` had two
timing failures that it also saw on main; CI is green.)

C9: PASS. `work/gates/20261228-132246.log`: "gate CR-700 ... head
2abebe7c6ba9dcff038e16860d5b4925953ec8c0", "result: pass at 2abebe7c6ba9...";
`$CHANTIER handoff CR-700`: "[x] long gate passed". Not rerun.

C10: PASS. `test_the_file_count_leaves_out_scratch_on_the_card_and_in_the_panel_head` passed. Running
Board: CR-101 has 8506 files, 8001 in scratch; card 505, panel list 8506 (scratch shown), head 505.
Screens: `verifier/evidence/before-after.md`, "12 files" at `3988a0c`, "9 files" at `2abebe7`.

C11: PASS. Same test run: `test_a_port_taken_after_a_failed_accept_is_said_and_the_board_stops` and
`test_refusals_other_than_a_held_port_are_tried_five_times_and_the_board_stops` passed.

## Images

The two kept images (`evidence/before-panel-pc.png`, `evidence/after-panel-pc.png`) were opened: no
user name and no home folder; made-up demo data only.

## Notes (no claim fails on these)

- Forge checks at the head: all six listed pass (both `eval-dry-run`, `scenario`, three `check`).
- The PR carries no screenshot yet: the pair above is ready, captioned "before 3988a0c, after 2abebe7".
- The head's screenshot run printed asyncio tracebacks (`ConnectionResetError`, WinError 10054) as the
  browser left; `Relisten` hands non-accept errors to the loop's default handler, as the base.
- Under load, `project.tree` of the CR folder with 8001 scratch files took 23 s; the CR does not
  change that code.
- Leftovers in `%TEMP%`: `chantier-docs-09bt61wn` and `chantier-docs-a18sy7wl` (read-only git objects
  the screenshot script could not remove), and the Coder's `cr700-A45I8J`.

## PR wording

Wording: Deliverables: "An idle Board now takes under 2 % of one core on a test surface with a large project." -> "An idle Board now takes under 3 % of one core on a test surface with a large project."
Wording: Known gaps: "**UNVERIFIED:** a `WinError 64` caused by a real client; the tests inject it." -> "A `WinError 64` caused by real clients that reset their connection was reproduced: the previous code stops listening, this one keeps serving (checked at `2abebe7`)."
Wording: Test plan: "Evidence: before at `3988a0c`, after measured on the change before its last fix of the failed-accept path" -> "Evidence: before at `3988a0c`, after measured again at `2abebe7`: 2.05, 2.31, 2.58 and 4.24 % for the four cases, one fingerprint 0.020 s"
