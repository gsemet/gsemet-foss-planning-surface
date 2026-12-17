# CR-649 verify

Head: daadf41df99bc1901b2f1bfe8b57239303037248
Verdict: VERIFIED (second pass; the delta is daadf41d, judged here; everything else carried)

## Claims judged at daadf41d

1. Closed Time card of a never-taken CR equals the live card (the failed claim of the first pass). PASS.
   Method: scratch copy of the planning folder (own git repo under `work/scratch`, removed), board built from the worktree, `board --port 0 --stop-idle --seatless`, opened by Playwright. Live running batch-36 Time cards text captured, then the record closed by calling `history.close_record` on the copy (not the `close` command: floor 10) and the same tab captured. 21 cards each side, split by CR.
   Output: "No time in this batch" appears 0 times in the closed Time cards page text. CR-651..654 (never taken): live `...\nno PR\n0 rd\n—`, closed the same plus one `CANCELLED` stamp (the sandbox record's status for a queued CR; state, not time). The 17 taken CRs: the rounds, stamps, verdict and PR lines are equal; the only differences are the cost line (live `$x`, record `—`: the sandbox record was closed with no cost), the live stage line (`3-done`) and the live state word. No time line differs.
   Code: `git diff 5a5d76b6 daadf41d -- batch-timecards.js` removes the `draw none|cross` branch of `closedLines`.
2. Minor fixes (opened the real board, same scratch):
   - Closed Gantt hint has no "click to open its folder": en text of the closed Gantt has 0 "click to open", the live Gantt has 1 (`after2-closed-gantt-en-wide.png`, `after2-live-gantt-wide.png`); fr hint also ends at "molette." (`after2-closed-gantt-fr-wide.png`). PASS.
   - "closed" scale label fully in view: en "closed" and fr "clos" whole at the right edge. PASS, with one cosmetic note: in en, "closed" touches the last axis tick ("00:00") at this zoom, so the two overlap by a few pixels; in fr they do not. Not in the spec; not failing.
   - Very short bars: the start label is dropped when the end label would run over it (CR-644, CR-650, CR-646 show one clean label, no collision). PASS.
   - "1 CR" plural: `note_dates_one`, `note_files_one` en and fr in the diff; shown by the updated tests (`The step files of 1 CR ...`, `For 1 CR, only ...`), not on a real board (no record on the copy has exactly one CR in that state). PASS by test.
3. New Evidence 4 test and the live Gantt:
   - `pytest -q tests/test_batch_times.py tests/test_web_batch_draw.py` at the head (single-case way out: the CR adds these cases; not the suite): 49 passed in 1.36 s. It includes `test_a_close_leaves_older_records_untouched_and_its_own_reads_with_no_newer_data` (two params, older record bytes unchanged after `write_close`, both records read, `newer_data.found()` is None) and `test_a_card_of_a_cr_never_taken_says_nothing_more_than_a_live_one`. The first-pass gap on Evidence 4 is closed.
   - Live Gantt (running batch-36) after the shared `bar()` change: bars, start and end labels, "now" line and hint look right; a start label is only dropped on bars too short for two labels (`after2-live-gantt-wide.png`). PASS.

## Carried from 5a5d76b6 (not re-judged; the interdiff does not touch them)
- Real board checks of batch-35, 25, 28, 31, 32, 18, 10 and the no-STATUS.json cases; running batch-36 lane heads (19, 0 duplicates). carried from 5a5d76b6: the delta changes the closed Gantt/card text, the plural notes and `bar()` only.
- Spec evidence 1-3, 5-8 covered by named tests. carried from 5a5d76b6.
- Wording gaps recorded then and still true: batch-10/18 sentence "not on this machine" for batches that never had files (follows the spec); no dependency arrows on a closed Gantt; mixed record + record_dates shows only the record_dates line.

## Not shown
No run of `close` itself; no old-code run of the new tests; no real-board "1 CR" sentence; en "closed" label touching the 00:00 tick not fixed; PR description not judged (not asked); phone widths not retaken (the delta is not width specific).

## Evidence
`verifier/evidence/after2-closed-gantt-en-wide.png`, `after2-closed-gantt-fr-wide.png`, `after2-live-gantt-wide.png` (each opened once; no user name, no home folder, page text scanned for both). The earlier before images stay valid.

## CI / gate (cited, not re-run)
`gh pr checks 681` at daadf41: all 8 jobs pass per the brief. Gate: `result: pass at daadf41df99bc1901b2f1bfe8b57239303037248` (log 20261217-004223.log).

## Scratch
The scratch board was stopped with `POST /api/v1/call/board.stop` (`X-Chantier-Board-Key: <key>`, answered ok, PID 42636), the address no longer answered, no `board` entry left in the scratch `board.json`; the scratch folder was then removed. Needed pruning: the copy dropped inbox, backlog, ready, trash and pending (paths too long for `git add` on Windows); the board ran without them.
