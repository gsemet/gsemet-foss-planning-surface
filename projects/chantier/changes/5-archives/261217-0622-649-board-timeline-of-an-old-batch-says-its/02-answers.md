# Answers

## Q1 What the closing record keeps (2026-12-15)
Finding: the times come from the batch's `events.jsonl` (local, never published, not archived at close). The closed record `batch-NN.json` keeps `opened`/`closed` (from batch-17) and per-CR `shipped`/`ended` (from batch-30). The web client's closed-batch view always shows the "keeps no times" note, even when the record has times.
Answer: a compact version. For each CR, the record keeps its state periods (working, draft, blocked, ...), its dated rounds and its end, enough to draw the Timeline, Gantt and time cards almost as live. This is a record change (`schema` of the batch record).

## Q2 Old closed batches (2026-12-15)
Answer: draw what the record holds (one bar per CR for batch-30 to 35, the batch's opened/closed only before, nothing before batch-17) and show an explicit reason for what is missing. Never a blank view.

## Q3 Catch-up of batches 17 to 35 (2026-12-15)
Answer: no. Old batches show what their record holds; no rewrite of published records, no forge read.

## Q4 Restatement and destination (2026-12-15)
Restated and confirmed: (1) at close, the batch record keeps per CR its state periods, dated rounds and end (record change); (2) Timeline, Gantt and time cards of a closed batch draw them as live; (3) an old batch shows what its record holds (one bar per CR for batches 30-35, opened/closed only before, nothing before 17) with an explicit reason for what is missing, never a blank view; (4) no catch-up of batches 17-35. Out of scope: the Kanban tab and the PR panel. Overlap: `views/batch.js` (CR-634, kanban PR panel); `board/times.py` is this CR's alone.
Destination: the running batch (batch-36).

Q5 (schema): the batch record's `schema` does NOT go from 1 to 2. The times are added and the schema stays at 1, as was done for `shipped` and `ended`, so no running board turns read-only. User's answer "B, pas de changement de schéma", 2026-12-15. This replaces any reading of Q1 that names a schema bump.

Q6 (detail kept): the closed Timeline leaves out the gates, the stack and QA drivers and the pauses; a line above the view says what is not kept. The Chief of Staff kept the spec-writer's recommendation; the user was told and did not object, 2026-12-15.

Q7 (CR with an end but no start): draw the end mark alone, with "Start not recorded". Same status as Q6.
Spec critic: runs (changes the closed batch record's format, costly if wrong).

## Spec critic round (2026-12-16)
The spec critic returned 6 findings on `03-change-spec.md`. The user said "finalise les specs et met en batch" (2026-12-16); the Chief of Staff's recommendations stand as the decisions, and the user may flip any of them.

Q8 (old batches, dates): for batches 21 to 35, read each CR's archived `STATUS.json` in its CR folder when present, else the batch record; the view says which source it used. Never "never recorded" for a time that an archived `STATUS.json` holds.
Q9 (Driver runs): keep each step's kind and start for every Driver run, with no note text.
Q10 (closed batch, project slots line): the "Project slots" line is not drawn in a closed batch; the note above the view names it (it was never recorded).
Small fixes, no question: add an overlap section naming CR-638 (Timeline slots) and the two inbox items that touch the same files; reason wording "this batch's record does not hold its CRs' times"; add the `docs/server-api.md` item.
Spec critic: a second pass only if the spec changes much.

## Second critic round and the writer's questions (2026-12-16, user via the ask tool)
Q11 (how to draw an old batch): one bar per CR with a mark at each dated step; no cutting into states. Recommended, taken.
Q12 (the `STATUS.json` files are not published): on a machine without them, show the record's dates and a line saying the CRs' step files are not on this machine. Recommended, taken.
Q13 (the 19 dropped CRs of batches 31-32, 17 never started): "Not started" when the record has no round, no cost and no PR; "Start not recorded" only for the others (CR-516 and CR-517). Recommended, taken.
Q14 (the live Timeline's doubled lanes, 23 lanes on batch-36): the user chose to FIX IT IN THIS CR, not apart (not the recommendation). The live `timeline()` stops returning a second, empty lane for a CR with `agent` events; the lane colours then change, which the spec says; the Verifier accepts the difference.
Critic fixes without a question: a `Shipped` step is written at every `ship` (the first is the PR's opening, the later ones new pushes), word the marks so; the end of an archived CR is the record's `ended` first, then `Merged`, and say where a step dated after the end is drawn; add the doubled lanes' fix and the lane colours to the accepted differences; add `timeline-sticky-hour-ruler-and-multi-sel` to the overlaps (say whether its selection applies to a closed batch) and correct the state and shared files of the Graph CR (specified) and of the sidebar CR (specified).
