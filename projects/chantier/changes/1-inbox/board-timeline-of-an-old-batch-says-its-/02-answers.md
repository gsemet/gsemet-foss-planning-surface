# Answers

## Q1 What the closing record keeps (2026-12-15)
Finding: the times come from the batch's `events.jsonl` (local, never published, not archived at close). The closed record `batch-NN.json` keeps `opened`/`closed` (from batch-17) and per-CR `shipped`/`ended` (from batch-30). The web client's closed-batch view always shows the "keeps no times" note, even when the record has times.
Answer: a compact version. For each CR, the record keeps its state periods (working, draft, blocked, ...), its dated rounds and its end, enough to draw the Timeline, Gantt and time cards almost as live. This is a record change (`schema` of the batch record).
