# Rebalance the visual job shard 1, which nears its 12 min limit

The visual job shard 1 runs too close to its 12 min limit: 594-649 s on passes, 2 timeouts in the last 3 heavy runs (runs 53187061928 and 53193710000). Fix at the source: rebalance the shard or raise the limit. Found in batch-16 while shipping CR-765; a timeout cancels the job and turns checks red, so each one costs a re-run.