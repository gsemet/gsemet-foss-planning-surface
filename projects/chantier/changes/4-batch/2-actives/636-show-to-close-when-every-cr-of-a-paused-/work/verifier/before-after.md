# CR-636 before and after (Costs page, demo batch-03 made paused; temporary copy of docs/demo, not committed)

Probe: `work/verifier/shoot.py` (uses scripts/docs_screenshots.py of each checkout, clock 2026-06-18T10:30:00Z).
Before = detached worktree at the base 03d375f; after = the worktree at 0e1b3d7.

| Pair | Before (03d375f) | After (0e1b3d7) |
| --- | --- | --- |
| Paused, every CR ended (merged, done, cancelled, abandoned), laptop | evidence/before-ended/costs-open-pc.png: red NOT FINISHED | evidence/after-ended/costs-open-pc.png: green READY TO CLOSE |
| same, phone (ticket scrolled to its top) | evidence/before-ended/costs-open-phone.png: red | evidence/after-ended/costs-open-phone.png: green, whole inside the ticket |
| same, "Copy as image" PNG, laptop | evidence/before-ended/copy-pc.png: red | evidence/after-ended/copy-pc.png: green |
| same, "Copy as image" PNG, phone width | evidence/before-ended/copy-phone.png: red | evidence/after-ended/copy-phone.png: green |

Control (paused, CRs still open, after only; unchanged red): evidence/after-open/costs-open-pc.png, costs-open-phone.png, copy-pc.png, copy-phone.png.

Looked at each image: only the fictional demo (shop-api, batch-03, example data); no username, no home folder. Not captured: French; closed/running batches (covered by tests).
The "Copy as image" laptop PNG has a black band at the bottom in a viewer that draws transparency black; the same band is in the before, so not this CR's.
