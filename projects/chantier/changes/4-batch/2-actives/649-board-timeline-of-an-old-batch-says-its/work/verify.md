# CR-649 verify

Head: 5a5d76b6717dad7707a214165f19b1d829456a25
Verdict: NOT VERIFIED (one spec deviation, low severity)

## Failed claim
Spec Part 3 and Q13: the Time cards of a closed batch are "the same card as live"; a never-started CR is drawn like a live one that never started.
Observed: `views/batch-timecards.js` `closedLines` prints "No time in this batch's record" for a CR whose draw is `none` or `cross` (record CR with empty `times`, or an old unstarted CR). The live card has no such line.
Command: compared live vs closed card text (scratch `cmp.py`) on a sandbox record of batch-36 closed with `history.close_record`: the 17 taken CRs are identical; CR-651..654 (never taken) differ by that one line.

## Tests (single-case way out: the CR adds or changes these files; not the suite)
`pytest -q test_batch_times.py test_web_batch_draw.py test_board_times.py test_board_read_key.py test_board_timeline_web.py` at the head: 127 passed in 108.89 s (Node present, so the Node fixtures ran).
Spec evidence 1-8: 1, 2, 3, 5, 6, 7, 8 covered by named tests. Item 4: schema stays 1 and `close_record` tested, but "older records byte for byte the same" and "no newer-data finding" are asserted by no test (code reading only). "Would fail on previous code" was reasoned, not run: the new modules and ops do not exist on main.

## Real board (scratch copy, board built from the worktree)
- batch-35, batch-25 (with STATUS.json): archive line, archive bars and marks; cards show "Inspector's time not recorded" and the verdict.
- batch-28: archive line plus "The step files of 2 CRs are not on this machine"; Gantt tooltips "after the CR's end" (CR-388), "End not recorded" (CR-372).
- batch-31: archive line, no missing-files sentence.
- batch-32: "For 2 CRs, only the dates of the batch record"; CR-516/517 "Start not recorded"; CR-518.. "Not started".
- batch-18: whole-batch bar, "No time in this batch's record" per CR. batch-10: reason sentence only, Timeline draws nothing (as spec), Gantt rows say no time.
- Without STATUS.json: batch-35 drawn from record dates (PR opening to CR end); batch-25 whole-batch bar plus missing-files sentence.
- Closed with this build: built by calling `history.close_record` on the scratch copy (NOT the `close` command: floor 10, `close --yes` needs the user's yes). Line "Drawn from the batch's record..." and scale ending at "closed".
- Running batch-36: 19 lane heads, 0 duplicates; Timeline and Gantt colour per CR match. Before (main): 36 heads, 17 CRs twice.
- Screenshots: before-after.md in verifier/evidence, all opened, no user name or home folder.

## Minor faults (not failing)
Closed Gantt hint still says "click to open its folder" (click opens nothing); "closed" label clipped at the right edge; time labels collide on very short bars; "1 CRs" grammar in the mixed-sources sentence; batch-10/18 sentence "not on this machine" is untrue for batches that never had files (follows the spec).
Driver's known gaps confirmed in pr-body.md: no dependency arrows on a closed Gantt; mixed record+record_dates shows only the record_dates line; Gantt and Time cards have no DOM test.

## Not shown
No run of `close` itself; no old-code run of the new tests; no byte-for-byte check of older records; PR description not judged (not asked).

## CI / gate (cited, not re-run)
Forge check list for PR #681 at the head: check jobs, eval-dry-run and scenario (ubuntu) green per the brief. Gate log 20261216-232949.log: `result: pass at 5a5d76b6717dad7707a214165f19b1d829456a25`.
