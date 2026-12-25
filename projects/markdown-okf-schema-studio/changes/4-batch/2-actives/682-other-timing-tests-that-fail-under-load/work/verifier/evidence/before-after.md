# CR-682 before and after

Before: base `ac9561e8` (`git archive` compiled into the ignored folder `out/verify-base` of the worktree,
removed after the pass). After: head `a94586b1c76fc4526b4b4b7b58b362dc134cadd2`. Visible change: none
(tests, two log lines and the wording of two scenarios), so there is no screenshot.

Faults and delays are injected by `work/scratch/probes/probe.mjs`, loaded with `--import`: it wraps the
exports of compiled modules in memory, edits no file and is not committed. To run a pair again, from a
worktree that holds both trees: `node work/scratch/probes/run-probes.cjs <folder> <check>`.
Each log here is `<check>-<base|head>.log`; counts are tests passed / failed.

| Check | What is injected | Before (base) | After (head) | Claim |
| --- | --- | --- | --- | --- |
| c1-wait | rows 1-4: a pause longer than the limit, no processor used, inside the measured call | 0 / 5 | 5 / 0 | C1 |
| c2-scan | rows 1-4: the product call reads its input again and again for 1.5 times the limit | not run | 0 / 5 | C2 |
| c2-burn | rows 1-4: processor work longer than the limit | 0 / 5 | 0 / 5 | C2 |
| c2-helper | 12 files of section 1: the limit and 50 ms of processor work in every measure | no helper | 176 / 37 | C2 |
| c3-slow | section 2: the code slower than the old limit, in real time | 0 / 4 | 4 / 0 | C3 |
| c3-long | section 2: the code waits for the longer timeout | 0 / 4 | 0 / 4 | C3 |
| c4-delay | row 5: the JAR file data read 300 ms late | 0 / 1 | 1 / 0 | C4 |
| c4-three | row 5: three render slots | 0 / 1 | 0 / 1 | C4 |
| c5-turns | row 6: the renders held for 2000 turns of the loop | 0 / 1 | 1 / 0 | C5 |
| c5-none | row 6: no content patch seen | 0 / 1 | 0 / 1 | C5 |
| c5-two | row 6: each content patch seen twice | 0 / 1 | 0 / 1 | C5 |
| c5-delay600ms | row 6: the renders 600 ms late in real time | 1 / 0 | 1 / 0 | note under C5 |
| c6-late | row 7: the thread message reaches the frame 3 s late | 0 / 1 | 1 / 0 | C6 |
| c7-time | row 8: the time of the asset build (81.8 s, outside the 25 s test) | not run | 1 / 0 | C7 |
| c8-blocked | rows 9-10: page scripts lose their nonce, so the policy blocks them | not run | 0 / 6, page state named | C8 |
| row11-time | row 11: the same test, back to back under load | 66.1 s | 27.7 s | C8 |

The test names before and after (C10) are compared by `work/verifier/c10-names.cjs` on the CI junit files
of the base run and of the head run.
