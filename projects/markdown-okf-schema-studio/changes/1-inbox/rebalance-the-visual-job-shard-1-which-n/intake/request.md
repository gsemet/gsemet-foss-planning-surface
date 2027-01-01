# Rebalance the visual job shard 1, which nears its 12 min limit

The visual job shard 1 runs too close to its 12 min limit: 594-649 s on passes, 2 timeouts in the last 3 heavy runs (runs 53187061928 and 53193710000). Fix at the source: rebalance the shard or raise the limit. Found in batch-16 while shipping CR-765; a timeout cancels the job and turns checks red, so each one costs a re-run.
## Addendum (2027-01-01, from CR-765)

CR-765 (PR 938) adds 10 Chromium tests (about 57 s of test time). Shard 1 took 9 min 51 s on main at 12be11e without them and 11 min 31 s with them, against a 12 min limit. Suggested: move Chromium test files to parts 2-4 (6-10 min) or raise the limit.
