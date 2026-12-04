# A stack lease passed to ship or gate gets a misleading refusal

A stack driver passes its stack lease to a CR's `ship` or `gate`, is told `claim lost ... stop now`, and goes on after judging by itself that its own lease is live (3 times; events.jsonl 2952, 3487, 3499).

Wanted: the refusal says the lease number is the stack's and names the form to run.

From the batch-33 retro (points kept by the retro critic), filed in P1 on the owner's word of 2026-12-04, for later.