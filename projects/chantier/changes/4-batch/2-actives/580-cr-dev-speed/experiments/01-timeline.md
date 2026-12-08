# 01 Timeline: batches 32, 33

Written by `01-measure.py` on 2026-12-08. Times are UTC. Sources: no events.jsonl: the archived STATUS.json steps (2), the gate logs (3), the forge (4) and file times (5).

batch-33's events.jsonl was removed before this study (D8 not done), and batch-32's is not kept either: both are read from sources 2 to 5.

The go is therefore the first dated STATUS step, a little after the real take: against the host's own records of batch-33 (see 03-agents.md) that lag has a median under 1 minute, so go to ready is slightly understated. A later batch must be compared under the same rule.

The earlier batches start at batch-24: it is the first whose STATUS steps hold dated pre-push notes in most CRs (20 of 28, against 1 of 16 in batch-23 and none in batch-22).

How to read it:

- go: the CR's first `take` when events are read; else its first dated STATUS step.
- ready: the later of the first `ready` hand-back and the first green CI run at the head it was handed back at. Work done after that hand-back (a take-back, a later round) is not counted.
- A step row is the time between two records and carries the name of the record that ends it, so it also holds whatever else was done in between. A note that states two gates gives one row, named for the first.
- Waits have a row of their own only after a blocked hand-back. The specification asks for one at every gap, and these records cannot give it: each holds one time, the end of a step, and no start, so idle time between two records is inside the later step's row. For batch-33, the idle time per CR as a whole is in 03-agents.md.
- Gate log and CI rows overlap the step rows and are not added to them.
- Medians count change CRs with a PR and a ready hand-back; release CRs are left out.

What is missing, and one exception:

- No step rows: CR-523 (no ready hand-back, so no end to cut the steps at).
- No step rows in this report for batches 24 to 31: they are given as one line per batch (the trend table); the rows computed for their CRs are in `measure.json` only.
- Counted as ready with no green CI run at the head handed back: CR-562 (154 min, head b9f95b2). Its end is the hand-back alone, which is not the specification's `ready` (the later of the hand-back and green CI). Without it the median is 94.3 min over 62 CRs, against 94.7 over 63.

## Go to ready, minutes

| batches | median | min | max | CRs |
| --- | ---: | ---: | ---: | ---: |
| batch-32 | 158 | 86 | 353 | 4 |
| batch-33 | 94 | 25 | 211 | 59 |
| batch-32 + batch-33 | 95 | 25 | 353 | 63 |

Owner's wait from ready to merge (measured, not counted above):

| batches | median | min | max | CRs |
| --- | ---: | ---: | ---: | ---: |
| batch-32 | 37 | 0 | 97 | 4 |
| batch-33 | 342 | 1 | 782 | 58 |
| batch-32 + batch-33 | 294 | 0 | 782 | 62 |

Time from the batch's open to each CR's go (queueing, outside the measure):

| batches | median | min | max | CRs |
| --- | ---: | ---: | ---: | ---: |
| batch-32 | 2964 | 102 | 6084 | 4 |
| batch-33 | 1182 | 10 | 3300 | 59 |
| batch-32 + batch-33 | 1182 | 10 | 6084 | 63 |

## Share per step

Mean minutes per CR in each step, and its share of all go-to-ready minutes; `in` is the number of CRs that hold the step, `median` its minutes in those.

| step | batch-32: mean min | share | in | median | batch-33: mean min | share | in | median | batch-32 + batch-33: mean min | share | in | median |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| start, before round 1 | 0.0 | 0.0 % | 4 | 0 | 0.2 | 0.2 % | 58 | 0 | 0.2 | 0.2 % | 62 | 0 |
| investigation | 0.0 | 0.0 % | 1 | 0 | 0.3 | 0.3 % | 6 | 0 | 0.2 | 0.2 % | 7 | 0 |
| coder | 66.7 | 35.4 % | 2 | 133 | 12.1 | 12.0 % | 21 | 24 | 15.6 | 14.6 % | 23 | 26 |
| coder and inspector (one record) | 26.4 | 14.0 % | 2 | 53 | 32.0 | 31.7 % | 43 | 38 | 31.6 | 29.7 % | 45 | 38 |
| inspector | 15.6 | 8.3 % | 3 | 27 | 3.3 | 3.3 % | 19 | 9 | 4.1 | 3.8 % | 22 | 9 |
| between rounds | 6.2 | 3.3 % | 4 | 1 | 0.7 | 0.7 % | 29 | 0 | 1.0 | 1.0 % | 33 | 0 |
| commit | 0.3 | 0.2 % | 4 | 0 | 0.6 | 0.6 % | 53 | 0 | 0.6 | 0.5 % | 57 | 0 |
| rebase or restack | 4.5 | 2.4 % | 1 | 18 | 1.6 | 1.6 % | 13 | 3 | 1.8 | 1.7 % | 14 | 4 |
| pre-push just check | 7.2 | 3.8 % | 4 | 6 | 9.9 | 9.8 % | 58 | 7 | 9.7 | 9.1 % | 62 | 7 |
| pre-push eval-dry-run | 5.7 | 3.0 % | 4 | 6 | 3.4 | 3.3 % | 43 | 5 | 3.5 | 3.3 % | 47 | 5 |
| pre-push just mod | 0.2 | 0.1 % | 1 | 1 | 0.0 | 0.0 % | 3 | 0 | 0.0 | 0.0 % | 4 | 0 |
| local long gate | 0.0 | 0.0 % | 0 | - | 6.7 | 6.6 % | 19 | 18 | 6.3 | 5.9 % | 19 | 18 |
| push and PR open | 0.6 | 0.3 % | 4 | 0 | 0.8 | 0.8 % | 59 | 1 | 0.8 | 0.7 % | 63 | 1 |
| CI wait | 5.2 | 2.8 % | 4 | 5 | 14.3 | 14.2 % | 54 | 14 | 13.7 | 12.9 % | 58 | 14 |
| verification | 26.9 | 14.3 % | 4 | 19 | 9.1 | 9.1 % | 59 | 7 | 10.3 | 9.7 % | 63 | 8 |
| description writing | 1.4 | 0.7 % | 4 | 1 | 0.3 | 0.3 % | 32 | 0 | 0.4 | 0.4 % | 36 | 0 |
| description pass | 11.8 | 6.3 % | 4 | 10 | 1.1 | 1.1 % | 21 | 2 | 1.8 | 1.7 % | 25 | 2 |
| hand-back | 0.6 | 0.3 % | 4 | 1 | 0.5 | 0.5 % | 59 | 0 | 0.5 | 0.4 % | 63 | 0 |
| after a later ship | 2.0 | 1.0 % | 4 | 0 | 2.4 | 2.4 % | 54 | 1 | 2.4 | 2.2 % | 58 | 1 |
| wait (blocked) | 7.2 | 3.8 % | 2 | 14 | 1.6 | 1.5 % | 6 | 3 | 1.9 | 1.8 % | 8 | 3 |

## The three guards (D6)

| batches | CRs with a PR | inspection rounds: total | mean | median | NOT VERIFIED verdicts: total | of them dated after the body was posted | per CR | CRs with a red run on main after their merge |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| batch-32 | 5 | 10 | 2.00 | 2.0 | 3 | 3 | 0.60 | 0 of 5 |
| batch-33 | 59 | 112 | 1.90 | 2.0 | 38 | 17 | 0.64 | 0 of 58 |
| batch-32 + batch-33 | 64 | 122 | 1.91 | 2.0 | 41 | 20 | 0.64 | 0 of 63 |

A verdict counts as dated after the body was posted when it follows the CR's first `closing: body posted` note. That is read from the times alone, not from what the verdict refused; it is taken as a sign that the description was at issue.

| batch | push runs of main | failed | re-run |
| --- | ---: | ---: | ---: |
| batch-32 | 15 | 0 | 0 |
| batch-33 | 26 | 0 | 0 |

## CRs not counted

- batch-32 CR-523: no ready hand-back recorded
- batch-33 CR-524: release CR

## Earlier batches, for the trend

Same rules; these batches are outside the D6 baseline.

| batch | median | min | max | CRs | median rounds | NOT VERIFIED per CR |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| batch-24 | 28 | 9 | 227 | 28 | 1.0 | 0.46 |
| batch-25 | 42 | 42 | 42 | 1 | 2.0 | 0.00 |
| batch-26 | 19 | 12 | 89 | 5 | 1.0 | 0.20 |
| batch-27 | 19 | 6 | 46 | 10 | 1.0 | 0.10 |
| batch-28 | 43 | 9 | 436 | 17 | 1.0 | 0.71 |
| batch-29 | 63 | 13 | 221 | 34 | 2.0 | 0.88 |
| batch-30 | 76 | 31 | 833 | 37 | 2.0 | 0.86 |
| batch-31 | 78 | 19 | 1031 | 39 | 2.0 | 0.72 |

## Per CR

### batch-32 CR-515, PR 491

Go 11-27 12:09 (STATUS: first dated step); ready 11-27 15:14 at 22ccbe0; **185 min**; rounds 2; open to go 135 min; merge wait 97 min.

| step | start | end | min | source |
| --- | --- | --- | ---: | --- |
| investigation | 11-27 12:09 | 11-27 12:09 | 0.0 | STATUS |
| start, before round 1 | 11-27 12:09 | 11-27 12:09 | 0.1 | STATUS |
| coder round 1 | 11-27 12:09 | 11-27 12:29 | 19.9 | STATUS |
| to a blocked hand-back | 11-27 12:29 | 11-27 12:30 | 1.1 | STATUS |
| wait (blocked) | 11-27 12:30 | 11-27 12:57 | 27.1 | STATUS |
| coder round 2 | 11-27 12:57 | 11-27 13:33 | 36.1 | STATUS |
| inspector round 2: fix required | 11-27 13:33 | 11-27 13:54 | 20.3 | STATUS |
| inspector round 2 | 11-27 13:54 | 11-27 14:09 | 15.2 | STATUS |
| commit | 11-27 14:09 | 11-27 14:09 | 0.5 | STATUS |
| pre-push just check: red | 11-27 14:09 | 11-27 14:15 | 5.7 | STATUS |
| pre-push just check | 11-27 14:15 | 11-27 14:24 | 9.2 | STATUS |
| pre-push eval-dry-run | 11-27 14:24 | 11-27 14:34 | 10.0 | STATUS |
| push and PR open | 11-27 14:34 | 11-27 14:35 | 1.1 | STATUS |
| CI wait | 11-27 14:35 | 11-27 14:44 | 8.5 | STATUS |
| verification | 11-27 14:44 | 11-27 15:03 | 18.6 | STATUS |
| description writing | 11-27 15:03 | 11-27 15:03 | 0.5 | STATUS |
| description pass | 11-27 15:03 | 11-27 15:13 | 10.2 | STATUS |
| hand-back | 11-27 15:13 | 11-27 15:14 | 0.5 | STATUS |
| ship again | 11-27 15:14 | 11-27 15:14 | 0.1 | STATUS |
| hand-back | 11-27 15:14 | 11-27 15:14 | 0.4 | STATUS |
| (inside the rows above) local eval-dry-run | 11-27 12:20 | 11-27 12:26 | 6.4 | gate log, its own time; start and end are file times, approximate |
| (inside the rows above) local just check | 11-27 12:15 | 11-27 12:20 | 3.2 | gate log, its own time (pytest's); start and end are file times, approximate |
| (inside the rows above) local eval-dry-run | 11-27 13:20 | 11-27 13:27 | 6.4 | gate log, its own time; start and end are file times, approximate |
| (inside the rows above) local just check | 11-27 13:17 | 11-27 13:30 | 2.5 | gate log, its own time (pytest's); start and end are file times, approximate |
| (inside the rows above) local just check | 11-27 14:18 | 11-27 14:21 | 2.5 | gate log, its own time (pytest's); start and end are file times, approximate |
| (inside the rows above) local eval-dry-run | 11-27 14:24 | 11-27 14:34 | 9.8 | gate log, its own time; start and end are file times, approximate |
| (inside the rows above) local just check | 11-27 14:22 | 11-27 14:24 | 2.5 | gate log, its own time (pytest's); start and end are file times, approximate |
| (inside the rows above) local just check: red | 11-27 14:10 | 11-27 14:15 | 4.9 | gate log, its own time (pytest's); start and end are file times, approximate |
| (inside the rows above) local eval-dry-run | 11-27 12:42 | 11-27 12:49 | 6.5 | gate log, its own time; start and end are file times, approximate |
| (inside the rows above) local just check | 11-27 12:38 | 11-27 12:42 | 3.9 | gate log, its own time (pytest's); start and end are file times, approximate |
| (parallel) CI at 22ccbe0: success | 11-27 14:35 | 11-27 14:43 | 8.2 | forge |
| (not counted) wait for the owner's merge | 11-27 15:14 | 11-27 16:51 | 97.2 | forge |

### batch-32 CR-522, PR 490

Go 11-27 11:37 (STATUS: first dated step); ready 11-27 13:03 at 3412cd9; **86 min**; rounds 1; open to go 102 min; merge wait 61 min.

| step | start | end | min | source |
| --- | --- | --- | ---: | --- |
| start, before round 1 | 11-27 11:37 | 11-27 11:37 | 0.0 | STATUS |
| coder and inspector (one record) round 1 | 11-27 11:37 | 11-27 12:13 | 36.5 | STATUS |
| commit | 11-27 12:13 | 11-27 12:13 | 0.2 | STATUS |
| pre-push just check | 11-27 12:13 | 11-27 12:18 | 4.8 | STATUS |
| pre-push eval-dry-run | 11-27 12:18 | 11-27 12:27 | 8.6 | STATUS |
| push and PR open | 11-27 12:27 | 11-27 12:27 | 0.4 | STATUS |
| CI wait | 11-27 12:27 | 11-27 12:38 | 10.7 | STATUS |
| verification | 11-27 12:38 | 11-27 12:56 | 18.5 | STATUS |
| to a blocked hand-back | 11-27 12:56 | 11-27 12:57 | 0.8 | STATUS |
| wait (blocked) | 11-27 12:57 | 11-27 12:59 | 1.6 | STATUS |
| verification: NOT VERIFIED | 11-27 12:59 | 11-27 13:00 | 1.6 | STATUS |
| description writing | 11-27 13:00 | 11-27 13:01 | 0.2 | STATUS |
| description pass | 11-27 13:01 | 11-27 13:02 | 1.5 | STATUS |
| hand-back | 11-27 13:02 | 11-27 13:02 | 0.3 | STATUS |
| ship again | 11-27 13:02 | 11-27 13:02 | 0.1 | STATUS |
| hand-back | 11-27 13:02 | 11-27 13:03 | 0.2 | STATUS |
| (inside the rows above) local eval-dry-run | 11-27 12:18 | 11-27 12:27 | 8.4 | gate log, its own time; start and end are file times, approximate |
| (inside the rows above) local just check | 11-27 12:14 | 11-27 12:18 | 4.0 | gate log, its own time (pytest's); start and end are file times, approximate |
| (parallel) CI at 3412cd9: success | 11-27 12:27 | 11-27 12:37 | 10.2 | forge |
| (not counted) wait for the owner's merge | 11-27 13:03 | 11-27 14:04 | 60.9 | forge |

### batch-32 CR-523, PR 492

Not counted: no ready hand-back is recorded.

### batch-32 CR-525, PR 494

Go 12-01 10:28 (STATUS: first dated step); ready 12-01 16:21 at 00b7fed; **353 min**; rounds 2; open to go 5794 min; merge wait 0 min.

| step | start | end | min | source |
| --- | --- | --- | ---: | --- |
| start, before round 1 | 12-01 10:28 | 12-01 10:28 | 0.0 | STATUS |
| coder round 1 | 12-01 10:28 | 12-01 13:20 | 171.4 | STATUS |
| between rounds | 12-01 13:20 | 12-01 13:42 | 22.7 | STATUS |
| coder round 2 | 12-01 13:42 | 12-01 14:22 | 39.6 | STATUS |
| inspector round 2 | 12-01 14:22 | 12-01 14:49 | 26.7 | STATUS |
| commit | 12-01 14:49 | 12-01 14:49 | 0.3 | STATUS |
| pre-push just check | 12-01 14:49 | 12-01 14:51 | 2.2 | STATUS |
| pre-push eval-dry-run | 12-01 14:51 | 12-01 14:56 | 4.2 | STATUS |
| pre-push just mod | 12-01 14:56 | 12-01 14:57 | 0.8 | STATUS |
| push and PR open | 12-01 14:57 | 12-01 14:57 | 0.3 | STATUS |
| verification | 12-01 14:57 | 12-01 15:50 | 53.2 | STATUS |
| CI wait | 12-01 15:50 | 12-01 15:50 | 0.3 | STATUS |
| description writing | 12-01 15:50 | 12-01 15:53 | 2.8 | STATUS |
| description pass: NOT VERIFIED | 12-01 15:53 | 12-01 16:10 | 16.9 | STATUS |
| description writing | 12-01 16:10 | 12-01 16:11 | 1.1 | STATUS |
| description pass | 12-01 16:11 | 12-01 16:20 | 9.2 | STATUS |
| hand-back | 12-01 16:20 | 12-01 16:21 | 0.3 | STATUS |
| ship again | 12-01 16:21 | 12-01 16:21 | 0.1 | STATUS |
| hand-back | 12-01 16:21 | 12-01 16:21 | 0.5 | STATUS |
| (inside the rows above) local eval-dry-run | 12-01 14:51 | 12-01 14:55 | 3.9 | gate log, its own time; start and end are file times, approximate |
| (inside the rows above) local just check | 12-01 14:49 | 12-01 14:51 | 2.0 | gate log, its own time (pytest's); start and end are file times, approximate |
| (inside the rows above) local eval-dry-run | 12-01 13:11 | 12-01 13:15 | 4.0 | gate log, its own time; start and end are file times, approximate |
| (inside the rows above) local just check | 12-01 13:09 | 12-01 13:11 | 1.8 | gate log, its own time (pytest's); start and end are file times, approximate |
| (inside the rows above) local eval-dry-run | 12-01 14:04 | 12-01 14:09 | 4.5 | gate log, its own time; start and end are file times, approximate |
| (inside the rows above) local just check | 12-01 14:00 | 12-01 14:04 | 2.1 | gate log, its own time (pytest's); start and end are file times, approximate |
| (parallel) CI at 00b7fed: success | 12-01 14:57 | 12-01 15:10 | 13.4 | forge |
| (not counted) wait for the owner's merge | 12-01 16:21 | 12-01 16:21 | 0.3 | forge |

### batch-32 CR-526, PR 495

Go 12-01 15:18 (STATUS: first dated step); ready 12-01 17:28 at 051ad38; **130 min**; rounds 3; open to go 6084 min; merge wait 14 min.

| step | start | end | min | source |
| --- | --- | --- | ---: | --- |
| start, before round 1 | 12-01 15:18 | 12-01 15:18 | 0.0 | STATUS |
| coder and inspector (one record) | 12-01 15:18 | 12-01 15:44 | 25.6 | STATUS |
| coder and inspector (one record) round 2 | 12-01 15:44 | 12-01 16:09 | 24.6 | STATUS |
| commit | 12-01 16:09 | 12-01 16:09 | 0.2 | STATUS |
| pre-push just check | 12-01 16:09 | 12-01 16:16 | 6.8 | STATUS |
| pre-push eval-dry-run | 12-01 16:16 | 12-01 16:16 | 0.0 | STATUS |
| push and PR open | 12-01 16:16 | 12-01 16:16 | 0.5 | STATUS |
| rebase or restack | 12-01 16:16 | 12-01 16:34 | 17.9 | STATUS |
| between rounds | 12-01 16:34 | 12-01 16:34 | 0.0 | STATUS |
| coder and inspector (one record) round 3 | 12-01 16:34 | 12-01 16:53 | 18.8 | STATUS |
| inspector round 3 | 12-01 16:53 | 12-01 16:53 | 0.0 | STATUS |
| commit | 12-01 16:53 | 12-01 16:53 | 0.0 | STATUS |
| just check after the first ship | 12-01 16:53 | 12-01 17:00 | 7.5 | STATUS |
| eval-dry-run after the first ship | 12-01 17:00 | 12-01 17:00 | 0.0 | STATUS |
| ship again | 12-01 17:00 | 12-01 17:00 | 0.1 | STATUS |
| verification | 12-01 17:00 | 12-01 17:16 | 15.6 | STATUS |
| CI wait | 12-01 17:16 | 12-01 17:18 | 1.6 | STATUS |
| description writing | 12-01 17:18 | 12-01 17:18 | 0.0 | STATUS |
| description pass: NOT VERIFIED | 12-01 17:18 | 12-01 17:25 | 7.4 | STATUS |
| description writing | 12-01 17:25 | 12-01 17:26 | 1.0 | STATUS |
| description pass | 12-01 17:26 | 12-01 17:28 | 2.0 | STATUS |
| hand-back | 12-01 17:28 | 12-01 17:28 | 0.2 | STATUS |
| ship again | 12-01 17:28 | 12-01 17:28 | 0.1 | STATUS |
| hand-back | 12-01 17:28 | 12-01 17:28 | 0.2 | STATUS |
| (inside the rows above) local eval-dry-run | 12-01 16:55 | 12-01 17:00 | 4.8 | gate log, its own time; start and end are file times, approximate |
| (inside the rows above) local eval-dry-run | 12-01 16:11 | 12-01 16:15 | 4.6 | gate log, its own time; start and end are file times, approximate |
| (inside the rows above) local just check | 12-01 16:53 | 12-01 16:55 | 2.3 | gate log, its own time (pytest's); start and end are file times, approximate |
| (inside the rows above) local just check | 12-01 16:09 | 12-01 16:11 | 1.7 | gate log, its own time (pytest's); start and end are file times, approximate |
| (parallel) CI at 18eb1e0: success | 12-01 16:16 | 12-01 16:26 | 9.8 | forge |
| (parallel) CI at 051ad38: success | 12-01 17:00 | 12-01 17:13 | 12.8 | forge |
| (not counted) wait for the owner's merge | 12-01 17:28 | 12-01 17:42 | 13.8 | forge |

### batch-33 CR-516, PR 496

Go 12-01 18:51 (STATUS: first dated step); ready 12-01 21:06 at 5c2c122; **134 min**; rounds 2; open to go 10 min; merge wait 129 min.

| step | start | end | min | source |
| --- | --- | --- | ---: | --- |
| investigation | 12-01 18:51 | 12-01 19:07 | 15.5 | STATUS |
| start, before round 1 | 12-01 19:07 | 12-01 19:07 | 0.0 | STATUS |
| coder round 1 | 12-01 19:07 | 12-01 19:27 | 20.0 | STATUS |
| inspector round 1 | 12-01 19:27 | 12-01 19:42 | 15.1 | STATUS |
| between rounds | 12-01 19:42 | 12-01 19:42 | 0.0 | STATUS |
| coder round 2 | 12-01 19:42 | 12-01 19:48 | 5.6 | STATUS |
| inspector round 2 | 12-01 19:48 | 12-01 19:49 | 1.1 | STATUS |
| commit | 12-01 19:49 | 12-01 19:49 | 0.3 | STATUS |
| pre-push just check | 12-01 19:49 | 12-01 20:21 | 31.8 | STATUS |
| push and PR open | 12-01 20:21 | 12-01 20:21 | 0.4 | STATUS |
| verification | 12-01 20:21 | 12-01 20:25 | 3.3 | STATUS |
| CI wait | 12-01 20:25 | 12-01 20:41 | 16.2 | STATUS |
| to a blocked hand-back | 12-01 20:41 | 12-01 20:42 | 1.2 | STATUS |
| wait (blocked) | 12-01 20:42 | 12-01 20:43 | 0.8 | STATUS |
| rebase or restack | 12-01 20:43 | 12-01 20:43 | 0.1 | STATUS |
| rebase or restack | 12-01 20:43 | 12-01 20:43 | 0.0 | STATUS |
| ship again | 12-01 20:43 | 12-01 21:05 | 22.0 | STATUS |
| verification: NOT VERIFIED | 12-01 21:05 | 12-01 21:06 | 1.0 | STATUS |
| hand-back | 12-01 21:06 | 12-01 21:06 | 0.0 | STATUS |
| (inside the rows above) local just check | 12-01 19:49 | 12-01 19:52 | 2.8 | gate log, its own time (pytest's); start and end are file times, approximate |
| (parallel) CI at 5c2c122: success | 12-01 20:21 | 12-01 20:40 | 19.2 | forge |
| (parallel) CI at b27aca7: success | 12-01 20:43 | 12-01 20:57 | 14.3 | forge |
| (not counted) wait for the owner's merge | 12-01 21:06 | 12-01 23:15 | 128.8 | forge |

### batch-33 CR-517, PR 499

Go 12-01 19:11 (STATUS: first dated step); ready 12-01 21:26 at f0af479; **135 min**; rounds 3; open to go 30 min; merge wait 109 min.

| step | start | end | min | source |
| --- | --- | --- | ---: | --- |
| investigation | 12-01 19:11 | 12-01 19:11 | 0.0 | STATUS |
| start, before round 1 | 12-01 19:11 | 12-01 19:11 | 0.1 | STATUS |
| coder round 1 | 12-01 19:11 | 12-01 19:29 | 17.9 | STATUS |
| inspector round 1: fix required | 12-01 19:29 | 12-01 19:32 | 3.7 | STATUS |
| to a blocked hand-back | 12-01 19:32 | 12-01 19:32 | 0.0 | STATUS |
| wait (blocked) | 12-01 19:32 | 12-01 19:37 | 4.7 | STATUS |
| coder round 2 | 12-01 19:37 | 12-01 19:55 | 17.8 | STATUS |
| inspector round 2 | 12-01 19:55 | 12-01 19:58 | 2.9 | STATUS |
| between rounds | 12-01 19:58 | 12-01 19:58 | 0.0 | STATUS |
| coder round 3 | 12-01 19:58 | 12-01 20:15 | 17.4 | STATUS |
| inspector round 3 | 12-01 20:15 | 12-01 20:16 | 1.4 | STATUS |
| pre-push just check | 12-01 20:16 | 12-01 20:22 | 5.4 | STATUS |
| pre-push eval-dry-run | 12-01 20:22 | 12-01 20:26 | 4.4 | STATUS |
| commit | 12-01 20:26 | 12-01 20:27 | 0.2 | STATUS |
| push and PR open | 12-01 20:27 | 12-01 20:27 | 0.3 | STATUS |
| CI wait | 12-01 20:27 | 12-01 20:44 | 16.7 | STATUS |
| verification | 12-01 20:44 | 12-01 20:49 | 5.1 | STATUS |
| rebase or restack | 12-01 20:49 | 12-01 20:58 | 9.2 | STATUS |
| inspector round 3 | 12-01 20:58 | 12-01 21:01 | 3.1 | STATUS |
| just check after the first ship | 12-01 21:01 | 12-01 21:04 | 3.1 | STATUS |
| eval-dry-run after the first ship | 12-01 21:04 | 12-01 21:09 | 5.3 | STATUS |
| ship again | 12-01 21:09 | 12-01 21:10 | 0.2 | STATUS |
| ship again | 12-01 21:10 | 12-01 21:10 | 0.1 | STATUS |
| commit | 12-01 21:10 | 12-01 21:10 | 0.3 | STATUS |
| CI wait | 12-01 21:10 | 12-01 21:21 | 11.5 | STATUS |
| verification | 12-01 21:21 | 12-01 21:25 | 4.0 | STATUS |
| ship again | 12-01 21:25 | 12-01 21:26 | 0.5 | STATUS |
| hand-back | 12-01 21:26 | 12-01 21:26 | 0.0 | STATUS |
| (inside the rows above) local just check: red | 12-01 19:15 | 12-01 19:19 | 3.0 | gate log, its own time (pytest's); start and end are file times, approximate |
| (inside the rows above) local eval-dry-run | 12-01 19:19 | 12-01 19:26 | 6.5 | gate log, its own time; start and end are file times, approximate |
| (inside the rows above) local just check | 12-01 19:41 | 12-01 19:45 | 3.9 | gate log, its own time (pytest's); start and end are file times, approximate |
| (inside the rows above) local eval-dry-run | 12-01 19:45 | 12-01 19:51 | 6.1 | gate log, its own time; start and end are file times, approximate |
| (inside the rows above) local just check | 12-01 20:00 | 12-01 20:05 | 4.8 | gate log, its own time (pytest's); start and end are file times, approximate |
| (inside the rows above) local eval-dry-run | 12-01 20:05 | 12-01 20:15 | 9.3 | gate log, its own time; start and end are file times, approximate |
| (inside the rows above) local just check | 12-01 20:18 | 12-01 20:22 | 4.0 | gate log, its own time (pytest's); start and end are file times, approximate |
| (inside the rows above) local eval-dry-run | 12-01 20:22 | 12-01 20:26 | 4.3 | gate log, its own time; start and end are file times, approximate |
| (inside the rows above) local just check | 12-01 21:01 | 12-01 21:04 | 2.8 | gate log, its own time (pytest's); start and end are file times, approximate |
| (inside the rows above) local eval-dry-run | 12-01 21:04 | 12-01 21:09 | 5.1 | gate log, its own time; start and end are file times, approximate |
| (inside the rows above) local just check | 12-01 20:54 | 12-01 20:57 | 2.8 | gate log, its own time (pytest's); start and end are file times, approximate |
| (inside the rows above) local just check: red | 12-01 20:50 | 12-01 20:54 | 3.2 | gate log, its own time (pytest's); start and end are file times, approximate |
| (parallel) CI at aae1a3c: success | 12-01 20:27 | 12-01 20:43 | 16.2 | forge |
| (parallel) CI at f0af479: success | 12-01 21:10 | 12-01 21:21 | 11.5 | forge |
| (not counted) wait for the owner's merge | 12-01 21:26 | 12-01 23:15 | 108.7 | forge |

### batch-33 CR-518, PR 504

Go 12-01 21:27 (STATUS: first dated step); ready 12-01 22:32 at 0830cbb; **65 min**; rounds 1; open to go 166 min; merge wait 489 min.

| step | start | end | min | source |
| --- | --- | --- | ---: | --- |
| start, before round 1 | 12-01 21:27 | 12-01 21:27 | 0.0 | STATUS |
| coder and inspector (one record) round 1 | 12-01 21:27 | 12-01 21:40 | 13.5 | STATUS |
| commit | 12-01 21:40 | 12-01 21:41 | 0.3 | STATUS |
| pre-push just check | 12-01 21:41 | 12-01 21:47 | 6.0 | STATUS |
| push and PR open | 12-01 21:47 | 12-01 21:47 | 0.7 | STATUS |
| verification | 12-01 21:47 | 12-01 21:52 | 4.3 | STATUS |
| ship again | 12-01 21:52 | 12-01 22:08 | 16.0 | STATUS |
| verification: NOT VERIFIED | 12-01 22:08 | 12-01 22:11 | 2.9 | STATUS |
| ship again | 12-01 22:11 | 12-01 22:11 | 0.3 | STATUS |
| verification | 12-01 22:11 | 12-01 22:12 | 0.6 | STATUS |
| CI wait | 12-01 22:12 | 12-01 22:32 | 20.4 | STATUS |
| ship again | 12-01 22:32 | 12-01 22:32 | 0.1 | STATUS |
| hand-back | 12-01 22:32 | 12-01 22:32 | 0.0 | STATUS |
| (inside the rows above) local just check | 12-01 21:41 | 12-01 21:47 | 5.4 | gate log, its own time (pytest's); start and end are file times, approximate |
| (inside the rows above) local just check | 12-01 21:30 | 12-01 21:35 | 3.9 | gate log, its own time (pytest's); start and end are file times, approximate |
| (parallel) CI at f3b6652: success | 12-01 21:47 | 12-01 22:07 | 19.8 | forge |
| (parallel) CI at 0830cbb: success | 12-01 22:08 | 12-01 22:32 | 24.1 | forge |
| (not counted) wait for the owner's merge | 12-01 22:32 | 12-02 06:41 | 488.7 | forge |

### batch-33 CR-519, PR 508

Go 12-01 22:33 (STATUS: first dated step); ready 12-01 23:12 at fc52f44; **39 min**; rounds 2; open to go 232 min; merge wait 449 min.

| step | start | end | min | source |
| --- | --- | --- | ---: | --- |
| start, before round 1 | 12-01 22:33 | 12-01 22:33 | 0.0 | STATUS |
| coder round 1 | 12-01 22:33 | 12-01 22:41 | 7.7 | STATUS |
| between rounds | 12-01 22:41 | 12-01 22:42 | 1.1 | STATUS |
| coder and inspector (one record) round 2 | 12-01 22:42 | 12-01 22:53 | 10.6 | STATUS |
| commit | 12-01 22:53 | 12-01 22:53 | 0.2 | STATUS |
| pre-push just check | 12-01 22:53 | 12-01 22:56 | 2.9 | STATUS |
| push and PR open | 12-01 22:56 | 12-01 22:56 | 0.4 | STATUS |
| CI wait | 12-01 22:56 | 12-01 23:08 | 12.0 | STATUS |
| verification | 12-01 23:08 | 12-01 23:12 | 3.4 | STATUS |
| verification | 12-01 23:12 | 12-01 23:12 | 0.2 | STATUS |
| ship again | 12-01 23:12 | 12-01 23:12 | 0.5 | STATUS |
| hand-back | 12-01 23:12 | 12-01 23:12 | 0.1 | STATUS |
| (parallel) CI at fc52f44: success | 12-01 22:56 | 12-01 23:08 | 11.7 | forge |
| (not counted) wait for the owner's merge | 12-01 23:12 | 12-02 06:41 | 448.6 | forge |

### batch-33 CR-520, PR 513

Go 12-01 23:13 (STATUS: first dated step); ready 12-02 01:44 at f95efe1; **151 min**; rounds 3; open to go 272 min; merge wait 553 min.

| step | start | end | min | source |
| --- | --- | --- | ---: | --- |
| start, before round 1 | 12-01 23:13 | 12-01 23:13 | 0.0 | STATUS |
| coder and inspector (one record) | 12-01 23:13 | 12-01 23:23 | 10.2 | STATUS |
| coder and inspector (one record) round 2 | 12-01 23:23 | 12-02 00:41 | 78.3 | STATUS |
| between rounds | 12-02 00:41 | 12-02 00:42 | 0.1 | STATUS |
| coder and inspector (one record) round 3 | 12-02 00:42 | 12-02 00:53 | 11.8 | STATUS |
| commit | 12-02 00:53 | 12-02 00:54 | 0.4 | STATUS |
| pre-push just check | 12-02 00:54 | 12-02 01:03 | 9.5 | STATUS |
| pre-push eval-dry-run | 12-02 01:03 | 12-02 01:16 | 12.5 | STATUS |
| push and PR open | 12-02 01:16 | 12-02 01:17 | 1.4 | STATUS |
| CI wait | 12-02 01:17 | 12-02 01:31 | 13.9 | STATUS |
| verification | 12-02 01:31 | 12-02 01:43 | 11.6 | STATUS |
| hand-back | 12-02 01:43 | 12-02 01:44 | 1.0 | STATUS |
| (inside the rows above) local eval-dry-run | 12-01 23:47 | 12-02 00:10 | 22.8 | gate log, its own time; start and end are file times, approximate |
| (inside the rows above) local just check | 12-01 23:30 | 12-01 23:47 | 7.7 | gate log, its own time (pytest's); start and end are file times, approximate |
| (inside the rows above) local eval-dry-run | 12-02 01:03 | 12-02 01:16 | 12.2 | gate log, its own time; start and end are file times, approximate |
| (inside the rows above) local just check | 12-02 00:56 | 12-02 01:03 | 7.1 | gate log, its own time (pytest's); start and end are file times, approximate |
| (parallel) CI at f95efe1: success | 12-02 01:17 | 12-02 01:31 | 14.1 | forge |
| (not counted) wait for the owner's merge | 12-02 01:44 | 12-02 10:57 | 552.7 | forge |

### batch-33 CR-521, PR 517

Go 12-02 01:45 (STATUS: first dated step); ready 12-02 03:14 at 6a1820e; **89 min**; rounds 1; open to go 424 min; merge wait 463 min.

| step | start | end | min | source |
| --- | --- | --- | ---: | --- |
| start, before round 1 | 12-02 01:45 | 12-02 01:45 | 0.0 | STATUS |
| coder and inspector (one record) round 1, committed | 12-02 01:45 | 12-02 02:34 | 48.9 | STATUS |
| pre-push just check | 12-02 02:34 | 12-02 02:38 | 4.3 | STATUS |
| pre-push eval-dry-run | 12-02 02:38 | 12-02 02:57 | 19.3 | STATUS |
| push and PR open | 12-02 02:57 | 12-02 02:58 | 0.5 | STATUS |
| CI wait | 12-02 02:58 | 12-02 03:07 | 9.4 | STATUS |
| verification | 12-02 03:07 | 12-02 03:11 | 4.0 | STATUS |
| description writing | 12-02 03:11 | 12-02 03:12 | 0.5 | STATUS |
| ship again | 12-02 03:12 | 12-02 03:13 | 1.5 | STATUS |
| hand-back | 12-02 03:13 | 12-02 03:14 | 0.2 | STATUS |
| (inside the rows above) local just check | 12-02 02:06 | 12-02 02:19 | 10.1 | gate log, its own time (pytest's); start and end are file times, approximate |
| (inside the rows above) local just check | 12-02 02:34 | 12-02 02:38 | 4.0 | gate log, its own time (pytest's); start and end are file times, approximate |
| (inside the rows above) local eval-dry-run | 12-02 02:48 | 12-02 02:57 | 8.8 | gate log, its own time; start and end are file times, approximate |
| (parallel) CI at 6a1820e: success | 12-02 02:58 | 12-02 03:07 | 9.4 | forge |
| (not counted) wait for the owner's merge | 12-02 03:14 | 12-02 10:57 | 463.1 | forge |

### batch-33 CR-524, PR -

Go 12-02 08:45 (STATUS: first dated step); ready 12-04 09:10 at 4b0fe51; **2905 min**; rounds 0; open to go 844 min; merge wait nan min.

| step | start | end | min | source |
| --- | --- | --- | ---: | --- |
| to a blocked hand-back | 12-02 08:45 | 12-02 08:45 | 0.2 | STATUS |
| wait (blocked) | 12-02 08:45 | 12-02 11:02 | 137.2 | STATUS |
| to a blocked hand-back | 12-02 11:02 | 12-04 08:47 | 2745.0 | STATUS |
| wait (blocked) | 12-04 08:47 | 12-04 08:55 | 7.6 | STATUS |
| local long gate | 12-04 08:55 | 12-04 09:07 | 12.7 | STATUS |
| to a blocked hand-back | 12-04 09:07 | 12-04 09:08 | 0.3 | STATUS |
| wait (blocked) | 12-04 09:08 | 12-04 09:10 | 1.8 | STATUS |
| hand-back | 12-04 09:10 | 12-04 09:10 | 0.1 | STATUS |
| (inside the rows above) local long gate | 12-04 08:55 | 12-04 09:07 | 12.2 | gate log, its own time; start and end are file times, approximate |
| (inside the rows above) local just check | 12-04 08:36 | 12-04 08:40 | 3.0 | gate log, its own time (pytest's); start and end are file times, approximate |
| (inside the rows above) local eval-dry-run | 12-04 08:40 | 12-04 08:47 | 7.0 | gate log, its own time; start and end are file times, approximate |

### batch-33 CR-527, PR 497

Go 12-01 20:07 (STATUS: first dated step); ready 12-01 20:39 at 0ba8328; **32 min**; rounds 1; open to go 86 min; merge wait 67 min.

| step | start | end | min | source |
| --- | --- | --- | ---: | --- |
| local long gate: red | 12-01 20:07 | 12-01 20:07 | 0.0 | STATUS |
| start, before round 1 | 12-01 20:07 | 12-01 20:07 | 0.7 | STATUS |
| coder and inspector (one record) round 1 | 12-01 20:07 | 12-01 20:14 | 6.1 | STATUS |
| commit | 12-01 20:14 | 12-01 20:16 | 2.9 | STATUS |
| pre-push just check | 12-01 20:16 | 12-01 20:21 | 4.2 | STATUS |
| push and PR open | 12-01 20:21 | 12-01 20:21 | 0.7 | STATUS |
| CI wait | 12-01 20:21 | 12-01 20:35 | 13.4 | STATUS |
| verification | 12-01 20:35 | 12-01 20:39 | 4.0 | STATUS |
| ship again | 12-01 20:39 | 12-01 20:39 | 0.4 | STATUS |
| hand-back | 12-01 20:39 | 12-01 20:39 | 0.0 | STATUS |
| (inside the rows above) local long gate: red | 12-01 19:51 | 12-01 20:07 | 15.8 | gate log, its own time; start and end are file times, approximate |
| (parallel) CI at 0ba8328: success | 12-01 20:21 | 12-01 20:35 | 13.4 | forge |
| (not counted) wait for the owner's merge | 12-01 20:39 | 12-01 21:47 | 67.4 | forge |

### batch-33 CR-528, PR 498

Go 12-01 19:51 (STATUS: first dated step); ready 12-01 20:37 at 2b67758; **47 min**; rounds 1; open to go 70 min; merge wait 70 min.

| step | start | end | min | source |
| --- | --- | --- | ---: | --- |
| start, before round 1 | 12-01 19:51 | 12-01 19:51 | 0.0 | STATUS |
| coder and inspector (one record) round 1 | 12-01 19:51 | 12-01 20:11 | 20.1 | STATUS |
| commit | 12-01 20:11 | 12-01 20:11 | 0.1 | STATUS |
| pre-push just check | 12-01 20:11 | 12-01 20:14 | 2.9 | STATUS |
| pre-push eval-dry-run | 12-01 20:14 | 12-01 20:21 | 7.4 | STATUS |
| push and PR open | 12-01 20:21 | 12-01 20:22 | 0.3 | STATUS |
| CI wait | 12-01 20:22 | 12-01 20:34 | 12.8 | STATUS |
| verification | 12-01 20:34 | 12-01 20:37 | 2.3 | STATUS |
| ship again | 12-01 20:37 | 12-01 20:37 | 0.4 | STATUS |
| hand-back | 12-01 20:37 | 12-01 20:37 | 0.2 | STATUS |
| (inside the rows above) local just check | 12-01 20:11 | 12-01 20:14 | 2.6 | gate log, its own time (pytest's); start and end are file times, approximate |
| (inside the rows above) local eval-dry-run | 12-01 20:14 | 12-01 20:21 | 7.2 | gate log, its own time; start and end are file times, approximate |
| (parallel) CI at 2b67758: success | 12-01 20:22 | 12-01 20:34 | 12.3 | forge |
| (not counted) wait for the owner's merge | 12-01 20:37 | 12-01 21:47 | 69.6 | forge |

### batch-33 CR-529, PR 501

Go 12-01 20:38 (STATUS: first dated step); ready 12-01 21:04 at 007cfe7; **25 min**; rounds 1; open to go 117 min; merge wait 577 min.

| step | start | end | min | source |
| --- | --- | --- | ---: | --- |
| start, before round 1 | 12-01 20:38 | 12-01 20:38 | 0.0 | STATUS |
| coder and inspector (one record) round 1 | 12-01 20:38 | 12-01 20:45 | 6.2 | STATUS |
| commit | 12-01 20:45 | 12-01 20:45 | 0.1 | STATUS |
| pre-push just check | 12-01 20:45 | 12-01 20:48 | 2.8 | STATUS |
| push and PR open | 12-01 20:48 | 12-01 20:48 | 0.5 | STATUS |
| CI wait | 12-01 20:48 | 12-01 21:02 | 13.6 | STATUS |
| verification | 12-01 21:02 | 12-01 21:03 | 1.6 | STATUS |
| verification | 12-01 21:03 | 12-01 21:03 | 0.2 | STATUS |
| ship again | 12-01 21:03 | 12-01 21:04 | 0.4 | STATUS |
| hand-back | 12-01 21:04 | 12-01 21:04 | 0.0 | STATUS |
| (inside the rows above) local just check | 12-01 20:45 | 12-01 20:47 | 2.6 | gate log, its own time (pytest's); start and end are file times, approximate |
| (parallel) CI at 007cfe7: success | 12-01 20:48 | 12-01 21:01 | 13.5 | forge |
| (not counted) wait for the owner's merge | 12-01 21:04 | 12-02 06:41 | 577.1 | forge |

### batch-33 CR-530, PR 503

Go 12-01 20:43 (STATUS: first dated step); ready 12-01 22:19 at 72e905f; **96 min**; rounds 1; open to go 122 min; merge wait 56 min.

| step | start | end | min | source |
| --- | --- | --- | ---: | --- |
| start, before round 1 | 12-01 20:43 | 12-01 20:43 | 0.0 | STATUS |
| coder round 1 | 12-01 20:43 | 12-01 21:11 | 27.8 | STATUS |
| inspector round 1 | 12-01 21:11 | 12-01 21:15 | 4.1 | STATUS |
| commit | 12-01 21:15 | 12-01 21:15 | 0.2 | STATUS |
| pre-push just check | 12-01 21:15 | 12-01 21:18 | 2.8 | STATUS |
| pre-push eval-dry-run | 12-01 21:18 | 12-01 21:23 | 5.2 | STATUS |
| push and PR open | 12-01 21:23 | 12-01 21:24 | 0.7 | STATUS |
| CI wait | 12-01 21:24 | 12-01 21:39 | 15.3 | STATUS |
| verification | 12-01 21:39 | 12-01 21:52 | 12.6 | STATUS |
| ship again | 12-01 21:52 | 12-01 21:52 | 0.4 | STATUS |
| rebase or restack | 12-01 21:52 | 12-01 21:53 | 0.7 | STATUS |
| ship again | 12-01 21:53 | 12-01 21:53 | 0.2 | STATUS |
| CI wait | 12-01 21:53 | 12-01 22:18 | 25.1 | STATUS |
| ship again | 12-01 22:18 | 12-01 22:19 | 0.2 | STATUS |
| verification: NOT VERIFIED | 12-01 22:19 | 12-01 22:19 | 0.2 | STATUS |
| hand-back | 12-01 22:19 | 12-01 22:19 | 0.0 | STATUS |
| (inside the rows above) local just check | 12-01 21:15 | 12-01 21:18 | 2.4 | gate log, its own time (pytest's); start and end are file times, approximate |
| (inside the rows above) local eval-dry-run | 12-01 21:18 | 12-01 21:23 | 5.0 | gate log, its own time; start and end are file times, approximate |
| (inside the rows above) local eval-dry-run | 12-01 21:03 | 12-01 21:10 | 6.9 | gate log, its own time; start and end are file times, approximate |
| (inside the rows above) local just check | 12-01 20:57 | 12-01 21:03 | 5.0 | gate log, its own time (pytest's); start and end are file times, approximate |
| (parallel) CI at a85f463: success | 12-01 21:24 | 12-01 21:39 | 14.7 | forge |
| (parallel) CI at 72e905f: success | 12-01 21:53 | 12-01 22:18 | 24.9 | forge |
| (not counted) wait for the owner's merge | 12-01 22:19 | 12-01 23:15 | 56.2 | forge |

### batch-33 CR-531, PR 502

Go 12-01 20:43 (STATUS: first dated step); ready 12-01 22:25 at 9e738ec; **102 min**; rounds 2; open to go 122 min; merge wait 50 min.

| step | start | end | min | source |
| --- | --- | --- | ---: | --- |
| start, before round 1 | 12-01 20:43 | 12-01 20:43 | 0.0 | STATUS |
| coder and inspector (one record) round 1 | 12-01 20:43 | 12-01 21:11 | 28.4 | STATUS |
| commit | 12-01 21:11 | 12-01 21:11 | 0.2 | STATUS |
| pre-push just check | 12-01 21:11 | 12-01 21:20 | 8.3 | STATUS |
| pre-push eval-dry-run | 12-01 21:20 | 12-01 21:20 | 0.0 | STATUS |
| push and PR open | 12-01 21:20 | 12-01 21:20 | 0.5 | STATUS |
| CI wait | 12-01 21:20 | 12-01 21:35 | 15.3 | STATUS |
| between rounds | 12-01 21:35 | 12-01 21:35 | 0.0 | STATUS |
| coder and inspector (one record) round 2 | 12-01 21:35 | 12-01 21:50 | 14.5 | STATUS |
| commit | 12-01 21:50 | 12-01 21:50 | 0.1 | STATUS |
| rebase or restack | 12-01 21:50 | 12-01 21:53 | 3.5 | STATUS |
| ship again | 12-01 21:53 | 12-01 21:54 | 0.2 | STATUS |
| ship again | 12-01 21:54 | 12-01 22:03 | 9.6 | STATUS |
| CI wait | 12-01 22:03 | 12-01 22:17 | 13.9 | STATUS |
| verification | 12-01 22:17 | 12-01 22:23 | 6.2 | STATUS |
| ship again | 12-01 22:23 | 12-01 22:24 | 1.1 | STATUS |
| hand-back | 12-01 22:24 | 12-01 22:25 | 0.3 | STATUS |
| (inside the rows above) local just check | 12-01 20:57 | 12-01 21:08 | 2.9 | gate log, its own time (pytest's); start and end are file times, approximate |
| (parallel) CI at 7006ebb: success | 12-01 21:20 | 12-01 21:34 | 14.5 | forge |
| (parallel) CI at 9e738ec: success | 12-01 21:54 | 12-01 22:17 | 23.2 | forge |
| (not counted) wait for the owner's merge | 12-01 22:25 | 12-01 23:15 | 50.2 | forge |

### batch-33 CR-532, PR 505

Go 12-01 21:27 (STATUS: first dated step); ready 12-01 22:41 at 07d3463; **74 min**; rounds 1; open to go 166 min; merge wait 480 min.

| step | start | end | min | source |
| --- | --- | --- | ---: | --- |
| start, before round 1 | 12-01 21:27 | 12-01 21:27 | 0.0 | STATUS |
| coder and inspector (one record) round 1 | 12-01 21:27 | 12-01 21:40 | 12.9 | STATUS |
| commit | 12-01 21:40 | 12-01 21:40 | 0.2 | STATUS |
| pre-push just check | 12-01 21:40 | 12-01 21:46 | 6.4 | STATUS |
| push and PR open | 12-01 21:46 | 12-01 21:47 | 1.1 | STATUS |
| commit | 12-01 21:47 | 12-01 22:07 | 19.7 | STATUS |
| ship again | 12-01 22:07 | 12-01 22:07 | 0.3 | STATUS |
| ship again | 12-01 22:07 | 12-01 22:08 | 0.3 | STATUS |
| CI wait | 12-01 22:08 | 12-01 22:26 | 18.6 | STATUS |
| verification | 12-01 22:26 | 12-01 22:29 | 2.7 | STATUS |
| verification | 12-01 22:29 | 12-01 22:30 | 0.4 | STATUS |
| CI wait | 12-01 22:30 | 12-01 22:41 | 11.2 | STATUS |
| hand-back | 12-01 22:41 | 12-01 22:41 | 0.1 | STATUS |
| (inside the rows above) local just check | 12-01 21:40 | 12-01 21:46 | 5.7 | gate log, its own time (pytest's); start and end are file times, approximate |
| (parallel) CI at 24251d7: success | 12-01 21:47 | 12-01 22:19 | 32.2 | forge |
| (parallel) CI at 07d3463: success | 12-01 22:07 | 12-01 22:40 | 33.1 | forge |
| (not counted) wait for the owner's merge | 12-01 22:41 | 12-02 06:41 | 480.2 | forge |

### batch-33 CR-533, PR 511

Go 12-01 23:37 (STATUS: first dated step); ready 12-02 00:27 at cec5188; **50 min**; rounds 1; open to go 296 min; merge wait 629 min.

| step | start | end | min | source |
| --- | --- | --- | ---: | --- |
| start, before round 1 | 12-01 23:37 | 12-01 23:37 | 0.0 | STATUS |
| coder round 1 | 12-01 23:37 | 12-02 00:00 | 23.2 | STATUS |
| inspector round 1 | 12-02 00:00 | 12-02 00:02 | 1.9 | STATUS |
| commit | 12-02 00:02 | 12-02 00:02 | 0.2 | STATUS |
| push and PR open | 12-02 00:02 | 12-02 00:11 | 8.4 | STATUS |
| CI wait | 12-02 00:11 | 12-02 00:24 | 13.0 | STATUS |
| verification | 12-02 00:24 | 12-02 00:26 | 2.7 | STATUS |
| ship again | 12-02 00:26 | 12-02 00:27 | 0.9 | STATUS |
| hand-back | 12-02 00:27 | 12-02 00:27 | 0.2 | STATUS |
| (inside the rows above) local just check | 12-02 00:02 | 12-02 00:04 | 1.9 | gate log, file times: approximate |
| (parallel) CI at cec5188: success | 12-02 00:10 | 12-02 00:23 | 13.1 | forge |
| (not counted) wait for the owner's merge | 12-02 00:27 | 12-02 10:57 | 629.3 | forge |

### batch-33 CR-534, PR 507

Go 12-01 22:20 (STATUS: first dated step); ready 12-01 23:02 at 15b8453; **42 min**; rounds 1; open to go 219 min; merge wait 715 min.

| step | start | end | min | source |
| --- | --- | --- | ---: | --- |
| start, before round 1 | 12-01 22:20 | 12-01 22:20 | 0.0 | STATUS |
| coder and inspector (one record) round 1 | 12-01 22:20 | 12-01 22:33 | 12.4 | STATUS |
| commit | 12-01 22:33 | 12-01 22:33 | 0.2 | STATUS |
| pre-push just check | 12-01 22:33 | 12-01 22:35 | 2.5 | STATUS |
| pre-push eval-dry-run | 12-01 22:35 | 12-01 22:43 | 7.3 | STATUS |
| push and PR open | 12-01 22:43 | 12-01 22:44 | 1.6 | STATUS |
| CI wait | 12-01 22:44 | 12-01 22:56 | 12.2 | STATUS |
| verification | 12-01 22:56 | 12-01 23:02 | 5.2 | STATUS |
| ship again | 12-01 23:02 | 12-01 23:02 | 0.4 | STATUS |
| hand-back | 12-01 23:02 | 12-01 23:02 | 0.0 | STATUS |
| (inside the rows above) local just check | 12-01 22:33 | 12-01 22:35 | 2.3 | gate log, its own time (pytest's); start and end are file times, approximate |
| (inside the rows above) local eval-dry-run | 12-01 22:35 | 12-01 22:43 | 7.2 | gate log, its own time; start and end are file times, approximate |
| (parallel) CI at 15b8453: success | 12-01 22:44 | 12-01 22:56 | 12.2 | forge |
| (not counted) wait for the owner's merge | 12-01 23:02 | 12-02 10:57 | 714.6 | forge |

### batch-33 CR-535, PR 514

Go 12-01 23:38 (STATUS: first dated step); ready 12-02 01:58 at f590181; **140 min**; rounds 3; open to go 297 min; merge wait 539 min.

| step | start | end | min | source |
| --- | --- | --- | ---: | --- |
| start, before round 1 | 12-01 23:38 | 12-01 23:38 | 0.0 | STATUS |
| coder and inspector (one record) round 1: fix required | 12-01 23:38 | 12-02 00:21 | 42.5 | STATUS |
| between rounds | 12-02 00:21 | 12-02 00:21 | 0.0 | STATUS |
| coder and inspector (one record) | 12-02 00:21 | 12-02 01:03 | 42.0 | STATUS |
| pre-push just check | 12-02 01:03 | 12-02 01:18 | 15.1 | STATUS |
| pre-push eval-dry-run | 12-02 01:18 | 12-02 01:25 | 6.8 | STATUS |
| push and PR open | 12-02 01:25 | 12-02 01:26 | 1.1 | STATUS |
| CI wait | 12-02 01:26 | 12-02 01:40 | 13.9 | STATUS |
| verification | 12-02 01:40 | 12-02 01:54 | 14.3 | STATUS |
| description writing | 12-02 01:54 | 12-02 01:55 | 0.7 | STATUS |
| ship again | 12-02 01:55 | 12-02 01:58 | 3.0 | STATUS |
| hand-back | 12-02 01:58 | 12-02 01:58 | 0.1 | STATUS |
| (inside the rows above) local just check | 12-02 00:51 | 12-02 00:58 | 5.9 | gate log, its own time (pytest's); start and end are file times, approximate |
| (inside the rows above) local just check | 12-02 01:05 | 12-02 01:10 | 4.2 | gate log, its own time (pytest's); start and end are file times, approximate |
| (inside the rows above) local just check | 12-02 01:12 | 12-02 01:18 | 5.4 | gate log, its own time (pytest's); start and end are file times, approximate |
| (inside the rows above) local eval-dry-run | 12-02 01:18 | 12-02 01:25 | 6.7 | gate log, its own time; start and end are file times, approximate |
| (inside the rows above) local just check | 12-02 01:50 | 12-02 01:54 | 3.6 | gate log, its own time (pytest's); start and end are file times, approximate |
| (parallel) CI at f590181: success | 12-02 01:25 | 12-02 01:39 | 14.0 | forge |
| (not counted) wait for the owner's merge | 12-02 01:58 | 12-02 10:57 | 539.0 | forge |

### batch-33 CR-536, PR 512

Go 12-01 23:38 (STATUS: first dated step); ready 12-02 00:29 at 691f916; **51 min**; rounds 1; open to go 297 min; merge wait 628 min.

| step | start | end | min | source |
| --- | --- | --- | ---: | --- |
| start, before round 1 | 12-01 23:38 | 12-01 23:38 | 0.0 | STATUS |
| pre-push just check | 12-01 23:38 | 12-02 00:14 | 35.8 | STATUS |
| push and PR open | 12-02 00:14 | 12-02 00:15 | 1.1 | STATUS |
| verification | 12-02 00:15 | 12-02 00:20 | 5.1 | STATUS |
| CI wait | 12-02 00:20 | 12-02 00:29 | 8.5 | STATUS |
| hand-back | 12-02 00:29 | 12-02 00:29 | 0.2 | STATUS |
| (inside the rows above) local just check | 12-01 23:54 | 12-02 00:01 | 7.3 | gate log, its own time (pytest's); start and end are file times, approximate |
| (inside the rows above) local eval-dry-run | 12-02 00:01 | 12-02 00:14 | 12.2 | gate log, its own time; start and end are file times, approximate |
| (parallel) CI at 691f916: success | 12-02 00:15 | 12-02 00:28 | 13.6 | forge |
| (not counted) wait for the owner's merge | 12-02 00:29 | 12-02 10:57 | 627.9 | forge |

### batch-33 CR-537, PR 519

Go 12-02 00:29 (STATUS: first dated step); ready 12-02 03:31 at a7c63f9; **182 min**; rounds 3; open to go 348 min; merge wait nan min.

| step | start | end | min | source |
| --- | --- | --- | ---: | --- |
| start, before round 1 | 12-02 00:29 | 12-02 00:29 | 0.0 | STATUS |
| coder and inspector (one record) | 12-02 00:29 | 12-02 01:21 | 52.7 | STATUS |
| pre-push just check | 12-02 01:21 | 12-02 01:53 | 32.1 | STATUS |
| pre-push eval-dry-run | 12-02 01:53 | 12-02 01:54 | 0.0 | STATUS |
| coder and inspector (one record) | 12-02 01:54 | 12-02 02:01 | 7.6 | STATUS |
| coder and inspector (one record) round 3, committed | 12-02 02:01 | 12-02 02:46 | 44.8 | STATUS |
| pre-push just check | 12-02 02:46 | 12-02 03:00 | 14.5 | STATUS |
| pre-push eval-dry-run | 12-02 03:00 | 12-02 03:01 | 0.1 | STATUS |
| push and PR open | 12-02 03:01 | 12-02 03:01 | 0.9 | STATUS |
| CI wait | 12-02 03:01 | 12-02 03:19 | 17.7 | STATUS |
| verification | 12-02 03:19 | 12-02 03:30 | 10.9 | STATUS |
| ship again | 12-02 03:30 | 12-02 03:31 | 0.7 | STATUS |
| hand-back | 12-02 03:31 | 12-02 03:31 | 0.3 | STATUS |
| (parallel) CI at a7c63f9: success | 12-02 03:01 | 12-02 03:19 | 17.6 | forge |

### batch-33 CR-538, PR 515

Go 12-02 00:30 (STATUS: first dated step); ready 12-02 01:50 at fd6529a; **80 min**; rounds 1; open to go 349 min; merge wait 547 min.

| step | start | end | min | source |
| --- | --- | --- | ---: | --- |
| start, before round 1 | 12-02 00:30 | 12-02 00:30 | 0.0 | STATUS |
| coder and inspector (one record) round 1 | 12-02 00:30 | 12-02 01:12 | 42.4 | STATUS |
| commit | 12-02 01:12 | 12-02 01:12 | 0.2 | STATUS |
| pre-push just check | 12-02 01:12 | 12-02 01:20 | 7.1 | STATUS |
| pre-push eval-dry-run | 12-02 01:20 | 12-02 01:27 | 7.0 | STATUS |
| push and PR open | 12-02 01:27 | 12-02 01:27 | 0.5 | STATUS |
| CI wait | 12-02 01:27 | 12-02 01:42 | 14.7 | STATUS |
| verification | 12-02 01:42 | 12-02 01:49 | 7.2 | STATUS |
| ship again | 12-02 01:49 | 12-02 01:50 | 0.6 | STATUS |
| hand-back | 12-02 01:50 | 12-02 01:50 | 0.4 | STATUS |
| (inside the rows above) local just check | 12-02 01:13 | 12-02 01:19 | 6.7 | gate log, its own time (pytest's); start and end are file times, approximate |
| (inside the rows above) local eval-dry-run | 12-02 01:20 | 12-02 01:26 | 6.6 | gate log, its own time; start and end are file times, approximate |
| (parallel) CI at fd6529a: success | 12-02 01:27 | 12-02 01:41 | 14.5 | forge |
| (not counted) wait for the owner's merge | 12-02 01:50 | 12-02 10:57 | 546.8 | forge |

### batch-33 CR-539, PR 518

Go 12-02 01:52 (STATUS: first dated step); ready 12-02 03:27 at efc9df7; **96 min**; rounds 1; open to go 431 min; merge wait 449 min.

| step | start | end | min | source |
| --- | --- | --- | ---: | --- |
| start, before round 1 | 12-02 01:52 | 12-02 01:52 | 0.0 | STATUS |
| coder and inspector (one record) round 1 | 12-02 01:52 | 12-02 02:40 | 48.4 | STATUS |
| commit | 12-02 02:40 | 12-02 02:41 | 0.4 | STATUS |
| pre-push just check | 12-02 02:41 | 12-02 02:58 | 17.0 | STATUS |
| pre-push eval-dry-run | 12-02 02:58 | 12-02 02:58 | 0.0 | STATUS |
| push and PR open | 12-02 02:58 | 12-02 02:58 | 0.5 | STATUS |
| CI wait | 12-02 02:58 | 12-02 03:12 | 14.0 | STATUS |
| verification: NOT VERIFIED | 12-02 03:12 | 12-02 03:22 | 10.3 | STATUS |
| verification | 12-02 03:22 | 12-02 03:26 | 3.8 | STATUS |
| ship again | 12-02 03:26 | 12-02 03:27 | 1.1 | STATUS |
| hand-back | 12-02 03:27 | 12-02 03:27 | 0.1 | STATUS |
| (inside the rows above) local just check | 12-02 02:41 | 12-02 02:46 | 5.6 | gate log, its own time (pytest's); start and end are file times, approximate |
| (inside the rows above) local eval-dry-run | 12-02 02:47 | 12-02 02:57 | 10.7 | gate log, its own time; start and end are file times, approximate |
| (parallel) CI at efc9df7: success | 12-02 02:58 | 12-02 03:12 | 14.0 | forge |
| (not counted) wait for the owner's merge | 12-02 03:27 | 12-02 10:57 | 449.4 | forge |

### batch-33 CR-540, PR 516

Go 12-02 01:59 (STATUS: first dated step); ready 12-02 02:47 at 55f9b45; **48 min**; rounds 1; open to go 438 min; merge wait 490 min.

| step | start | end | min | source |
| --- | --- | --- | ---: | --- |
| start, before round 1 | 12-02 01:59 | 12-02 01:59 | 0.0 | STATUS |
| coder and inspector (one record) round 1 | 12-02 01:59 | 12-02 02:27 | 28.1 | STATUS |
| commit | 12-02 02:27 | 12-02 02:27 | 0.3 | STATUS |
| pre-push just check | 12-02 02:27 | 12-02 02:32 | 5.1 | STATUS |
| push and PR open | 12-02 02:32 | 12-02 02:33 | 0.4 | STATUS |
| CI wait | 12-02 02:33 | 12-02 02:42 | 9.7 | STATUS |
| verification | 12-02 02:42 | 12-02 02:46 | 3.6 | STATUS |
| hand-back | 12-02 02:46 | 12-02 02:47 | 0.6 | STATUS |
| (inside the rows above) local just check | 12-02 02:27 | 12-02 02:32 | 4.7 | gate log, its own time (pytest's); start and end are file times, approximate |
| (parallel) CI at 55f9b45: success | 12-02 02:33 | 12-02 02:42 | 9.6 | forge |
| (not counted) wait for the owner's merge | 12-02 02:47 | 12-02 10:57 | 490.1 | forge |

### batch-33 CR-541, PR 526

Go 12-02 05:51 (STATUS: first dated step); ready 12-02 06:43 at c04d068; **52 min**; rounds 3; open to go 670 min; merge wait 253 min.

| step | start | end | min | source |
| --- | --- | --- | ---: | --- |
| start, before round 1 | 12-02 05:51 | 12-02 05:51 | 0.0 | STATUS |
| coder round 1 | 12-02 05:51 | 12-02 06:08 | 17.0 | STATUS |
| between rounds | 12-02 06:08 | 12-02 06:08 | 0.1 | STATUS |
| coder and inspector (one record) round 2: fix required | 12-02 06:08 | 12-02 06:19 | 11.1 | STATUS |
| between rounds | 12-02 06:19 | 12-02 06:19 | 0.0 | STATUS |
| coder and inspector (one record) round 3 | 12-02 06:19 | 12-02 06:24 | 4.3 | STATUS |
| commit | 12-02 06:24 | 12-02 06:24 | 0.1 | STATUS |
| pre-push just check | 12-02 06:24 | 12-02 06:29 | 4.8 | STATUS |
| push and PR open | 12-02 06:29 | 12-02 06:29 | 0.6 | STATUS |
| verification | 12-02 06:29 | 12-02 06:34 | 4.7 | STATUS |
| CI wait | 12-02 06:34 | 12-02 06:43 | 9.0 | STATUS |
| ship again | 12-02 06:43 | 12-02 06:43 | 0.2 | STATUS |
| hand-back | 12-02 06:43 | 12-02 06:43 | 0.2 | STATUS |
| (parallel) CI at c04d068: success | 12-02 06:29 | 12-02 06:43 | 13.7 | forge |
| (not counted) wait for the owner's merge | 12-02 06:43 | 12-02 10:57 | 253.4 | forge |

### batch-33 CR-542, PR 520

Go 12-02 02:48 (STATUS: first dated step); ready 12-02 03:52 at 95d4d2b; **64 min**; rounds 1; open to go 487 min; merge wait 424 min.

| step | start | end | min | source |
| --- | --- | --- | ---: | --- |
| start, before round 1 | 12-02 02:48 | 12-02 02:48 | 0.0 | STATUS |
| coder round 1 | 12-02 02:48 | 12-02 03:04 | 15.4 | STATUS |
| inspector round 1 | 12-02 03:04 | 12-02 03:19 | 15.3 | STATUS |
| commit | 12-02 03:19 | 12-02 03:19 | 0.1 | STATUS |
| pre-push just check | 12-02 03:19 | 12-02 03:23 | 4.2 | STATUS |
| pre-push eval-dry-run | 12-02 03:23 | 12-02 03:33 | 9.4 | STATUS |
| pre-push just mod | 12-02 03:33 | 12-02 03:33 | 0.4 | STATUS |
| push and PR open | 12-02 03:33 | 12-02 03:34 | 0.8 | STATUS |
| CI wait | 12-02 03:34 | 12-02 03:46 | 11.7 | STATUS |
| verification | 12-02 03:46 | 12-02 03:49 | 3.3 | STATUS |
| description writing | 12-02 03:49 | 12-02 03:49 | 0.5 | STATUS |
| hand-back | 12-02 03:49 | 12-02 03:52 | 3.0 | STATUS |
| (inside the rows above) local just check | 12-02 03:19 | 12-02 03:23 | 3.9 | gate log, its own time (pytest's); start and end are file times, approximate |
| (inside the rows above) local eval-dry-run | 12-02 03:23 | 12-02 03:33 | 9.2 | gate log, its own time; start and end are file times, approximate |
| (parallel) CI at 95d4d2b: success | 12-02 03:33 | 12-02 03:45 | 11.9 | forge |
| (not counted) wait for the owner's merge | 12-02 03:52 | 12-02 10:57 | 424.5 | forge |

### batch-33 CR-543, PR 521

Go 12-02 03:15 (STATUS: first dated step); ready 12-02 03:53 at 1c5ec2a; **39 min**; rounds 2; open to go 514 min; merge wait 423 min.

| step | start | end | min | source |
| --- | --- | --- | ---: | --- |
| start, before round 1 | 12-02 03:15 | 12-02 03:15 | 0.0 | STATUS |
| coder round 1 | 12-02 03:15 | 12-02 03:22 | 7.3 | STATUS |
| between rounds | 12-02 03:22 | 12-02 03:24 | 1.7 | STATUS |
| coder round 2 | 12-02 03:24 | 12-02 03:29 | 5.0 | STATUS |
| inspector round 2 | 12-02 03:29 | 12-02 03:29 | 0.8 | STATUS |
| commit | 12-02 03:29 | 12-02 03:29 | 0.1 | STATUS |
| pre-push just check | 12-02 03:29 | 12-02 03:35 | 5.1 | STATUS |
| pre-push just mod | 12-02 03:35 | 12-02 03:35 | 0.1 | STATUS |
| push and PR open | 12-02 03:35 | 12-02 03:35 | 0.7 | STATUS |
| CI wait | 12-02 03:35 | 12-02 03:49 | 13.6 | STATUS |
| verification | 12-02 03:49 | 12-02 03:52 | 3.2 | STATUS |
| ship again | 12-02 03:52 | 12-02 03:53 | 1.3 | STATUS |
| hand-back | 12-02 03:53 | 12-02 03:53 | 0.1 | STATUS |
| (inside the rows above) local just check | 12-02 03:30 | 12-02 03:33 | 3.6 | gate log, its own time (pytest's); start and end are file times, approximate |
| (parallel) CI at 1c5ec2a: success | 12-02 03:35 | 12-02 03:49 | 13.6 | forge |
| (not counted) wait for the owner's merge | 12-02 03:53 | 12-02 10:57 | 423.3 | forge |

### batch-33 CR-544, PR 522

Go 12-02 03:28 (STATUS: first dated step); ready 12-02 05:11 at 873da35; **103 min**; rounds 3; open to go 527 min; merge wait 346 min.

| step | start | end | min | source |
| --- | --- | --- | ---: | --- |
| start, before round 1 | 12-02 03:28 | 12-02 03:28 | 0.0 | STATUS |
| coder and inspector (one record) round 1 | 12-02 03:28 | 12-02 03:43 | 14.8 | STATUS |
| commit | 12-02 03:43 | 12-02 03:43 | 0.2 | STATUS |
| pre-push just check | 12-02 03:43 | 12-02 03:48 | 4.4 | STATUS |
| pre-push eval-dry-run | 12-02 03:48 | 12-02 03:53 | 5.5 | STATUS |
| push and PR open | 12-02 03:53 | 12-02 03:54 | 1.1 | STATUS |
| CI wait | 12-02 03:54 | 12-02 04:08 | 13.3 | STATUS |
| between rounds | 12-02 04:08 | 12-02 04:08 | 0.0 | STATUS |
| coder and inspector (one record) round 2 | 12-02 04:08 | 12-02 04:25 | 16.9 | STATUS |
| commit | 12-02 04:25 | 12-02 04:25 | 0.1 | STATUS |
| ship again | 12-02 04:25 | 12-02 04:25 | 0.4 | STATUS |
| CI wait | 12-02 04:25 | 12-02 04:38 | 12.5 | STATUS |
| between rounds | 12-02 04:38 | 12-02 04:43 | 4.8 | STATUS |
| coder and inspector (one record) round 3 | 12-02 04:43 | 12-02 04:53 | 10.7 | STATUS |
| commit | 12-02 04:53 | 12-02 04:53 | 0.0 | STATUS |
| ship again | 12-02 04:53 | 12-02 04:54 | 0.3 | STATUS |
| CI wait | 12-02 04:54 | 12-02 05:05 | 11.4 | STATUS |
| verification | 12-02 05:05 | 12-02 05:11 | 5.5 | STATUS |
| verification | 12-02 05:11 | 12-02 05:11 | 0.2 | STATUS |
| ship again | 12-02 05:11 | 12-02 05:11 | 0.3 | STATUS |
| hand-back | 12-02 05:11 | 12-02 05:11 | 0.1 | STATUS |
| (inside the rows above) local just check | 12-02 03:43 | 12-02 03:48 | 4.2 | gate log, its own time (pytest's); start and end are file times, approximate |
| (inside the rows above) local eval-dry-run | 12-02 03:48 | 12-02 03:53 | 5.2 | gate log, its own time; start and end are file times, approximate |
| (inside the rows above) local just check | 12-02 04:09 | 12-02 04:13 | 3.8 | gate log, its own time (pytest's); start and end are file times, approximate |
| (inside the rows above) local just check | 12-02 04:43 | 12-02 04:49 | 5.3 | gate log, its own time (pytest's); start and end are file times, approximate |
| (parallel) CI at 9e3e5d3: failure | 12-02 03:54 | 12-02 04:07 | 13.1 | forge |
| (parallel) CI at 29a5794: failure | 12-02 04:25 | 12-02 04:37 | 12.1 | forge |
| (parallel) CI at 873da35: success | 12-02 04:53 | 12-02 05:05 | 11.3 | forge |
| (not counted) wait for the owner's merge | 12-02 05:11 | 12-02 10:57 | 345.7 | forge |

### batch-33 CR-545, PR 524

Go 12-02 03:39 (STATUS: first dated step); ready 12-02 05:38 at 314ae01; **118 min**; rounds 2; open to go 538 min; merge wait 319 min.

| step | start | end | min | source |
| --- | --- | --- | ---: | --- |
| start, before round 1 | 12-02 03:39 | 12-02 03:39 | 0.0 | STATUS |
| coder and inspector (one record) round 1 | 12-02 03:39 | 12-02 04:19 | 39.4 | STATUS |
| between rounds | 12-02 04:19 | 12-02 04:19 | 0.0 | STATUS |
| coder and inspector (one record) round 2 | 12-02 04:19 | 12-02 04:43 | 24.2 | STATUS |
| commit | 12-02 04:43 | 12-02 04:43 | 0.4 | STATUS |
| pre-push just check | 12-02 04:43 | 12-02 04:50 | 6.7 | STATUS |
| pre-push eval-dry-run | 12-02 04:50 | 12-02 04:57 | 7.0 | STATUS |
| push and PR open | 12-02 04:57 | 12-02 04:58 | 0.6 | STATUS |
| CI wait | 12-02 04:58 | 12-02 05:08 | 10.9 | STATUS |
| verification | 12-02 05:08 | 12-02 05:36 | 27.8 | STATUS |
| hand-back | 12-02 05:36 | 12-02 05:38 | 1.4 | STATUS |
| (inside the rows above) local just check | 12-02 04:44 | 12-02 04:50 | 5.9 | gate log, its own time (pytest's); start and end are file times, approximate |
| (inside the rows above) local just check | 12-02 04:22 | 12-02 04:34 | 5.6 | gate log, its own time (pytest's); start and end are file times, approximate |
| (inside the rows above) local just check | 12-02 03:50 | 12-02 03:59 | 2.4 | gate log, its own time (pytest's); start and end are file times, approximate |
| (inside the rows above) local eval-dry-run | 12-02 04:50 | 12-02 04:57 | 6.7 | gate log, its own time; start and end are file times, approximate |
| (inside the rows above) local eval-dry-run | 12-02 04:23 | 12-02 04:28 | 5.7 | gate log, its own time; start and end are file times, approximate |
| (inside the rows above) local eval-dry-run | 12-02 03:59 | 12-02 04:09 | 9.4 | gate log, its own time; start and end are file times, approximate |
| (parallel) CI at 314ae01: success | 12-02 04:57 | 12-02 05:08 | 10.9 | forge |
| (not counted) wait for the owner's merge | 12-02 05:38 | 12-02 10:57 | 319.2 | forge |

### batch-33 CR-546, PR 525

Go 12-02 03:59 (STATUS: first dated step); ready 12-02 05:50 at 0c1d4ee; **112 min**; rounds 2; open to go 558 min; merge wait 48 min.

| step | start | end | min | source |
| --- | --- | --- | ---: | --- |
| investigation | 12-02 03:59 | 12-02 03:59 | 0.0 | STATUS |
| start, before round 1 | 12-02 03:59 | 12-02 03:59 | 0.1 | STATUS |
| coder and inspector (one record) | 12-02 03:59 | 12-02 04:27 | 27.9 | STATUS |
| coder and inspector (one record) round 2 | 12-02 04:27 | 12-02 05:00 | 33.7 | STATUS |
| commit | 12-02 05:00 | 12-02 05:00 | 0.2 | STATUS |
| pre-push just check | 12-02 05:00 | 12-02 05:10 | 9.5 | STATUS |
| pre-push eval-dry-run | 12-02 05:10 | 12-02 05:10 | 0.0 | STATUS |
| push and PR open | 12-02 05:10 | 12-02 05:11 | 0.6 | STATUS |
| CI wait | 12-02 05:11 | 12-02 05:24 | 13.1 | STATUS |
| CI wait | 12-02 05:24 | 12-02 05:35 | 11.1 | STATUS |
| verification | 12-02 05:35 | 12-02 05:49 | 14.4 | STATUS |
| ship again | 12-02 05:49 | 12-02 05:50 | 1.1 | STATUS |
| hand-back | 12-02 05:50 | 12-02 05:50 | 0.2 | STATUS |
| (inside the rows above) local just check | 12-02 05:01 | 12-02 05:04 | 3.1 | gate log, its own time (pytest's); start and end are file times, approximate |
| (inside the rows above) local eval-dry-run | 12-02 05:04 | 12-02 05:10 | 6.0 | gate log, its own time; start and end are file times, approximate |
| (inside the rows above) local just check | 12-02 04:37 | 12-02 04:45 | 8.1 | gate log, its own time (pytest's); start and end are file times, approximate |
| (inside the rows above) local eval-dry-run | 12-02 04:45 | 12-02 04:55 | 9.7 | gate log, its own time; start and end are file times, approximate |
| (parallel) CI at 0c1d4ee: success, attempt 2 | 12-02 05:24 | 12-02 05:35 | 10.9 | forge |
| (not counted) wait for the owner's merge | 12-02 05:50 | 12-02 06:39 | 48.3 | forge |

### batch-33 CR-547, PR 523

Go 12-02 03:55 (STATUS: first dated step); ready 12-02 05:06 at d67855b; **70 min**; rounds 1; open to go 554 min; merge wait 351 min.

| step | start | end | min | source |
| --- | --- | --- | ---: | --- |
| start, before round 1 | 12-02 03:55 | 12-02 03:55 | 0.0 | STATUS |
| coder and inspector (one record) round 1 | 12-02 03:55 | 12-02 04:29 | 33.4 | STATUS |
| commit | 12-02 04:29 | 12-02 04:29 | 0.1 | STATUS |
| pre-push just check | 12-02 04:29 | 12-02 04:48 | 19.1 | STATUS |
| pre-push eval-dry-run | 12-02 04:48 | 12-02 04:48 | 0.1 | STATUS |
| push and PR open | 12-02 04:48 | 12-02 04:49 | 0.8 | STATUS |
| verification | 12-02 04:49 | 12-02 05:05 | 16.4 | STATUS |
| ship again | 12-02 05:05 | 12-02 05:05 | 0.5 | STATUS |
| hand-back | 12-02 05:05 | 12-02 05:06 | 0.1 | STATUS |
| (parallel) CI at d67855b: success | 12-02 04:48 | 12-02 05:02 | 13.6 | forge |
| (not counted) wait for the owner's merge | 12-02 05:06 | 12-02 10:57 | 351.4 | forge |

### batch-33 CR-548, PR 527

Go 12-02 05:06 (STATUS: first dated step); ready 12-02 08:33 at cab4527; **207 min**; rounds 2; open to go 625 min; merge wait 144 min.

| step | start | end | min | source |
| --- | --- | --- | ---: | --- |
| start, before round 1 | 12-02 05:06 | 12-02 05:06 | 0.0 | STATUS |
| coder and inspector (one record) round 1 | 12-02 05:06 | 12-02 06:05 | 58.2 | STATUS |
| commit | 12-02 06:05 | 12-02 06:05 | 0.4 | STATUS |
| pre-push just check | 12-02 06:05 | 12-02 06:20 | 15.4 | STATUS |
| pre-push eval-dry-run | 12-02 06:20 | 12-02 06:20 | 0.0 | STATUS |
| local long gate | 12-02 06:20 | 12-02 06:37 | 16.4 | STATUS |
| inspector round 1 | 12-02 06:37 | 12-02 06:46 | 9.2 | STATUS |
| pre-push just check | 12-02 06:46 | 12-02 06:46 | 0.0 | STATUS |
| push and PR open | 12-02 06:46 | 12-02 06:46 | 0.3 | STATUS |
| ship again | 12-02 06:46 | 12-02 06:47 | 0.3 | STATUS |
| local long gate | 12-02 06:47 | 12-02 07:05 | 18.3 | STATUS |
| rebase or restack | 12-02 07:05 | 12-02 07:51 | 45.6 | STATUS |
| between rounds | 12-02 07:51 | 12-02 07:51 | 0.1 | STATUS |
| coder and inspector (one record) round 2, committed | 12-02 07:51 | 12-02 07:57 | 6.2 | STATUS |
| just check after the first ship | 12-02 07:57 | 12-02 08:00 | 3.1 | STATUS |
| coder and inspector (one record) round 2 | 12-02 08:00 | 12-02 08:03 | 2.7 | STATUS |
| commit | 12-02 08:03 | 12-02 08:03 | 0.0 | STATUS |
| ship again | 12-02 08:03 | 12-02 08:03 | 0.2 | STATUS |
| local long gate | 12-02 08:03 | 12-02 08:16 | 12.8 | STATUS |
| verification: NOT VERIFIED | 12-02 08:16 | 12-02 08:28 | 12.0 | STATUS |
| verification | 12-02 08:28 | 12-02 08:31 | 3.6 | STATUS |
| CI wait | 12-02 08:31 | 12-02 08:32 | 0.3 | STATUS |
| description writing | 12-02 08:32 | 12-02 08:32 | 0.1 | STATUS |
| description pass | 12-02 08:32 | 12-02 08:33 | 1.1 | STATUS |
| ship again | 12-02 08:33 | 12-02 08:33 | 0.3 | STATUS |
| hand-back | 12-02 08:33 | 12-02 08:33 | 0.1 | STATUS |
| (inside the rows above) local long gate | 12-02 06:21 | 12-02 06:37 | 16.2 | gate log, its own time; start and end are file times, approximate |
| (inside the rows above) local long gate | 12-02 06:47 | 12-02 07:05 | 18.1 | gate log, its own time; start and end are file times, approximate |
| (inside the rows above) local long gate | 12-02 08:03 | 12-02 08:16 | 12.6 | gate log, its own time; start and end are file times, approximate |
| (inside the rows above) local just check: red | 12-02 07:45 | 12-02 07:50 | 4.2 | gate log, its own time (pytest's); start and end are file times, approximate |
| (inside the rows above) local just check | 12-02 06:38 | 12-02 06:44 | 5.0 | gate log, its own time (pytest's); start and end are file times, approximate |
| (inside the rows above) local just check | 12-02 07:52 | 12-02 07:56 | 3.8 | gate log, its own time (pytest's); start and end are file times, approximate |
| (parallel) CI at 0cfc396: success | 12-02 06:37 | 12-02 06:49 | 11.3 | forge |
| (parallel) CI at cf72b79: success | 12-02 06:46 | 12-02 07:40 | 53.5 | forge |
| (parallel) CI at cab4527: success | 12-02 08:03 | 12-02 08:19 | 15.6 | forge |
| (not counted) wait for the owner's merge | 12-02 08:33 | 12-02 10:57 | 143.6 | forge |

### batch-33 CR-549, PR 530

Go 12-02 11:59 (STATUS: first dated step); ready 12-02 13:52 at 5207dfd; **114 min**; rounds 2; open to go 1037 min; merge wait 6 min.

| step | start | end | min | source |
| --- | --- | --- | ---: | --- |
| investigation | 12-02 11:59 | 12-02 11:59 | 0.0 | STATUS |
| start, before round 1 | 12-02 11:59 | 12-02 11:59 | 0.0 | STATUS |
| coder and inspector (one record) round 1: fix required | 12-02 11:59 | 12-02 12:54 | 55.5 | STATUS |
| between rounds | 12-02 12:54 | 12-02 12:54 | 0.0 | STATUS |
| coder and inspector (one record) round 2 | 12-02 12:54 | 12-02 13:15 | 21.4 | STATUS |
| pre-push just check | 12-02 13:15 | 12-02 13:18 | 2.8 | STATUS |
| pre-push eval-dry-run | 12-02 13:18 | 12-02 13:24 | 6.1 | STATUS |
| commit | 12-02 13:24 | 12-02 13:24 | 0.2 | STATUS |
| push and PR open | 12-02 13:24 | 12-02 13:25 | 0.3 | STATUS |
| verification | 12-02 13:25 | 12-02 13:31 | 6.6 | STATUS |
| local long gate | 12-02 13:31 | 12-02 13:52 | 20.4 | STATUS |
| ship again | 12-02 13:52 | 12-02 13:52 | 0.4 | STATUS |
| hand-back | 12-02 13:52 | 12-02 13:52 | 0.1 | STATUS |
| (inside the rows above) local long gate | 12-02 13:41 | 12-02 13:52 | 10.6 | gate log, its own time; start and end are file times, approximate |
| (inside the rows above) local just check | 12-02 12:18 | 12-02 12:21 | 2.6 | gate log, its own time (pytest's); start and end are file times, approximate |
| (inside the rows above) local eval-dry-run | 12-02 12:03 | 12-02 12:18 | 5.8 | gate log, its own time; start and end are file times, approximate |
| (inside the rows above) local just check | 12-02 12:36 | 12-02 12:39 | 2.6 | gate log, its own time (pytest's); start and end are file times, approximate |
| (inside the rows above) local eval-dry-run | 12-02 12:30 | 12-02 12:36 | 5.8 | gate log, its own time; start and end are file times, approximate |
| (inside the rows above) local just check | 12-02 13:02 | 12-02 13:05 | 2.5 | gate log, its own time (pytest's); start and end are file times, approximate |
| (inside the rows above) local eval-dry-run | 12-02 12:55 | 12-02 13:02 | 6.9 | gate log, its own time; start and end are file times, approximate |
| (inside the rows above) local eval-dry-run | 12-02 13:25 | 12-02 13:30 | 4.8 | gate log, its own time; start and end are file times, approximate |
| (parallel) CI at 5207dfd: success | 12-02 13:25 | 12-02 13:41 | 16.0 | forge |
| (not counted) wait for the owner's merge | 12-02 13:52 | 12-02 13:58 | 5.7 | forge |

### batch-33 CR-550, PR 531

Go 12-02 14:24 (STATUS: first dated step); ready 12-02 15:14 at 6cf0030; **51 min**; rounds 1; open to go 1182 min; merge wait 146 min.

| step | start | end | min | source |
| --- | --- | --- | ---: | --- |
| start, before round 1 | 12-02 14:24 | 12-02 14:24 | 0.0 | STATUS |
| coder round 1 | 12-02 14:24 | 12-02 14:43 | 18.9 | STATUS |
| inspector round 1 | 12-02 14:43 | 12-02 14:44 | 1.3 | STATUS |
| commit | 12-02 14:44 | 12-02 14:44 | 0.3 | STATUS |
| pre-push just check | 12-02 14:44 | 12-02 14:47 | 3.1 | STATUS |
| pre-push eval-dry-run | 12-02 14:47 | 12-02 14:55 | 8.1 | STATUS |
| push and PR open | 12-02 14:55 | 12-02 14:56 | 0.9 | STATUS |
| verification | 12-02 14:56 | 12-02 15:00 | 3.4 | STATUS |
| local long gate | 12-02 15:00 | 12-02 15:07 | 7.6 | STATUS |
| CI wait | 12-02 15:07 | 12-02 15:12 | 4.7 | STATUS |
| description writing | 12-02 15:12 | 12-02 15:12 | 0.1 | STATUS |
| just check after the first ship | 12-02 15:12 | 12-02 15:13 | 0.9 | STATUS |
| hand-back | 12-02 15:13 | 12-02 15:14 | 0.8 | STATUS |
| ship again | 12-02 15:14 | 12-02 15:14 | 0.1 | STATUS |
| hand-back | 12-02 15:14 | 12-02 15:14 | 0.2 | STATUS |
| (inside the rows above) local long gate | 12-02 14:56 | 12-02 15:07 | 11.5 | gate log, its own time; start and end are file times, approximate |
| (inside the rows above) local just check | 12-02 14:29 | 12-02 14:35 | 2.6 | gate log, its own time (pytest's); start and end are file times, approximate |
| (inside the rows above) local just check | 12-02 14:44 | 12-02 14:47 | 2.8 | gate log, its own time (pytest's); start and end are file times, approximate |
| (inside the rows above) local eval-dry-run | 12-02 14:47 | 12-02 14:55 | 7.8 | gate log, its own time; start and end are file times, approximate |
| (inside the rows above) local eval-dry-run | 12-02 14:35 | 12-02 14:41 | 6.3 | gate log, its own time; start and end are file times, approximate |
| (parallel) CI at 6cf0030: success | 12-02 14:56 | 12-02 15:12 | 15.7 | forge |
| (not counted) wait for the owner's merge | 12-02 15:14 | 12-02 17:40 | 146.2 | forge |

### batch-33 CR-551, PR 532

Go 12-02 14:38 (STATUS: first dated step); ready 12-02 15:47 at 882959a; **68 min**; rounds 1; open to go 1197 min; merge wait 114 min.

| step | start | end | min | source |
| --- | --- | --- | ---: | --- |
| start, before round 1 | 12-02 14:38 | 12-02 14:38 | 0.0 | STATUS |
| coder and inspector (one record) round 1 | 12-02 14:38 | 12-02 15:03 | 24.4 | STATUS |
| commit | 12-02 15:03 | 12-02 15:03 | 0.3 | STATUS |
| pre-push just check | 12-02 15:03 | 12-02 15:11 | 8.6 | STATUS |
| pre-push eval-dry-run | 12-02 15:11 | 12-02 15:11 | 0.0 | STATUS |
| push and PR open | 12-02 15:11 | 12-02 15:12 | 0.4 | STATUS |
| rebase or restack | 12-02 15:12 | 12-02 15:25 | 12.7 | STATUS |
| ship again | 12-02 15:25 | 12-02 15:25 | 0.2 | STATUS |
| local long gate | 12-02 15:25 | 12-02 15:35 | 10.4 | STATUS |
| CI wait | 12-02 15:35 | 12-02 15:41 | 6.0 | STATUS |
| local long gate | 12-02 15:41 | 12-02 15:45 | 4.0 | STATUS |
| verification | 12-02 15:45 | 12-02 15:46 | 0.9 | STATUS |
| ship again | 12-02 15:46 | 12-02 15:47 | 0.6 | STATUS |
| hand-back | 12-02 15:47 | 12-02 15:47 | 0.1 | STATUS |
| (inside the rows above) local long gate | 12-02 15:12 | 12-02 15:22 | 9.7 | gate log, its own time; start and end are file times, approximate |
| (inside the rows above) local long gate | 12-02 15:25 | 12-02 15:35 | 9.8 | gate log, its own time; start and end are file times, approximate |
| (inside the rows above) local long gate | 12-02 15:25 | 12-02 15:45 | 10.0 | gate log, its own time; start and end are file times, approximate |
| (parallel) CI at 9eaf5d0: success | 12-02 15:12 | 12-02 15:25 | 13.4 | forge |
| (parallel) CI at 882959a: success | 12-02 15:25 | 12-02 15:41 | 16.2 | forge |
| (not counted) wait for the owner's merge | 12-02 15:47 | 12-02 17:40 | 113.7 | forge |

### batch-33 CR-552, PR 534

Go 12-02 15:48 (STATUS: first dated step); ready 12-02 17:24 at 022626f; **97 min**; rounds 2; open to go 1267 min; merge wait 782 min.

| step | start | end | min | source |
| --- | --- | --- | ---: | --- |
| start, before round 1 | 12-02 15:48 | 12-02 15:48 | 0.0 | STATUS |
| coder round 1 | 12-02 15:48 | 12-02 16:00 | 11.9 | STATUS |
| inspector round 1 | 12-02 16:00 | 12-02 16:04 | 4.2 | STATUS |
| commit | 12-02 16:04 | 12-02 16:04 | 0.2 | STATUS |
| pre-push just check | 12-02 16:04 | 12-02 16:07 | 3.0 | STATUS |
| pre-push eval-dry-run | 12-02 16:07 | 12-02 16:12 | 4.8 | STATUS |
| local long gate | 12-02 16:12 | 12-02 16:25 | 13.1 | STATUS |
| push and PR open | 12-02 16:25 | 12-02 16:25 | 0.6 | STATUS |
| CI wait | 12-02 16:25 | 12-02 16:35 | 9.5 | STATUS |
| verification: NOT VERIFIED | 12-02 16:35 | 12-02 16:41 | 6.3 | STATUS |
| between rounds | 12-02 16:41 | 12-02 16:42 | 0.5 | STATUS |
| coder and inspector (one record) round 2 | 12-02 16:42 | 12-02 16:50 | 7.7 | STATUS |
| commit | 12-02 16:50 | 12-02 16:50 | 0.0 | STATUS |
| local long gate | 12-02 16:50 | 12-02 17:01 | 11.4 | STATUS |
| ship again | 12-02 17:01 | 12-02 17:02 | 0.6 | STATUS |
| verification | 12-02 17:02 | 12-02 17:08 | 5.9 | STATUS |
| CI wait | 12-02 17:08 | 12-02 17:24 | 16.5 | STATUS |
| ship again | 12-02 17:24 | 12-02 17:24 | 0.1 | STATUS |
| hand-back | 12-02 17:24 | 12-02 17:24 | 0.1 | STATUS |
| (inside the rows above) local long gate | 12-02 16:12 | 12-02 16:25 | 12.9 | gate log, its own time; start and end are file times, approximate |
| (inside the rows above) local long gate | 12-02 16:50 | 12-02 17:01 | 10.8 | gate log, its own time; start and end are file times, approximate |
| (parallel) CI at ae3f8e3: success | 12-02 16:33 | 12-02 16:47 | 14.2 | forge |
| (parallel) CI at 022626f: success | 12-02 17:10 | 12-02 17:23 | 13.2 | forge |
| (not counted) wait for the owner's merge | 12-02 17:24 | 12-03 06:27 | 782.5 | forge |

### batch-33 CR-553, PR 535

Go 12-02 17:30 (STATUS: first dated step); ready 12-02 18:40 at 8a74b97; **70 min**; rounds 2; open to go 1369 min; merge wait 707 min.

| step | start | end | min | source |
| --- | --- | --- | ---: | --- |
| start, before round 1 | 12-02 17:30 | 12-02 17:30 | 0.0 | STATUS |
| coder and inspector (one record) round 1: fix required | 12-02 17:30 | 12-02 17:58 | 27.2 | STATUS |
| between rounds | 12-02 17:58 | 12-02 17:58 | 0.0 | STATUS |
| coder and inspector (one record) round 2 | 12-02 17:58 | 12-02 18:05 | 7.5 | STATUS |
| commit | 12-02 18:05 | 12-02 18:05 | 0.1 | STATUS |
| pre-push just check | 12-02 18:05 | 12-02 18:16 | 11.2 | STATUS |
| pre-push eval-dry-run | 12-02 18:16 | 12-02 18:16 | 0.0 | STATUS |
| push and PR open | 12-02 18:16 | 12-02 18:17 | 0.6 | STATUS |
| local long gate | 12-02 18:17 | 12-02 18:27 | 10.3 | STATUS |
| verification | 12-02 18:27 | 12-02 18:32 | 4.8 | STATUS |
| verification | 12-02 18:32 | 12-02 18:32 | 0.3 | STATUS |
| CI wait | 12-02 18:32 | 12-02 18:37 | 5.1 | STATUS |
| description writing | 12-02 18:37 | 12-02 18:37 | 0.1 | STATUS |
| ship again | 12-02 18:37 | 12-02 18:40 | 2.8 | STATUS |
| hand-back | 12-02 18:40 | 12-02 18:40 | 0.1 | STATUS |
| (inside the rows above) local just check | 12-02 18:05 | 12-02 18:09 | 3.5 | gate log, its own time (pytest's); start and end are file times, approximate |
| (inside the rows above) local eval-dry-run | 12-02 18:09 | 12-02 18:16 | 7.3 | gate log, its own time; start and end are file times, approximate |
| (inside the rows above) local long gate | 12-02 18:17 | 12-02 18:27 | 10.0 | gate log, its own time; start and end are file times, approximate |
| (parallel) CI at 8a74b97: success | 12-02 18:19 | 12-02 18:37 | 17.8 | forge |
| (not counted) wait for the owner's merge | 12-02 18:40 | 12-03 06:27 | 706.5 | forge |

### batch-33 CR-554, PR 538

Go 12-02 18:41 (STATUS: first dated step); ready 12-02 20:16 at 8f063e4; **95 min**; rounds 1; open to go 1440 min; merge wait 611 min.

| step | start | end | min | source |
| --- | --- | --- | ---: | --- |
| start, before round 1 | 12-02 18:41 | 12-02 18:41 | 0.0 | STATUS |
| coder round 1 | 12-02 18:41 | 12-02 19:02 | 20.3 | STATUS |
| inspector round 1 | 12-02 19:02 | 12-02 19:10 | 8.7 | STATUS |
| commit | 12-02 19:10 | 12-02 19:10 | 0.2 | STATUS |
| pre-push just check | 12-02 19:10 | 12-02 19:20 | 9.3 | STATUS |
| pre-push eval-dry-run | 12-02 19:20 | 12-02 19:20 | 0.0 | STATUS |
| push and PR open | 12-02 19:20 | 12-02 19:20 | 0.5 | STATUS |
| CI wait | 12-02 19:20 | 12-02 19:39 | 18.3 | STATUS |
| local long gate: red | 12-02 19:39 | 12-02 19:42 | 3.0 | STATUS |
| local long gate | 12-02 19:42 | 12-02 20:01 | 19.9 | STATUS |
| verification | 12-02 20:01 | 12-02 20:11 | 9.2 | STATUS |
| verification | 12-02 20:11 | 12-02 20:12 | 1.2 | STATUS |
| description writing | 12-02 20:12 | 12-02 20:12 | 0.3 | STATUS |
| description pass: NOT VERIFIED | 12-02 20:12 | 12-02 20:13 | 1.1 | STATUS |
| description pass: NOT VERIFIED | 12-02 20:13 | 12-02 20:14 | 1.2 | STATUS |
| description pass | 12-02 20:14 | 12-02 20:16 | 1.1 | STATUS |
| ship again | 12-02 20:16 | 12-02 20:16 | 0.3 | STATUS |
| hand-back | 12-02 20:16 | 12-02 20:16 | 0.2 | STATUS |
| (inside the rows above) local long gate: red | 12-02 19:20 | 12-02 19:42 | 21.1 | gate log, its own time; start and end are file times, approximate |
| (inside the rows above) local long gate | 12-02 19:42 | 12-02 20:01 | 19.1 | gate log, its own time; start and end are file times, approximate |
| (inside the rows above) local just check | 12-02 19:11 | 12-02 19:14 | 2.9 | gate log, its own time (pytest's); start and end are file times, approximate |
| (inside the rows above) local eval-dry-run | 12-02 19:14 | 12-02 19:20 | 5.8 | gate log, its own time; start and end are file times, approximate |
| (parallel) CI at 8f063e4: success | 12-02 19:22 | 12-02 19:38 | 16.1 | forge |
| (not counted) wait for the owner's merge | 12-02 20:16 | 12-03 06:27 | 610.9 | forge |

### batch-33 CR-555, PR 539

Go 12-02 19:20 (STATUS: first dated step); ready 12-02 20:38 at 7753422; **78 min**; rounds 2; open to go 1479 min; merge wait 589 min.

| step | start | end | min | source |
| --- | --- | --- | ---: | --- |
| start, before round 1 | 12-02 19:20 | 12-02 19:20 | 0.0 | STATUS |
| coder and inspector (one record) round 1 | 12-02 19:20 | 12-02 19:45 | 24.4 | STATUS |
| commit | 12-02 19:45 | 12-02 19:45 | 0.2 | STATUS |
| pre-push just check | 12-02 19:45 | 12-02 19:51 | 6.1 | STATUS |
| pre-push eval-dry-run | 12-02 19:51 | 12-02 20:02 | 11.5 | STATUS |
| between rounds | 12-02 20:02 | 12-02 20:08 | 5.8 | STATUS |
| coder and inspector (one record) round 2 | 12-02 20:08 | 12-02 20:09 | 1.2 | STATUS |
| commit | 12-02 20:09 | 12-02 20:09 | 0.0 | STATUS |
| push and PR open | 12-02 20:09 | 12-02 20:10 | 0.6 | STATUS |
| CI wait | 12-02 20:10 | 12-02 20:23 | 12.9 | STATUS |
| verification | 12-02 20:23 | 12-02 20:27 | 3.8 | STATUS |
| local long gate | 12-02 20:27 | 12-02 20:35 | 8.7 | STATUS |
| description writing | 12-02 20:35 | 12-02 20:36 | 0.2 | STATUS |
| description pass: NOT VERIFIED | 12-02 20:36 | 12-02 20:36 | 0.9 | STATUS |
| description writing | 12-02 20:36 | 12-02 20:37 | 0.3 | STATUS |
| description pass | 12-02 20:37 | 12-02 20:37 | 0.7 | STATUS |
| ship again | 12-02 20:37 | 12-02 20:38 | 0.3 | STATUS |
| hand-back | 12-02 20:38 | 12-02 20:38 | 0.3 | STATUS |
| (inside the rows above) local long gate | 12-02 20:10 | 12-02 20:35 | 11.6 | gate log, its own time; start and end are file times, approximate |
| (inside the rows above) local just check | 12-02 19:45 | 12-02 19:51 | 5.5 | gate log, its own time (pytest's); start and end are file times, approximate |
| (inside the rows above) local eval-dry-run | 12-02 19:51 | 12-02 20:02 | 11.2 | gate log, its own time; start and end are file times, approximate |
| (inside the rows above) local just check | 12-02 19:26 | 12-02 19:34 | 6.2 | gate log, its own time (pytest's); start and end are file times, approximate |
| (parallel) CI at 7753422: success | 12-02 20:10 | 12-02 20:23 | 12.8 | forge |
| (not counted) wait for the owner's merge | 12-02 20:38 | 12-03 06:27 | 588.8 | forge |

### batch-33 CR-556, PR 540

Go 12-02 19:20 (STATUS: first dated step); ready 12-02 20:42 at 1fbcdeb; **82 min**; rounds 1; open to go 1479 min; merge wait 585 min.

| step | start | end | min | source |
| --- | --- | --- | ---: | --- |
| start, before round 1 | 12-02 19:20 | 12-02 19:20 | 0.0 | STATUS |
| coder and inspector (one record) round 1 | 12-02 19:20 | 12-02 19:48 | 28.1 | STATUS |
| commit | 12-02 19:48 | 12-02 19:49 | 0.3 | STATUS |
| pre-push just check | 12-02 19:49 | 12-02 19:54 | 5.0 | STATUS |
| pre-push eval-dry-run | 12-02 19:54 | 12-02 20:02 | 8.4 | STATUS |
| local long gate | 12-02 20:02 | 12-02 20:13 | 10.6 | STATUS |
| push and PR open | 12-02 20:13 | 12-02 20:13 | 0.6 | STATUS |
| CI wait | 12-02 20:13 | 12-02 20:30 | 17.1 | STATUS |
| verification | 12-02 20:30 | 12-02 20:34 | 4.0 | STATUS |
| description writing | 12-02 20:34 | 12-02 20:35 | 0.4 | STATUS |
| description pass: NOT VERIFIED | 12-02 20:35 | 12-02 20:36 | 1.6 | STATUS |
| description pass | 12-02 20:36 | 12-02 20:42 | 5.2 | STATUS |
| ship again | 12-02 20:42 | 12-02 20:42 | 0.3 | STATUS |
| hand-back | 12-02 20:42 | 12-02 20:42 | 0.1 | STATUS |
| (inside the rows above) local long gate | 12-02 20:02 | 12-02 20:13 | 10.4 | gate log, its own time; start and end are file times, approximate |
| (inside the rows above) local just check | 12-02 19:49 | 12-02 19:54 | 4.2 | gate log, its own time (pytest's); start and end are file times, approximate |
| (inside the rows above) local eval-dry-run | 12-02 19:54 | 12-02 20:02 | 8.2 | gate log, its own time; start and end are file times, approximate |
| (inside the rows above) local just check | 12-02 19:36 | 12-02 19:42 | 6.2 | gate log, its own time (pytest's); start and end are file times, approximate |
| (parallel) CI at 1fbcdeb: success | 12-02 20:13 | 12-02 20:30 | 16.9 | forge |
| (not counted) wait for the owner's merge | 12-02 20:42 | 12-03 06:27 | 584.9 | forge |

### batch-33 CR-557, PR 542

Go 12-02 19:24 (STATUS: first dated step); ready 12-02 21:19 at eaa0727; **114 min**; rounds 1; open to go 1483 min; merge wait 548 min.

| step | start | end | min | source |
| --- | --- | --- | ---: | --- |
| to a blocked hand-back | 12-02 19:24 | 12-02 19:24 | 0.1 | STATUS |
| wait (blocked) | 12-02 19:24 | 12-02 20:17 | 52.5 | STATUS |
| coder and inspector (one record) round 1 | 12-02 20:17 | 12-02 20:38 | 20.9 | STATUS |
| commit | 12-02 20:38 | 12-02 20:38 | 0.1 | STATUS |
| pre-push just check | 12-02 20:38 | 12-02 20:41 | 3.1 | STATUS |
| pre-push eval-dry-run | 12-02 20:41 | 12-02 20:50 | 9.1 | STATUS |
| push and PR open | 12-02 20:50 | 12-02 20:51 | 0.6 | STATUS |
| verification | 12-02 20:51 | 12-02 21:15 | 24.9 | STATUS |
| verification | 12-02 21:15 | 12-02 21:16 | 0.3 | STATUS |
| CI wait | 12-02 21:16 | 12-02 21:16 | 0.2 | STATUS |
| description writing | 12-02 21:16 | 12-02 21:16 | 0.1 | STATUS |
| description pass: NOT VERIFIED | 12-02 21:16 | 12-02 21:17 | 0.7 | STATUS |
| description pass | 12-02 21:17 | 12-02 21:18 | 1.1 | STATUS |
| hand-back | 12-02 21:18 | 12-02 21:18 | 0.2 | STATUS |
| ship again | 12-02 21:18 | 12-02 21:18 | 0.2 | STATUS |
| hand-back | 12-02 21:18 | 12-02 21:19 | 0.3 | STATUS |
| (inside the rows above) local just check | 12-02 20:38 | 12-02 20:41 | 2.9 | gate log, its own time (pytest's); start and end are file times, approximate |
| (inside the rows above) local eval-dry-run | 12-02 20:41 | 12-02 20:50 | 8.9 | gate log, its own time; start and end are file times, approximate |
| (inside the rows above) local eval-dry-run: red | 12-02 21:12 | 12-02 21:15 | 2.2 | gate log, its own time; start and end are file times, approximate |
| (inside the rows above) local eval-dry-run: red | 12-02 21:12 | 12-02 21:14 | 1.2 | gate log, its own time; start and end are file times, approximate |
| (inside the rows above) local eval-dry-run: red | 12-02 21:12 | 12-02 21:14 | 1.4 | gate log, its own time; start and end are file times, approximate |
| (parallel) CI at eaa0727: success | 12-02 20:50 | 12-02 21:06 | 15.9 | forge |
| (not counted) wait for the owner's merge | 12-02 21:19 | 12-03 06:27 | 548.4 | forge |

### batch-33 CR-558, PR 541

Go 12-02 19:25 (STATUS: first dated step); ready 12-02 20:47 at 2c4ce9c; **82 min**; rounds 1; open to go 1484 min; merge wait 580 min.

| step | start | end | min | source |
| --- | --- | --- | ---: | --- |
| start, before round 1 | 12-02 19:25 | 12-02 19:25 | 0.0 | STATUS |
| coder and inspector (one record) round 1 | 12-02 19:25 | 12-02 19:54 | 28.9 | STATUS |
| commit | 12-02 19:54 | 12-02 19:54 | 0.2 | STATUS |
| pre-push just check | 12-02 19:54 | 12-02 20:04 | 10.0 | STATUS |
| pre-push eval-dry-run | 12-02 20:04 | 12-02 20:04 | 0.0 | STATUS |
| local long gate | 12-02 20:04 | 12-02 20:24 | 19.4 | STATUS |
| push and PR open | 12-02 20:24 | 12-02 20:24 | 0.6 | STATUS |
| CI wait | 12-02 20:24 | 12-02 20:41 | 16.3 | STATUS |
| verification | 12-02 20:41 | 12-02 20:43 | 2.8 | STATUS |
| description writing | 12-02 20:43 | 12-02 20:44 | 0.4 | STATUS |
| hand-back | 12-02 20:44 | 12-02 20:46 | 2.7 | STATUS |
| ship again | 12-02 20:46 | 12-02 20:47 | 0.2 | STATUS |
| hand-back | 12-02 20:47 | 12-02 20:47 | 0.2 | STATUS |
| (inside the rows above) local just check | 12-02 19:36 | 12-02 19:50 | 5.4 | gate log, its own time (pytest's); start and end are file times, approximate |
| (inside the rows above) local long gate | 12-02 20:05 | 12-02 20:24 | 10.9 | gate log, its own time; start and end are file times, approximate |
| (inside the rows above) local just check | 12-02 19:54 | 12-02 19:58 | 3.7 | gate log, its own time (pytest's); start and end are file times, approximate |
| (inside the rows above) local eval-dry-run | 12-02 19:58 | 12-02 20:04 | 5.8 | gate log, its own time; start and end are file times, approximate |
| (parallel) CI at 2c4ce9c: success | 12-02 20:24 | 12-02 20:40 | 16.2 | forge |
| (not counted) wait for the owner's merge | 12-02 20:47 | 12-03 06:27 | 580.1 | forge |

### batch-33 CR-559, PR 544

Go 12-02 20:39 (STATUS: first dated step); ready 12-02 21:54 at 55215b4; **75 min**; rounds 3; open to go 1558 min; merge wait 513 min.

| step | start | end | min | source |
| --- | --- | --- | ---: | --- |
| start, before round 1 | 12-02 20:39 | 12-02 20:39 | 0.0 | STATUS |
| coder round 1 | 12-02 20:39 | 12-02 20:51 | 12.1 | STATUS |
| between rounds | 12-02 20:51 | 12-02 20:51 | 0.1 | STATUS |
| coder and inspector (one record) round 2 | 12-02 20:51 | 12-02 21:00 | 9.3 | STATUS |
| commit | 12-02 21:00 | 12-02 21:01 | 0.2 | STATUS |
| pre-push just check | 12-02 21:01 | 12-02 21:05 | 4.4 | STATUS |
| push and PR open | 12-02 21:05 | 12-02 21:06 | 0.7 | STATUS |
| CI wait | 12-02 21:06 | 12-02 21:22 | 16.0 | STATUS |
| verification | 12-02 21:22 | 12-02 21:25 | 3.2 | STATUS |
| between rounds | 12-02 21:25 | 12-02 21:25 | 0.3 | STATUS |
| coder and inspector (one record) round 3 | 12-02 21:25 | 12-02 21:31 | 6.0 | STATUS |
| commit | 12-02 21:31 | 12-02 21:31 | 0.1 | STATUS |
| ship again | 12-02 21:31 | 12-02 21:32 | 0.2 | STATUS |
| local long gate | 12-02 21:32 | 12-02 21:44 | 12.2 | STATUS |
| CI wait | 12-02 21:44 | 12-02 21:50 | 6.0 | STATUS |
| verification | 12-02 21:50 | 12-02 21:51 | 1.2 | STATUS |
| description writing | 12-02 21:51 | 12-02 21:51 | 0.6 | STATUS |
| hand-back | 12-02 21:51 | 12-02 21:54 | 2.2 | STATUS |
| ship again | 12-02 21:54 | 12-02 21:54 | 0.2 | STATUS |
| hand-back | 12-02 21:54 | 12-02 21:54 | 0.1 | STATUS |
| (inside the rows above) local long gate | 12-02 21:06 | 12-02 21:25 | 19.3 | gate log, file times: approximate |
| (inside the rows above) local long gate | 12-02 21:32 | 12-02 21:44 | 12.0 | gate log, its own time; start and end are file times, approximate |
| (inside the rows above) local just check | 12-02 20:43 | 12-02 20:50 | 3.0 | gate log, its own time (pytest's); start and end are file times, approximate |
| (parallel) CI at 4e8ff0d: success | 12-02 21:06 | 12-02 21:22 | 16.0 | forge |
| (parallel) CI at 55215b4: success | 12-02 21:31 | 12-02 21:49 | 18.0 | forge |
| (not counted) wait for the owner's merge | 12-02 21:54 | 12-03 06:27 | 513.1 | forge |

### batch-33 CR-560, PR 548

Go 12-02 21:55 (STATUS: first dated step); ready 12-02 22:47 at a9707e0; **52 min**; rounds 1; open to go 1634 min; merge wait 460 min.

| step | start | end | min | source |
| --- | --- | --- | ---: | --- |
| start, before round 1 | 12-02 21:55 | 12-02 21:55 | 0.0 | STATUS |
| coder and inspector (one record) round 1 | 12-02 21:55 | 12-02 22:09 | 14.0 | STATUS |
| commit | 12-02 22:09 | 12-02 22:09 | 0.1 | STATUS |
| pre-push just check | 12-02 22:09 | 12-02 22:15 | 5.3 | STATUS |
| local long gate | 12-02 22:15 | 12-02 22:27 | 12.7 | STATUS |
| push and PR open | 12-02 22:27 | 12-02 22:28 | 0.6 | STATUS |
| ship again | 12-02 22:28 | 12-02 22:28 | 0.4 | STATUS |
| CI wait | 12-02 22:28 | 12-02 22:42 | 13.7 | STATUS |
| verification | 12-02 22:42 | 12-02 22:45 | 2.6 | STATUS |
| description writing | 12-02 22:45 | 12-02 22:45 | 0.4 | STATUS |
| ship again | 12-02 22:45 | 12-02 22:47 | 2.4 | STATUS |
| hand-back | 12-02 22:47 | 12-02 22:47 | 0.1 | STATUS |
| (inside the rows above) local long gate | 12-02 22:15 | 12-02 22:27 | 12.5 | gate log, its own time; start and end are file times, approximate |
| (inside the rows above) local just check | 12-02 22:10 | 12-02 22:15 | 4.1 | gate log, its own time (pytest's); start and end are file times, approximate |
| (parallel) CI at a9707e0: success | 12-02 22:28 | 12-02 22:42 | 13.9 | forge |
| (not counted) wait for the owner's merge | 12-02 22:47 | 12-03 06:27 | 459.6 | forge |

### batch-33 CR-561, PR 546

Go 12-02 20:48 (STATUS: first dated step); ready 12-03 00:19 at 4fd8da4; **211 min**; rounds 4; open to go 1567 min; merge wait 368 min.

| step | start | end | min | source |
| --- | --- | --- | ---: | --- |
| start, before round 1 | 12-02 20:48 | 12-02 20:48 | 0.0 | STATUS |
| coder round 1 | 12-02 20:48 | 12-02 21:04 | 15.9 | STATUS |
| inspector round 1 | 12-02 21:04 | 12-02 21:06 | 2.2 | STATUS |
| commit | 12-02 21:06 | 12-02 21:07 | 0.2 | STATUS |
| pre-push just check | 12-02 21:07 | 12-02 21:12 | 5.6 | STATUS |
| pre-push eval-dry-run: red | 12-02 21:12 | 12-02 21:14 | 1.4 | STATUS |
| between rounds | 12-02 21:14 | 12-02 21:14 | 0.0 | STATUS |
| coder round 2 | 12-02 21:14 | 12-02 21:24 | 10.8 | STATUS |
| inspector round 2: fix required | 12-02 21:24 | 12-02 21:25 | 1.0 | STATUS |
| between rounds | 12-02 21:25 | 12-02 21:25 | 0.0 | STATUS |
| coder round 3 | 12-02 21:25 | 12-02 21:37 | 11.5 | STATUS |
| inspector round 3 | 12-02 21:37 | 12-02 21:44 | 6.5 | STATUS |
| commit | 12-02 21:44 | 12-02 21:44 | 0.1 | STATUS |
| pre-push just check | 12-02 21:44 | 12-02 21:48 | 4.0 | STATUS |
| pre-push eval-dry-run | 12-02 21:48 | 12-02 21:53 | 5.7 | STATUS |
| push and PR open | 12-02 21:53 | 12-02 21:54 | 0.6 | STATUS |
| local long gate: red | 12-02 21:54 | 12-02 22:07 | 12.8 | STATUS |
| to a blocked hand-back | 12-02 22:07 | 12-02 22:08 | 1.0 | STATUS |
| wait (blocked) | 12-02 22:08 | 12-02 22:09 | 1.0 | STATUS |
| coder round 4 | 12-02 22:09 | 12-02 22:21 | 12.6 | STATUS |
| inspector round 4 | 12-02 22:21 | 12-02 22:22 | 1.0 | STATUS |
| commit | 12-02 22:22 | 12-02 22:23 | 0.2 | STATUS |
| local long gate: red | 12-02 22:23 | 12-02 22:51 | 28.3 | STATUS |
| local long gate: red | 12-02 22:51 | 12-02 23:02 | 11.0 | STATUS |
| local long gate | 12-02 23:02 | 12-02 23:23 | 20.6 | STATUS |
| rebase or restack | 12-02 23:23 | 12-02 23:28 | 5.9 | STATUS |
| eval-dry-run after the first ship | 12-02 23:28 | 12-02 23:34 | 5.5 | STATUS |
| inspector round 4 | 12-02 23:34 | 12-02 23:48 | 14.4 | STATUS |
| ship again | 12-02 23:48 | 12-02 23:49 | 0.2 | STATUS |
| local long gate | 12-02 23:49 | 12-02 23:58 | 9.9 | STATUS |
| verification | 12-02 23:58 | 12-03 00:17 | 18.6 | STATUS |
| verification | 12-03 00:17 | 12-03 00:17 | 0.2 | STATUS |
| description writing | 12-03 00:17 | 12-03 00:18 | 0.3 | STATUS |
| hand-back | 12-03 00:18 | 12-03 00:19 | 1.2 | STATUS |
| ship again | 12-03 00:19 | 12-03 00:19 | 0.5 | STATUS |
| hand-back | 12-03 00:19 | 12-03 00:19 | 0.1 | STATUS |
| (inside the rows above) local long gate: red | 12-02 21:54 | 12-02 22:07 | 12.5 | gate log, its own time; start and end are file times, approximate |
| (inside the rows above) local long gate: red | 12-02 22:23 | 12-02 22:51 | 12.3 | gate log, its own time; start and end are file times, approximate |
| (inside the rows above) local long gate: red | 12-02 22:51 | 12-02 23:02 | 10.6 | gate log, its own time; start and end are file times, approximate |
| (inside the rows above) local long gate | 12-02 23:12 | 12-02 23:23 | 9.9 | gate log, its own time; start and end are file times, approximate |
| (inside the rows above) local long gate | 12-02 23:49 | 12-02 23:58 | 9.7 | gate log, its own time; start and end are file times, approximate |
| (inside the rows above) local just check | 12-02 23:25 | 12-02 23:28 | 2.6 | gate log, its own time (pytest's); start and end are file times, approximate |
| (inside the rows above) local just check | 12-02 21:33 | 12-02 21:37 | 3.5 | gate log, its own time (pytest's); start and end are file times, approximate |
| (inside the rows above) local eval-dry-run | 12-02 21:27 | 12-02 21:33 | 6.3 | gate log, its own time; start and end are file times, approximate |
| (parallel) CI at e3954e6: failure | 12-02 21:54 | 12-02 22:07 | 13.1 | forge |
| (parallel) CI at a4fdd58: success | 12-02 23:23 | 12-02 23:40 | 17.0 | forge |
| (parallel) CI at 4fd8da4: success | 12-02 23:49 | 12-03 00:02 | 13.2 | forge |
| (not counted) wait for the owner's merge | 12-03 00:19 | 12-03 06:27 | 367.7 | forge |

### batch-33 CR-562, PR 549

Go 12-02 20:48 (STATUS: first dated step); ready 12-02 23:22 at b9f95b2; **154 min**; rounds 2; open to go 1567 min; merge wait 425 min.

| step | start | end | min | source |
| --- | --- | --- | ---: | --- |
| start, before round 1 | 12-02 20:48 | 12-02 20:48 | 0.0 | STATUS |
| coder round 1 | 12-02 20:48 | 12-02 21:20 | 32.5 | STATUS |
| inspector round 1: fix required | 12-02 21:20 | 12-02 21:28 | 7.2 | STATUS |
| to a blocked hand-back | 12-02 21:28 | 12-02 21:30 | 2.1 | STATUS |
| wait (blocked) | 12-02 21:30 | 12-02 21:31 | 1.4 | STATUS |
| coder round 2 | 12-02 21:31 | 12-02 21:58 | 26.5 | STATUS |
| inspector round 2 | 12-02 21:58 | 12-02 22:01 | 3.6 | STATUS |
| commit | 12-02 22:01 | 12-02 22:02 | 0.2 | STATUS |
| inspector round 2 | 12-02 22:02 | 12-02 22:21 | 20.0 | STATUS |
| pre-push just check | 12-02 22:21 | 12-02 22:25 | 3.4 | STATUS |
| pre-push eval-dry-run | 12-02 22:25 | 12-02 22:32 | 7.0 | STATUS |
| rebase or restack | 12-02 22:32 | 12-02 22:33 | 1.4 | STATUS |
| rebase or restack | 12-02 22:33 | 12-02 22:40 | 7.0 | STATUS |
| inspector round 2 | 12-02 22:40 | 12-02 22:44 | 4.1 | STATUS |
| pre-push just check | 12-02 22:44 | 12-02 22:48 | 3.5 | STATUS |
| pre-push eval-dry-run | 12-02 22:48 | 12-02 22:55 | 7.0 | STATUS |
| push and PR open | 12-02 22:55 | 12-02 22:55 | 0.3 | STATUS |
| local long gate: red | 12-02 22:55 | 12-02 23:13 | 17.5 | STATUS |
| verification | 12-02 23:13 | 12-02 23:19 | 6.3 | STATUS |
| description writing | 12-02 23:19 | 12-02 23:19 | 0.4 | STATUS |
| ship again | 12-02 23:19 | 12-02 23:22 | 2.3 | STATUS |
| ship again | 12-02 23:22 | 12-02 23:22 | 0.5 | STATUS |
| hand-back | 12-02 23:22 | 12-02 23:22 | 0.2 | STATUS |
| (inside the rows above) local eval-dry-run | 12-02 20:50 | 12-02 20:54 | 3.6 | gate log, its own time; start and end are file times, approximate |
| (inside the rows above) local eval-dry-run | 12-02 21:00 | 12-02 21:06 | 6.6 | gate log, its own time; start and end are file times, approximate |
| (inside the rows above) local eval-dry-run | 12-02 20:59 | 12-02 20:59 | 0.3 | gate log, its own time; start and end are file times, approximate |
| (inside the rows above) local eval-dry-run | 12-02 20:59 | 12-02 21:00 | 0.3 | gate log, its own time; start and end are file times, approximate |
| (inside the rows above) local just check | 12-02 22:21 | 12-02 22:25 | 3.1 | gate log, its own time (pytest's); start and end are file times, approximate |
| (inside the rows above) local just check | 12-02 22:44 | 12-02 22:48 | 3.2 | gate log, its own time (pytest's); start and end are file times, approximate |
| (inside the rows above) local eval-dry-run | 12-02 22:25 | 12-02 22:32 | 6.8 | gate log, its own time; start and end are file times, approximate |
| (inside the rows above) local eval-dry-run | 12-02 22:48 | 12-02 22:55 | 6.8 | gate log, its own time; start and end are file times, approximate |
| (inside the rows above) local eval-dry-run | 12-02 21:13 | 12-02 21:20 | 6.5 | gate log, its own time; start and end are file times, approximate |
| (inside the rows above) local long gate: red | 12-02 22:56 | 12-02 23:13 | 10.7 | gate log, its own time; start and end are file times, approximate |
| (inside the rows above) local just check | 12-02 21:06 | 12-02 21:13 | 6.3 | gate log, its own time (pytest's); start and end are file times, approximate |
| (parallel) CI at ae0e70f: success | 12-02 22:32 | 12-02 22:48 | 15.3 | forge |
| (parallel) CI at b9f95b2: failure | 12-02 22:55 | 12-02 23:12 | 16.8 | forge |
| (not counted) wait for the owner's merge | 12-02 23:22 | 12-03 06:27 | 424.8 | forge |

### batch-33 CR-563, PR 553

Go 12-03 07:01 (STATUS: first dated step); ready 12-03 08:34 at 5f9ac1c; **93 min**; rounds 1; open to go 2180 min; merge wait 199 min.

| step | start | end | min | source |
| --- | --- | --- | ---: | --- |
| start, before round 1 | 12-03 07:01 | 12-03 07:01 | 0.0 | STATUS |
| coder round 1 | 12-03 07:01 | 12-03 07:46 | 44.4 | STATUS |
| inspector round 1 | 12-03 07:46 | 12-03 07:50 | 4.0 | STATUS |
| commit | 12-03 07:50 | 12-03 07:50 | 0.3 | STATUS |
| pre-push just check | 12-03 07:50 | 12-03 07:57 | 7.5 | STATUS |
| pre-push eval-dry-run | 12-03 07:57 | 12-03 08:04 | 6.8 | STATUS |
| push and PR open | 12-03 08:04 | 12-03 08:05 | 0.6 | STATUS |
| CI wait | 12-03 08:05 | 12-03 08:18 | 12.8 | STATUS |
| verification: NOT VERIFIED | 12-03 08:18 | 12-03 08:30 | 12.7 | STATUS |
| verification | 12-03 08:30 | 12-03 08:33 | 2.8 | STATUS |
| description writing | 12-03 08:33 | 12-03 08:33 | 0.3 | STATUS |
| hand-back | 12-03 08:33 | 12-03 08:34 | 0.3 | STATUS |
| ship again | 12-03 08:34 | 12-03 08:34 | 0.1 | STATUS |
| hand-back | 12-03 08:34 | 12-03 08:34 | 0.1 | STATUS |
| (inside the rows above) local eval-dry-run | 12-03 07:58 | 12-03 08:04 | 6.5 | gate log, its own time; start and end are file times, approximate |
| (inside the rows above) local just check | 12-03 07:50 | 12-03 07:57 | 7.1 | gate log, its own time (pytest's); start and end are file times, approximate |
| (parallel) CI at 5f9ac1c: success | 12-03 08:05 | 12-03 08:17 | 12.8 | forge |
| (not counted) wait for the owner's merge | 12-03 08:34 | 12-03 11:53 | 198.8 | forge |

### batch-33 CR-564, PR 555

Go 12-03 07:30 (STATUS: first dated step); ready 12-03 10:23 at 28c98f5; **172 min**; rounds 2; open to go 2209 min; merge wait 90 min.

| step | start | end | min | source |
| --- | --- | --- | ---: | --- |
| investigation | 12-03 07:30 | 12-03 07:30 | 0.0 | STATUS |
| start, before round 1 | 12-03 07:30 | 12-03 07:30 | 0.1 | STATUS |
| coder round 1 | 12-03 07:30 | 12-03 08:09 | 38.9 | STATUS |
| inspector round 1 | 12-03 08:09 | 12-03 08:22 | 12.8 | STATUS |
| between rounds | 12-03 08:22 | 12-03 08:22 | 0.0 | STATUS |
| coder and inspector (one record) round 2 | 12-03 08:22 | 12-03 09:02 | 39.8 | STATUS |
| commit | 12-03 09:02 | 12-03 09:03 | 0.7 | STATUS |
| pre-push just check | 12-03 09:03 | 12-03 09:17 | 14.7 | STATUS |
| pre-push eval-dry-run | 12-03 09:17 | 12-03 09:17 | 0.0 | STATUS |
| push and PR open | 12-03 09:17 | 12-03 09:18 | 0.8 | STATUS |
| verification: NOT VERIFIED | 12-03 09:18 | 12-03 09:40 | 21.9 | STATUS |
| CI wait | 12-03 09:40 | 12-03 09:41 | 0.5 | STATUS |
| description writing | 12-03 09:41 | 12-03 09:41 | 0.1 | STATUS |
| ship again | 12-03 09:41 | 12-03 09:42 | 1.6 | STATUS |
| rebase or restack | 12-03 09:42 | 12-03 09:43 | 0.5 | STATUS |
| CI wait | 12-03 09:43 | 12-03 09:59 | 16.1 | STATUS |
| description writing | 12-03 09:59 | 12-03 09:59 | 0.1 | STATUS |
| ship again | 12-03 09:59 | 12-03 10:00 | 1.1 | STATUS |
| rebase or restack | 12-03 10:00 | 12-03 10:00 | 0.2 | STATUS |
| description writing | 12-03 10:00 | 12-03 10:00 | 0.1 | STATUS |
| description pass: NOT VERIFIED | 12-03 10:00 | 12-03 10:04 | 4.1 | STATUS |
| CI wait | 12-03 10:04 | 12-03 10:19 | 14.6 | STATUS |
| description writing | 12-03 10:19 | 12-03 10:19 | 0.1 | STATUS |
| description pass | 12-03 10:19 | 12-03 10:21 | 1.6 | STATUS |
| description writing | 12-03 10:21 | 12-03 10:21 | 0.3 | STATUS |
| description pass | 12-03 10:21 | 12-03 10:22 | 1.0 | STATUS |
| ship again | 12-03 10:22 | 12-03 10:22 | 0.5 | STATUS |
| hand-back | 12-03 10:22 | 12-03 10:23 | 0.2 | STATUS |
| (inside the rows above) local eval-dry-run | 12-03 09:06 | 12-03 09:17 | 11.2 | gate log, its own time; start and end are file times, approximate |
| (inside the rows above) local just check | 12-03 09:03 | 12-03 09:06 | 3.1 | gate log, its own time (pytest's); start and end are file times, approximate |
| (parallel) CI at 3964965: success | 12-03 09:18 | 12-03 09:30 | 12.2 | forge |
| (parallel) CI at 9581e0e: success | 12-03 09:42 | 12-03 09:58 | 16.3 | forge |
| (parallel) CI at 28c98f5: success | 12-03 10:00 | 12-03 10:18 | 18.6 | forge |
| (not counted) wait for the owner's merge | 12-03 10:23 | 12-03 11:53 | 90.3 | forge |

### batch-33 CR-565, PR 558

Go 12-03 07:14 (STATUS: first dated step); ready 12-03 10:37 at 7831e88; **204 min**; rounds 3; open to go 2193 min; merge wait 75 min.

| step | start | end | min | source |
| --- | --- | --- | ---: | --- |
| start, before round 1 | 12-03 07:14 | 12-03 07:14 | 0.0 | STATUS |
| coder round 1 | 12-03 07:14 | 12-03 08:32 | 78.1 | STATUS |
| inspector round 1 | 12-03 08:32 | 12-03 08:36 | 4.2 | STATUS |
| between rounds | 12-03 08:36 | 12-03 08:36 | 0.1 | STATUS |
| coder round 2 | 12-03 08:36 | 12-03 09:21 | 45.3 | STATUS |
| inspector round 2: fix required | 12-03 09:21 | 12-03 09:27 | 5.2 | STATUS |
| between rounds | 12-03 09:27 | 12-03 09:27 | 0.0 | STATUS |
| coder round 3 | 12-03 09:27 | 12-03 09:53 | 25.9 | STATUS |
| inspector round 3 | 12-03 09:53 | 12-03 09:57 | 4.8 | STATUS |
| commit | 12-03 09:57 | 12-03 09:58 | 0.4 | STATUS |
| pre-push just check | 12-03 09:58 | 12-03 10:02 | 3.9 | STATUS |
| pre-push eval-dry-run | 12-03 10:02 | 12-03 10:09 | 6.9 | STATUS |
| push and PR open | 12-03 10:09 | 12-03 10:09 | 0.6 | STATUS |
| CI wait | 12-03 10:09 | 12-03 10:24 | 14.8 | STATUS |
| verification | 12-03 10:24 | 12-03 10:30 | 6.6 | STATUS |
| verification | 12-03 10:30 | 12-03 10:31 | 0.3 | STATUS |
| description writing | 12-03 10:31 | 12-03 10:33 | 2.4 | STATUS |
| description pass: NOT VERIFIED | 12-03 10:33 | 12-03 10:35 | 1.9 | STATUS |
| description writing | 12-03 10:35 | 12-03 10:35 | 0.3 | STATUS |
| description pass | 12-03 10:35 | 12-03 10:37 | 1.1 | STATUS |
| hand-back | 12-03 10:37 | 12-03 10:37 | 0.4 | STATUS |
| ship again | 12-03 10:37 | 12-03 10:37 | 0.3 | STATUS |
| hand-back | 12-03 10:37 | 12-03 10:37 | 0.2 | STATUS |
| (inside the rows above) local eval-dry-run | 12-03 10:02 | 12-03 10:08 | 6.6 | gate log, its own time; start and end are file times, approximate |
| (inside the rows above) local just check | 12-03 09:58 | 12-03 10:02 | 3.1 | gate log, its own time (pytest's); start and end are file times, approximate |
| (inside the rows above) local just check | 12-03 08:40 | 12-03 08:54 | 4.0 | gate log, its own time (pytest's); start and end are file times, approximate |
| (inside the rows above) local eval-dry-run | 12-03 08:54 | 12-03 09:06 | 11.3 | gate log, its own time; start and end are file times, approximate |
| (inside the rows above) local just check | 12-03 09:30 | 12-03 09:33 | 2.8 | gate log, its own time (pytest's); start and end are file times, approximate |
| (inside the rows above) local eval-dry-run | 12-03 09:33 | 12-03 09:40 | 7.0 | gate log, its own time; start and end are file times, approximate |
| (parallel) CI at 7831e88: success | 12-03 10:09 | 12-03 10:24 | 14.6 | forge |
| (not counted) wait for the owner's merge | 12-03 10:37 | 12-03 11:53 | 75.4 | forge |

### batch-33 CR-566, PR 562

Go 12-03 10:47 (STATUS: first dated step); ready 12-03 12:21 at 708831c; **94 min**; rounds 1; open to go 2406 min; merge wait 25 min.

| step | start | end | min | source |
| --- | --- | --- | ---: | --- |
| start, before round 1 | 12-03 10:47 | 12-03 10:47 | 0.0 | STATUS |
| coder and inspector (one record) round 1 | 12-03 10:47 | 12-03 11:26 | 39.0 | STATUS |
| commit | 12-03 11:26 | 12-03 11:26 | 0.2 | STATUS |
| pre-push just check | 12-03 11:26 | 12-03 11:44 | 17.5 | STATUS |
| pre-push eval-dry-run | 12-03 11:44 | 12-03 11:44 | 0.0 | STATUS |
| push and PR open | 12-03 11:44 | 12-03 11:45 | 0.8 | STATUS |
| verification | 12-03 11:45 | 12-03 11:55 | 10.5 | STATUS |
| ship again | 12-03 11:55 | 12-03 11:56 | 0.8 | STATUS |
| rebase or restack | 12-03 11:56 | 12-03 11:56 | 0.0 | STATUS |
| ship again | 12-03 11:56 | 12-03 11:56 | 0.4 | STATUS |
| CI wait | 12-03 11:56 | 12-03 12:19 | 22.4 | STATUS |
| description writing | 12-03 12:19 | 12-03 12:19 | 0.3 | STATUS |
| description pass | 12-03 12:19 | 12-03 12:20 | 1.1 | STATUS |
| hand-back | 12-03 12:20 | 12-03 12:20 | 0.3 | STATUS |
| ship again | 12-03 12:20 | 12-03 12:21 | 0.3 | STATUS |
| hand-back | 12-03 12:21 | 12-03 12:21 | 0.3 | STATUS |
| (inside the rows above) local just check | 12-03 11:33 | 12-03 11:36 | 3.0 | gate log, its own time (pytest's); start and end are file times, approximate |
| (inside the rows above) local eval-dry-run | 12-03 11:37 | 12-03 11:44 | 6.9 | gate log, its own time; start and end are file times, approximate |
| (parallel) CI at ef8263c: success | 12-03 11:44 | 12-03 12:01 | 16.7 | forge |
| (parallel) CI at 708831c: success | 12-03 11:56 | 12-03 12:18 | 21.9 | forge |
| (not counted) wait for the owner's merge | 12-03 12:21 | 12-03 12:46 | 25.2 | forge |

### batch-33 CR-567, PR 554

Go 12-03 07:15 (STATUS: first dated step); ready 12-03 09:27 at df020da; **132 min**; rounds 2; open to go 2194 min; merge wait 146 min.

| step | start | end | min | source |
| --- | --- | --- | ---: | --- |
| start, before round 1 | 12-03 07:15 | 12-03 07:15 | 0.0 | STATUS |
| coder round 1 | 12-03 07:15 | 12-03 07:46 | 31.3 | STATUS |
| inspector round 1 | 12-03 07:46 | 12-03 08:05 | 18.7 | STATUS |
| between rounds | 12-03 08:05 | 12-03 08:05 | 0.2 | STATUS |
| coder round 2 | 12-03 08:05 | 12-03 08:20 | 15.5 | STATUS |
| inspector round 2 | 12-03 08:20 | 12-03 08:22 | 2.0 | STATUS |
| commit | 12-03 08:22 | 12-03 08:23 | 0.4 | STATUS |
| pre-push just check | 12-03 08:23 | 12-03 08:33 | 9.6 | STATUS |
| pre-push eval-dry-run | 12-03 08:33 | 12-03 08:39 | 6.3 | STATUS |
| local long gate | 12-03 08:39 | 12-03 09:00 | 20.8 | STATUS |
| push and PR open | 12-03 09:00 | 12-03 09:00 | 0.7 | STATUS |
| CI wait | 12-03 09:00 | 12-03 09:16 | 15.8 | STATUS |
| verification | 12-03 09:16 | 12-03 09:24 | 8.4 | STATUS |
| description writing | 12-03 09:24 | 12-03 09:25 | 0.8 | STATUS |
| description pass | 12-03 09:25 | 12-03 09:26 | 1.0 | STATUS |
| hand-back | 12-03 09:26 | 12-03 09:26 | 0.3 | STATUS |
| ship again | 12-03 09:26 | 12-03 09:27 | 0.2 | STATUS |
| hand-back | 12-03 09:27 | 12-03 09:27 | 0.2 | STATUS |
| (inside the rows above) local long gate | 12-03 08:39 | 12-03 09:00 | 20.6 | gate log, its own time; start and end are file times, approximate |
| (inside the rows above) local eval-dry-run | 12-03 08:33 | 12-03 08:39 | 6.0 | gate log, its own time; start and end are file times, approximate |
| (inside the rows above) local just check | 12-03 08:29 | 12-03 08:32 | 3.3 | gate log, its own time (pytest's); start and end are file times, approximate |
| (inside the rows above) local just check: red | 12-03 08:23 | 12-03 08:29 | 5.8 | gate log, its own time (pytest's); start and end are file times, approximate |
| (parallel) CI at df020da: success | 12-03 09:00 | 12-03 09:16 | 15.7 | forge |
| (not counted) wait for the owner's merge | 12-03 09:27 | 12-03 11:53 | 145.9 | forge |

### batch-33 CR-568, PR 556

Go 12-03 08:36 (STATUS: first dated step); ready 12-03 10:20 at 33a8fb0; **104 min**; rounds 2; open to go 2275 min; merge wait 93 min.

| step | start | end | min | source |
| --- | --- | --- | ---: | --- |
| start, before round 1 | 12-03 08:36 | 12-03 08:49 | 13.1 | STATUS |
| coder round 1 | 12-03 08:49 | 12-03 09:08 | 18.6 | STATUS |
| inspector round 1 | 12-03 09:08 | 12-03 09:10 | 2.3 | STATUS |
| between rounds | 12-03 09:10 | 12-03 09:10 | 0.0 | STATUS |
| coder round 2 | 12-03 09:10 | 12-03 09:16 | 5.8 | STATUS |
| inspector round 2 | 12-03 09:16 | 12-03 09:18 | 1.8 | STATUS |
| commit | 12-03 09:18 | 12-03 09:18 | 0.2 | STATUS |
| pre-push just check | 12-03 09:18 | 12-03 09:22 | 3.6 | STATUS |
| push and PR open | 12-03 09:22 | 12-03 09:22 | 0.6 | STATUS |
| CI wait | 12-03 09:22 | 12-03 09:38 | 15.9 | STATUS |
| ship again | 12-03 09:38 | 12-03 09:49 | 11.1 | STATUS |
| rebase or restack | 12-03 09:49 | 12-03 09:49 | 0.3 | STATUS |
| CI wait | 12-03 09:49 | 12-03 10:01 | 12.1 | STATUS |
| verification | 12-03 10:01 | 12-03 10:11 | 9.8 | STATUS |
| verification | 12-03 10:11 | 12-03 10:16 | 4.5 | STATUS |
| description writing | 12-03 10:16 | 12-03 10:17 | 0.9 | STATUS |
| description pass | 12-03 10:17 | 12-03 10:18 | 1.7 | STATUS |
| ship again | 12-03 10:18 | 12-03 10:19 | 0.6 | STATUS |
| hand-back | 12-03 10:19 | 12-03 10:20 | 1.2 | STATUS |
| (inside the rows above) local long gate | 12-03 09:38 | 12-03 09:48 | 10.2 | gate log, file times: approximate |
| (inside the rows above) local just check | 12-03 09:18 | 12-03 09:21 | 3.2 | gate log, its own time (pytest's); start and end are file times, approximate |
| (parallel) CI at fb9e342: success | 12-03 09:22 | 12-03 09:38 | 15.8 | forge |
| (parallel) CI at 33a8fb0: success | 12-03 09:49 | 12-03 10:01 | 12.2 | forge |
| (not counted) wait for the owner's merge | 12-03 10:20 | 12-03 11:53 | 92.7 | forge |

### batch-33 CR-569, PR 561

Go 12-03 10:32 (STATUS: first dated step); ready 12-03 12:46 at 7803b54; **134 min**; rounds 3; open to go 2391 min; merge wait 1 min.

| step | start | end | min | source |
| --- | --- | --- | ---: | --- |
| investigation | 12-03 10:32 | 12-03 10:32 | 0.0 | STATUS |
| start, before round 1 | 12-03 10:32 | 12-03 10:32 | 0.0 | STATUS |
| coder and inspector (one record) round 1 | 12-03 10:32 | 12-03 10:54 | 21.8 | STATUS |
| between rounds | 12-03 10:54 | 12-03 10:54 | 0.1 | STATUS |
| coder and inspector (one record) round 2 | 12-03 10:54 | 12-03 11:11 | 16.8 | STATUS |
| commit | 12-03 11:11 | 12-03 11:11 | 0.2 | STATUS |
| pre-push just check | 12-03 11:11 | 12-03 11:21 | 9.6 | STATUS |
| pre-push eval-dry-run | 12-03 11:21 | 12-03 11:21 | 0.0 | STATUS |
| local long gate | 12-03 11:21 | 12-03 11:35 | 14.5 | STATUS |
| push and PR open | 12-03 11:35 | 12-03 11:36 | 0.8 | STATUS |
| verification | 12-03 11:36 | 12-03 11:47 | 11.2 | STATUS |
| description writing | 12-03 11:47 | 12-03 11:49 | 2.1 | STATUS |
| description pass | 12-03 11:49 | 12-03 11:52 | 2.2 | STATUS |
| CI wait | 12-03 11:52 | 12-03 11:52 | 0.3 | STATUS |
| description writing | 12-03 11:52 | 12-03 11:53 | 1.4 | STATUS |
| rebase or restack | 12-03 11:53 | 12-03 11:54 | 1.1 | STATUS |
| eval-dry-run after the first ship: red | 12-03 11:54 | 12-03 12:05 | 10.5 | STATUS |
| between rounds | 12-03 12:05 | 12-03 12:05 | 0.1 | STATUS |
| coder and inspector (one record) round 3 | 12-03 12:05 | 12-03 12:12 | 6.8 | STATUS |
| commit | 12-03 12:12 | 12-03 12:12 | 0.0 | STATUS |
| just check after the first ship | 12-03 12:12 | 12-03 12:15 | 3.1 | STATUS |
| ship again | 12-03 12:15 | 12-03 12:15 | 0.3 | STATUS |
| local long gate | 12-03 12:15 | 12-03 12:27 | 11.9 | STATUS |
| description pass | 12-03 12:27 | 12-03 12:43 | 16.1 | STATUS |
| description pass | 12-03 12:43 | 12-03 12:44 | 0.2 | STATUS |
| description writing | 12-03 12:44 | 12-03 12:44 | 0.6 | STATUS |
| description pass | 12-03 12:44 | 12-03 12:45 | 1.1 | STATUS |
| hand-back | 12-03 12:45 | 12-03 12:45 | 0.3 | STATUS |
| ship again | 12-03 12:45 | 12-03 12:46 | 0.2 | STATUS |
| hand-back | 12-03 12:46 | 12-03 12:46 | 0.2 | STATUS |
| (inside the rows above) local long gate | 12-03 11:22 | 12-03 11:35 | 13.6 | gate log, its own time; start and end are file times, approximate |
| (inside the rows above) local long gate | 12-03 12:15 | 12-03 12:27 | 11.7 | gate log, its own time; start and end are file times, approximate |
| (inside the rows above) local just check | 12-03 10:57 | 12-03 11:01 | 3.9 | gate log, its own time (pytest's); start and end are file times, approximate |
| (inside the rows above) local just check | 12-03 12:07 | 12-03 12:10 | 3.0 | gate log, its own time (pytest's); start and end are file times, approximate |
| (inside the rows above) local just check | 12-03 10:36 | 12-03 10:40 | 2.9 | gate log, its own time (pytest's); start and end are file times, approximate |
| (inside the rows above) local eval-dry-run | 12-03 11:01 | 12-03 11:08 | 6.2 | gate log, its own time; start and end are file times, approximate |
| (inside the rows above) local eval-dry-run | 12-03 10:40 | 12-03 10:49 | 7.2 | gate log, its own time; start and end are file times, approximate |
| (inside the rows above) local eval-dry-run | 12-03 11:14 | 12-03 11:21 | 6.2 | gate log, its own time; start and end are file times, approximate |
| (inside the rows above) local eval-dry-run | 12-03 11:58 | 12-03 12:05 | 6.9 | gate log, its own time; start and end are file times, approximate |
| (inside the rows above) local just check | 12-03 11:12 | 12-03 11:14 | 2.7 | gate log, its own time (pytest's); start and end are file times, approximate |
| (inside the rows above) local just check | 12-03 12:12 | 12-03 12:15 | 2.9 | gate log, its own time (pytest's); start and end are file times, approximate |
| (inside the rows above) local just check: red | 12-03 11:54 | 12-03 11:58 | 3.0 | gate log, its own time (pytest's); start and end are file times, approximate |
| (parallel) CI at 44ad9b1: success | 12-03 11:36 | 12-03 11:51 | 15.5 | forge |
| (parallel) CI at 7803b54: success | 12-03 12:15 | 12-03 12:33 | 18.2 | forge |
| (not counted) wait for the owner's merge | 12-03 12:46 | 12-03 12:46 | 0.6 | forge |

### batch-33 CR-570, PR 564

Go 12-03 12:11 (STATUS: first dated step); ready 12-03 15:00 at de5c09e; **169 min**; rounds 2; open to go 2490 min; merge wait 32 min.

| step | start | end | min | source |
| --- | --- | --- | ---: | --- |
| start, before round 1 | 12-03 12:11 | 12-03 12:11 | 0.0 | STATUS |
| coder and inspector (one record) | 12-03 12:11 | 12-03 13:26 | 75.2 | STATUS |
| coder and inspector (one record) round 2 | 12-03 13:26 | 12-03 14:04 | 38.2 | STATUS |
| commit | 12-03 14:04 | 12-03 14:04 | 0.2 | STATUS |
| pre-push just check | 12-03 14:04 | 12-03 14:24 | 19.7 | STATUS |
| pre-push eval-dry-run | 12-03 14:24 | 12-03 14:24 | 0.0 | STATUS |
| push and PR open | 12-03 14:24 | 12-03 14:25 | 0.6 | STATUS |
| CI wait | 12-03 14:25 | 12-03 14:35 | 10.6 | STATUS |
| CI wait | 12-03 14:35 | 12-03 14:36 | 0.9 | STATUS |
| local long gate | 12-03 14:36 | 12-03 14:46 | 10.0 | STATUS |
| verification | 12-03 14:46 | 12-03 14:57 | 11.0 | STATUS |
| description writing | 12-03 14:57 | 12-03 14:58 | 0.6 | STATUS |
| description pass | 12-03 14:58 | 12-03 14:59 | 1.0 | STATUS |
| description pass | 12-03 14:59 | 12-03 14:59 | 0.3 | STATUS |
| hand-back | 12-03 14:59 | 12-03 14:59 | 0.2 | STATUS |
| ship again | 12-03 14:59 | 12-03 15:00 | 0.1 | STATUS |
| hand-back | 12-03 15:00 | 12-03 15:00 | 0.1 | STATUS |
| (inside the rows above) local long gate | 12-03 14:36 | 12-03 14:46 | 9.9 | gate log, its own time; start and end are file times, approximate |
| (inside the rows above) local just check | 12-03 12:30 | 12-03 13:34 | 2.8 | gate log, its own time (pytest's); start and end are file times, approximate |
| (inside the rows above) local just check | 12-03 14:15 | 12-03 14:18 | 2.6 | gate log, its own time (pytest's); start and end are file times, approximate |
| (inside the rows above) local eval-dry-run | 12-03 14:18 | 12-03 14:24 | 5.9 | gate log, its own time; start and end are file times, approximate |
| (inside the rows above) local eval-dry-run | 12-03 12:38 | 12-03 13:41 | 7.2 | gate log, its own time; start and end are file times, approximate |
| (parallel) CI at de5c09e: success | 12-03 14:24 | 12-03 14:36 | 11.2 | forge |
| (not counted) wait for the owner's merge | 12-03 15:00 | 12-03 15:32 | 32.1 | forge |

### batch-33 CR-571, PR 563

Go 12-03 12:21 (STATUS: first dated step); ready 12-03 13:51 at 6aad16b; **90 min**; rounds 2; open to go 2500 min; merge wait 101 min.

| step | start | end | min | source |
| --- | --- | --- | ---: | --- |
| start, before round 1 | 12-03 12:21 | 12-03 12:21 | 0.0 | STATUS |
| coder and inspector (one record) | 12-03 12:21 | 12-03 12:47 | 25.7 | STATUS |
| coder and inspector (one record) round 2 | 12-03 12:47 | 12-03 13:11 | 24.8 | STATUS |
| commit | 12-03 13:11 | 12-03 13:11 | 0.0 | STATUS |
| pre-push just check | 12-03 13:11 | 12-03 13:19 | 7.2 | STATUS |
| pre-push eval-dry-run | 12-03 13:19 | 12-03 13:25 | 6.7 | STATUS |
| push and PR open | 12-03 13:25 | 12-03 13:26 | 0.6 | STATUS |
| verification | 12-03 13:26 | 12-03 13:48 | 22.0 | STATUS |
| CI wait | 12-03 13:48 | 12-03 13:48 | 0.2 | STATUS |
| description writing | 12-03 13:48 | 12-03 13:49 | 0.4 | STATUS |
| description pass | 12-03 13:49 | 12-03 13:50 | 1.9 | STATUS |
| hand-back | 12-03 13:50 | 12-03 13:51 | 0.2 | STATUS |
| ship again | 12-03 13:51 | 12-03 13:51 | 0.1 | STATUS |
| hand-back | 12-03 13:51 | 12-03 13:51 | 0.2 | STATUS |
| (parallel) CI at 6aad16b: success | 12-03 13:26 | 12-03 13:41 | 15.5 | forge |
| (not counted) wait for the owner's merge | 12-03 13:51 | 12-03 15:32 | 100.8 | forge |

### batch-33 CR-572, PR 567

Go 12-03 18:52 (STATUS: first dated step); ready 12-03 20:55 at 4f6c355; **123 min**; rounds 2; open to go 2890 min; merge wait 16 min.

| step | start | end | min | source |
| --- | --- | --- | ---: | --- |
| start, before round 1 | 12-03 18:52 | 12-03 18:52 | 0.0 | STATUS |
| coder and inspector (one record) round 1 | 12-03 18:52 | 12-03 19:41 | 49.5 | STATUS |
| between rounds | 12-03 19:41 | 12-03 19:41 | 0.0 | STATUS |
| coder and inspector (one record) round 2 | 12-03 19:41 | 12-03 20:18 | 36.6 | STATUS |
| commit | 12-03 20:18 | 12-03 20:18 | 0.3 | STATUS |
| pre-push just check | 12-03 20:18 | 12-03 20:28 | 9.6 | STATUS |
| pre-push eval-dry-run | 12-03 20:28 | 12-03 20:28 | 0.0 | STATUS |
| push and PR open | 12-03 20:28 | 12-03 20:28 | 0.5 | STATUS |
| CI wait | 12-03 20:28 | 12-03 20:45 | 16.5 | STATUS |
| verification | 12-03 20:45 | 12-03 20:51 | 6.7 | STATUS |
| description writing | 12-03 20:51 | 12-03 20:52 | 0.3 | STATUS |
| description pass | 12-03 20:52 | 12-03 20:53 | 1.5 | STATUS |
| hand-back | 12-03 20:53 | 12-03 20:54 | 0.5 | STATUS |
| ship again | 12-03 20:54 | 12-03 20:54 | 0.7 | STATUS |
| hand-back | 12-03 20:54 | 12-03 20:55 | 0.1 | STATUS |
| (inside the rows above) local just check | 12-03 20:18 | 12-03 20:21 | 2.8 | gate log, its own time (pytest's); start and end are file times, approximate |
| (inside the rows above) local eval-dry-run | 12-03 20:21 | 12-03 20:28 | 6.5 | gate log, its own time; start and end are file times, approximate |
| (inside the rows above) local just check | 12-03 19:07 | 12-03 20:05 | 2.8 | gate log, its own time (pytest's); start and end are file times, approximate |
| (inside the rows above) local eval-dry-run | 12-03 19:47 | 12-03 19:51 | 1.7 | gate log, its own time; start and end are file times, approximate |
| (inside the rows above) local eval-dry-run | 12-03 19:11 | 12-03 20:02 | 7.0 | gate log, its own time; start and end are file times, approximate |
| (parallel) CI at 4f6c355: success | 12-03 20:28 | 12-03 20:44 | 16.5 | forge |
| (not counted) wait for the owner's merge | 12-03 20:55 | 12-03 21:11 | 16.1 | forge |

### batch-33 CR-573, PR 570

Go 12-03 20:39 (STATUS: first dated step); ready 12-03 22:05 at b203573; **85 min**; rounds 2; open to go 2998 min; merge wait 16 min.

| step | start | end | min | source |
| --- | --- | --- | ---: | --- |
| start, before round 1 | 12-03 20:39 | 12-03 20:39 | 0.0 | STATUS |
| coder round 1 | 12-03 20:39 | 12-03 21:01 | 22.1 | STATUS |
| between rounds | 12-03 21:01 | 12-03 21:07 | 5.7 | STATUS |
| pre-push just check | 12-03 21:07 | 12-03 21:47 | 40.0 | STATUS |
| pre-push eval-dry-run | 12-03 21:47 | 12-03 21:47 | 0.0 | STATUS |
| push and PR open | 12-03 21:47 | 12-03 21:47 | 0.5 | STATUS |
| verification | 12-03 21:47 | 12-03 21:52 | 4.8 | STATUS |
| verification | 12-03 21:52 | 12-03 21:58 | 5.5 | STATUS |
| CI wait | 12-03 21:58 | 12-03 22:03 | 5.3 | STATUS |
| description writing | 12-03 22:03 | 12-03 22:03 | 0.0 | STATUS |
| description pass | 12-03 22:03 | 12-03 22:04 | 0.8 | STATUS |
| hand-back | 12-03 22:04 | 12-03 22:04 | 0.2 | STATUS |
| ship again | 12-03 22:04 | 12-03 22:04 | 0.2 | STATUS |
| hand-back | 12-03 22:04 | 12-03 22:05 | 0.1 | STATUS |
| (inside the rows above) local eval-dry-run | 12-03 21:37 | 12-03 21:47 | 10.1 | gate log, file times: approximate |
| (inside the rows above) local just check | 12-03 21:34 | 12-03 21:37 | 3.1 | gate log, its own time (pytest's); start and end are file times, approximate |
| (parallel) CI at b203573: success | 12-03 21:47 | 12-03 22:03 | 15.6 | forge |
| (not counted) wait for the owner's merge | 12-03 22:05 | 12-03 22:20 | 15.7 | forge |

### batch-33 CR-574, PR 569

Go 12-03 20:39 (STATUS: first dated step); ready 12-03 21:58 at 12e930c; **79 min**; rounds 2; open to go 2998 min; merge wait 55 min.

| step | start | end | min | source |
| --- | --- | --- | ---: | --- |
| start, before round 1 | 12-03 20:39 | 12-03 20:39 | 0.0 | STATUS |
| coder and inspector (one record) | 12-03 20:39 | 12-03 21:05 | 25.7 | STATUS |
| coder and inspector (one record) round 2 | 12-03 21:05 | 12-03 21:17 | 12.2 | STATUS |
| commit | 12-03 21:17 | 12-03 21:17 | 0.1 | STATUS |
| pre-push just check | 12-03 21:17 | 12-03 21:35 | 18.2 | STATUS |
| pre-push just mod | 12-03 21:35 | 12-03 21:36 | 0.0 | STATUS |
| pre-push eval-dry-run | 12-03 21:36 | 12-03 21:36 | 0.0 | STATUS |
| push and PR open | 12-03 21:36 | 12-03 21:36 | 0.7 | STATUS |
| verification | 12-03 21:36 | 12-03 21:51 | 14.9 | STATUS |
| CI wait | 12-03 21:51 | 12-03 21:52 | 0.4 | STATUS |
| description writing | 12-03 21:52 | 12-03 21:52 | 0.0 | STATUS |
| description pass: NOT VERIFIED | 12-03 21:52 | 12-03 21:53 | 1.3 | STATUS |
| description pass: NOT VERIFIED | 12-03 21:53 | 12-03 21:54 | 1.1 | STATUS |
| description pass: NOT VERIFIED | 12-03 21:54 | 12-03 21:56 | 2.4 | STATUS |
| description pass | 12-03 21:56 | 12-03 21:57 | 0.9 | STATUS |
| hand-back | 12-03 21:57 | 12-03 21:58 | 0.3 | STATUS |
| ship again | 12-03 21:58 | 12-03 21:58 | 0.2 | STATUS |
| hand-back | 12-03 21:58 | 12-03 21:58 | 0.1 | STATUS |
| (inside the rows above) local eval-dry-run | 12-03 21:23 | 12-03 21:35 | 12.4 | gate log, its own time; start and end are file times, approximate |
| (parallel) CI at 12e930c: success | 12-03 21:36 | 12-03 21:50 | 14.1 | forge |
| (not counted) wait for the owner's merge | 12-03 21:58 | 12-03 22:53 | 55.5 | forge |

### batch-33 CR-575, PR 568

Go 12-03 20:39 (STATUS: first dated step); ready 12-03 23:15 at 4c771a7; **156 min**; rounds 4; open to go 2998 min; merge wait 31 min.

| step | start | end | min | source |
| --- | --- | --- | ---: | --- |
| start, before round 1 | 12-03 20:39 | 12-03 20:39 | 0.0 | STATUS |
| coder round 1 | 12-03 20:39 | 12-03 20:58 | 18.6 | STATUS |
| between rounds | 12-03 20:58 | 12-03 20:59 | 1.7 | STATUS |
| coder round 2 | 12-03 20:59 | 12-03 21:08 | 8.2 | STATUS |
| between rounds | 12-03 21:08 | 12-03 21:19 | 11.6 | STATUS |
| coder round 3 | 12-03 21:19 | 12-03 21:25 | 5.3 | STATUS |
| inspector round 3 | 12-03 21:25 | 12-03 21:29 | 4.4 | STATUS |
| commit | 12-03 21:29 | 12-03 21:29 | 0.1 | STATUS |
| pre-push just check | 12-03 21:29 | 12-03 21:33 | 3.6 | STATUS |
| push and PR open | 12-03 21:33 | 12-03 21:34 | 0.8 | STATUS |
| verification: NOT VERIFIED | 12-03 21:34 | 12-03 21:47 | 13.0 | STATUS |
| CI wait | 12-03 21:47 | 12-03 21:49 | 2.7 | STATUS |
| to a blocked hand-back | 12-03 21:49 | 12-03 21:49 | 0.1 | STATUS |
| wait (blocked) | 12-03 21:49 | 12-03 22:21 | 31.3 | STATUS |
| coder and inspector (one record) round 4 | 12-03 22:21 | 12-03 22:28 | 7.4 | STATUS |
| commit | 12-03 22:28 | 12-03 22:28 | 0.0 | STATUS |
| just check after the first ship | 12-03 22:28 | 12-03 22:32 | 4.2 | STATUS |
| ship again | 12-03 22:32 | 12-03 22:33 | 0.5 | STATUS |
| ship again | 12-03 22:33 | 12-03 22:33 | 0.3 | STATUS |
| CI wait | 12-03 22:33 | 12-03 22:51 | 18.2 | STATUS |
| verification | 12-03 22:51 | 12-03 22:53 | 1.7 | STATUS |
| verification | 12-03 22:53 | 12-03 22:53 | 0.1 | STATUS |
| description writing | 12-03 22:53 | 12-03 22:53 | 0.2 | STATUS |
| ship again | 12-03 22:53 | 12-03 22:58 | 4.8 | STATUS |
| CI wait | 12-03 22:58 | 12-03 23:12 | 13.7 | STATUS |
| description writing | 12-03 23:12 | 12-03 23:12 | 0.1 | STATUS |
| description writing | 12-03 23:12 | 12-03 23:13 | 1.7 | STATUS |
| hand-back | 12-03 23:13 | 12-03 23:15 | 1.5 | STATUS |
| ship again | 12-03 23:15 | 12-03 23:15 | 0.2 | STATUS |
| description pass: NOT VERIFIED | 12-03 23:15 | 12-03 23:15 | 0.0 | STATUS |
| hand-back | 12-03 23:15 | 12-03 23:15 | 0.0 | STATUS |
| (inside the rows above) local just check | 12-03 22:29 | 12-03 22:32 | 3.5 | gate log, its own time (pytest's); start and end are file times, approximate |
| (inside the rows above) local just check | 12-03 22:55 | 12-03 22:58 | 2.9 | gate log, its own time (pytest's); start and end are file times, approximate |
| (parallel) CI at b1dc84e: success | 12-03 21:33 | 12-03 21:49 | 15.5 | forge |
| (parallel) CI at 27e32e2: success | 12-03 22:32 | 12-03 22:51 | 18.1 | forge |
| (parallel) CI at 4c771a7: success | 12-03 22:58 | 12-03 23:12 | 13.7 | forge |
| (not counted) wait for the owner's merge | 12-03 23:15 | 12-03 23:46 | 31.0 | forge |

### batch-33 CR-576, PR 573

Go 12-03 23:17 (STATUS: first dated step); ready 12-04 01:24 at 71600ca; **127 min**; rounds 5; open to go 3156 min; merge wait 338 min.

| step | start | end | min | source |
| --- | --- | --- | ---: | --- |
| start, before round 1 | 12-03 23:17 | 12-03 23:17 | 0.0 | STATUS |
| coder and inspector (one record) | 12-03 23:17 | 12-03 23:45 | 28.0 | STATUS |
| coder and inspector (one record) round 2 | 12-03 23:45 | 12-04 00:13 | 27.6 | STATUS |
| commit | 12-04 00:13 | 12-04 00:13 | 0.0 | STATUS |
| rebase or restack | 12-04 00:13 | 12-04 00:18 | 5.3 | STATUS |
| between rounds | 12-04 00:18 | 12-04 00:18 | 0.0 | STATUS |
| coder and inspector (one record) round 3 | 12-04 00:18 | 12-04 00:29 | 10.4 | STATUS |
| inspector round 3 | 12-04 00:29 | 12-04 00:29 | 0.0 | STATUS |
| commit | 12-04 00:29 | 12-04 00:29 | 0.0 | STATUS |
| pre-push just check | 12-04 00:29 | 12-04 00:32 | 3.5 | STATUS |
| pre-push eval-dry-run | 12-04 00:32 | 12-04 00:42 | 9.6 | STATUS |
| push and PR open | 12-04 00:42 | 12-04 00:42 | 0.5 | STATUS |
| verification: NOT VERIFIED | 12-04 00:42 | 12-04 00:51 | 8.8 | STATUS |
| verification: NOT VERIFIED | 12-04 00:51 | 12-04 00:51 | 0.4 | STATUS |
| CI wait | 12-04 00:51 | 12-04 01:21 | 29.1 | STATUS |
| description writing | 12-04 01:21 | 12-04 01:21 | 0.1 | STATUS |
| description pass | 12-04 01:21 | 12-04 01:23 | 2.6 | STATUS |
| ship again | 12-04 01:23 | 12-04 01:24 | 0.5 | STATUS |
| hand-back | 12-04 01:24 | 12-04 01:24 | 0.3 | STATUS |
| (inside the rows above) local eval-dry-run | 12-04 00:32 | 12-04 00:41 | 9.2 | gate log, its own time; start and end are file times, approximate |
| (parallel) CI at 71600ca: success, attempt 2 | 12-04 01:01 | 12-04 01:20 | 19.3 | forge |
| (not counted) wait for the owner's merge | 12-04 01:24 | 12-04 07:01 | 337.5 | forge |

### batch-33 CR-577, PR 572

Go 12-03 20:56 (STATUS: first dated step); ready 12-03 23:40 at 6ed73ca; **164 min**; rounds 3; open to go 3015 min; merge wait 441 min.

| step | start | end | min | source |
| --- | --- | --- | ---: | --- |
| start, before round 1 | 12-03 20:56 | 12-03 20:56 | 0.0 | STATUS |
| coder and inspector (one record) | 12-03 20:56 | 12-03 22:11 | 74.5 | STATUS |
| coder and inspector (one record) | 12-03 22:11 | 12-03 22:42 | 31.4 | STATUS |
| coder and inspector (one record) round 3, committed | 12-03 22:42 | 12-03 23:08 | 25.9 | STATUS |
| pre-push just check | 12-03 23:08 | 12-03 23:19 | 11.2 | STATUS |
| pre-push eval-dry-run | 12-03 23:19 | 12-03 23:19 | 0.0 | STATUS |
| push and PR open | 12-03 23:19 | 12-03 23:21 | 1.8 | STATUS |
| verification | 12-03 23:21 | 12-03 23:38 | 17.0 | STATUS |
| verification | 12-03 23:38 | 12-03 23:38 | 0.2 | STATUS |
| description writing | 12-03 23:38 | 12-03 23:39 | 0.4 | STATUS |
| description pass | 12-03 23:39 | 12-03 23:40 | 1.0 | STATUS |
| hand-back | 12-03 23:40 | 12-03 23:40 | 0.2 | STATUS |
| ship again | 12-03 23:40 | 12-03 23:40 | 0.2 | STATUS |
| hand-back | 12-03 23:40 | 12-03 23:40 | 0.1 | STATUS |
| (inside the rows above) local just check | 12-03 23:08 | 12-03 23:12 | 3.7 | gate log, its own time (pytest's); start and end are file times, approximate |
| (inside the rows above) local just check | 12-03 22:22 | 12-03 22:27 | 4.1 | gate log, its own time (pytest's); start and end are file times, approximate |
| (inside the rows above) local just check | 12-03 22:45 | 12-03 22:50 | 2.9 | gate log, its own time (pytest's); start and end are file times, approximate |
| (inside the rows above) local eval-dry-run | 12-03 23:12 | 12-03 23:19 | 7.1 | gate log, its own time; start and end are file times, approximate |
| (inside the rows above) local eval-dry-run | 12-03 22:27 | 12-03 22:36 | 8.8 | gate log, its own time; start and end are file times, approximate |
| (inside the rows above) local eval-dry-run | 12-03 22:50 | 12-03 22:58 | 7.8 | gate log, its own time; start and end are file times, approximate |
| (parallel) CI at 6ed73ca: success | 12-03 23:21 | 12-03 23:38 | 17.2 | forge |
| (not counted) wait for the owner's merge | 12-03 23:40 | 12-04 07:01 | 441.4 | forge |

### batch-33 CR-578, PR 575

Go 12-03 23:41 (STATUS: first dated step); ready 12-04 02:33 at b6c5fce; **172 min**; rounds 3; open to go 3180 min; merge wait 269 min.

| step | start | end | min | source |
| --- | --- | --- | ---: | --- |
| start, before round 1 | 12-03 23:41 | 12-03 23:41 | 0.0 | STATUS |
| coder and inspector (one record) | 12-03 23:41 | 12-04 00:24 | 43.6 | STATUS |
| coder and inspector (one record) round 2 | 12-04 00:24 | 12-04 00:49 | 24.9 | STATUS |
| commit | 12-04 00:49 | 12-04 00:50 | 0.2 | STATUS |
| pre-push just check | 12-04 00:50 | 12-04 01:00 | 10.2 | STATUS |
| pre-push eval-dry-run | 12-04 01:00 | 12-04 01:00 | 0.0 | STATUS |
| local long gate: red | 12-04 01:00 | 12-04 01:10 | 10.3 | STATUS |
| between rounds | 12-04 01:10 | 12-04 01:12 | 2.1 | STATUS |
| coder and inspector (one record) round 3 | 12-04 01:12 | 12-04 01:36 | 24.0 | STATUS |
| commit | 12-04 01:36 | 12-04 01:36 | 0.0 | STATUS |
| pre-push just check | 12-04 01:36 | 12-04 01:53 | 17.3 | STATUS |
| pre-push eval-dry-run | 12-04 01:53 | 12-04 01:53 | 0.0 | STATUS |
| local long gate | 12-04 01:53 | 12-04 02:10 | 16.2 | STATUS |
| push and PR open | 12-04 02:10 | 12-04 02:10 | 0.8 | STATUS |
| ship again | 12-04 02:10 | 12-04 02:11 | 0.5 | STATUS |
| CI wait | 12-04 02:11 | 12-04 02:21 | 9.8 | STATUS |
| verification | 12-04 02:21 | 12-04 02:31 | 10.0 | STATUS |
| verification | 12-04 02:31 | 12-04 02:31 | 0.2 | STATUS |
| description writing | 12-04 02:31 | 12-04 02:31 | 0.2 | STATUS |
| description pass | 12-04 02:31 | 12-04 02:32 | 1.0 | STATUS |
| ship again | 12-04 02:32 | 12-04 02:33 | 0.3 | STATUS |
| hand-back | 12-04 02:33 | 12-04 02:33 | 0.0 | STATUS |
| (inside the rows above) local long gate: red | 12-04 01:00 | 12-04 01:10 | 10.1 | gate log, its own time; start and end are file times, approximate |
| (inside the rows above) local long gate | 12-04 01:54 | 12-04 02:10 | 16.0 | gate log, its own time; start and end are file times, approximate |
| (inside the rows above) local just check | 12-04 01:22 | 12-04 01:25 | 3.0 | gate log, its own time (pytest's); start and end are file times, approximate |
| (parallel) CI at b6c5fce: success | 12-04 02:10 | 12-04 02:21 | 10.4 | forge |
| (not counted) wait for the owner's merge | 12-04 02:33 | 12-04 07:01 | 268.9 | forge |

### batch-33 CR-579, PR 576

Go 12-04 01:41 (STATUS: first dated step); ready 12-04 02:43 at ee2b8a6; **62 min**; rounds 2; open to go 3300 min; merge wait 258 min.

| step | start | end | min | source |
| --- | --- | --- | ---: | --- |
| start, before round 1 | 12-04 01:41 | 12-04 01:41 | 0.0 | STATUS |
| coder and inspector (one record) | 12-04 01:41 | 12-04 02:07 | 25.9 | STATUS |
| coder and inspector (one record) round 2 | 12-04 02:07 | 12-04 02:15 | 8.2 | STATUS |
| commit | 12-04 02:15 | 12-04 02:15 | 0.0 | STATUS |
| pre-push just check | 12-04 02:15 | 12-04 02:18 | 3.1 | STATUS |
| push and PR open | 12-04 02:18 | 12-04 02:19 | 0.6 | STATUS |
| CI wait | 12-04 02:19 | 12-04 02:36 | 17.4 | STATUS |
| verification | 12-04 02:36 | 12-04 02:39 | 2.6 | STATUS |
| verification | 12-04 02:39 | 12-04 02:39 | 0.3 | STATUS |
| description writing | 12-04 02:39 | 12-04 02:39 | 0.1 | STATUS |
| description pass: NOT VERIFIED | 12-04 02:39 | 12-04 02:41 | 1.1 | STATUS |
| description pass | 12-04 02:41 | 12-04 02:42 | 1.1 | STATUS |
| ship again | 12-04 02:42 | 12-04 02:43 | 1.0 | STATUS |
| hand-back | 12-04 02:43 | 12-04 02:43 | 0.5 | STATUS |
| (inside the rows above) local just check | 12-04 02:15 | 12-04 02:18 | 2.9 | gate log, its own time (pytest's); start and end are file times, approximate |
| (parallel) CI at ee2b8a6: success | 12-04 02:19 | 12-04 02:36 | 17.3 | forge |
| (not counted) wait for the owner's merge | 12-04 02:43 | 12-04 07:02 | 258.4 | forge |
