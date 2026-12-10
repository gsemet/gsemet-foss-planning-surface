# The Release driver is restarted at each release step

The release CR CR-524 took seven Release driver starts (leases 2 to 8): each approval, CI wait, merge and tag ends the Driver and a new one reads the CR again (events.jsonl 4405, 4426, 4450, 4461). Cost matters here.

Wanted: on a host that can resume a subagent, a release step resumes the same Driver.

From the batch-33 retro (points kept by the retro critic), filed in P1 on the owner's word of 2026-12-04, for later.