# Answers

## Q1 What the closing record keeps (2026-12-15)
Finding: the times come from the batch's `events.jsonl` (local, never published, not archived at close). The closed record `batch-NN.json` keeps `opened`/`closed` (from batch-17) and per-CR `shipped`/`ended` (from batch-30). The web client's closed-batch view always shows the "keeps no times" note, even when the record has times.
Answer: a compact version. For each CR, the record keeps its state periods (working, draft, blocked, ...), its dated rounds and its end, enough to draw the Timeline, Gantt and time cards almost as live. This is a record change (`schema` of the batch record).

## Q2 Old closed batches (2026-12-15)
Answer: draw what the record holds (one bar per CR for batch-30 to 35, the batch's opened/closed only before, nothing before batch-17) and show an explicit reason for what is missing. Never a blank view.

## Q3 Catch-up of batches 17 to 35 (2026-12-15)
Answer: no. Old batches show what their record holds; no rewrite of published records, no forge read.
