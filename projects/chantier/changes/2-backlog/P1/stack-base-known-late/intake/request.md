# In a stack, a CR learns its base only when ship refuses

In a stack batch a CR learns the base it must sit on only when `ship` refuses, after its check, CI and long gate ran on the old base, which then run again. Seen on 3 CRs (CR-516, CR-561, CR-562).

Wanted: the Driver is told the chain base before its first push, and `gate` says when the head is not on it.

From the batch-33 retro (points kept by the retro critic), filed in P1 on the owner's word of 2026-12-04, for later.