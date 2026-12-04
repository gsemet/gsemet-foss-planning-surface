# help ci tells a T3 Code Driver to use a wait the host forbids

`help ci` tells a Driver to wait with `gh pr checks --watch`, which T3 Code forbids a delegated child: CR-566's Driver recorded a pipeline wait and ended, and the Foreman had to wake it (events.jsonl 3245, 3285).

Wanted: the T3 Code host row says how a Driver waits for CI.

From the batch-33 retro (points kept by the retro critic), filed in P1 on the owner's word of 2026-12-04, for later.