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
