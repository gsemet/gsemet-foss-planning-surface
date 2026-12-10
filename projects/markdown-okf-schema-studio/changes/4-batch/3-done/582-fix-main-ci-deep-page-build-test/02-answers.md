# Interview answers

Short name: `fix-deep-test`

No behaviour question: the fix keeps every behaviour and every check (the 256-level bounds and the depth marker stay proved). Filed and prioritised by the Chief of Staff on 2026-12-09 because main CI is red since 19:45 UTC and blocks CR-579 and CR-581 (ask A-20). The owner asked to add everything to the running batch.
1. fix-deep-test-Q1: **Destination.** The running batch batch-13, at once.
Destination: running batch batch-13.
Spec critic: no (a test and a performance fix without behaviour change).
2. fix-deep-test-Q2: **Optimise, do not shrink (owner, 2026-12-09).** The costly part is made linear with the same output and bounds; the test inputs stay at 20,000 levels; stop and report if impossible.
