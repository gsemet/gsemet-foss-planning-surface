# CR-769 investigation (base 9f30781c8, which holds CR-765)
- Smallest change: move `plantUmlDrawnByHostInChromium`, `plantUmlPickInChromium` and `plantUmlTiesInChromium` (32 tests) from `test:breakout` (part 1) to a new `test:breakout-4`, run by `just ci-visual 4`. No `timeout-minutes` change, `ci.yml` untouched.
- Expected job time: part 1 463-561 s (was 575 to over 721), part 4 538-547 s (was 385-412). Longest is then part 2 (558-591 s, unchanged), at least 2 min under 720 s.
- Raising the limit is ruled out: `.agents/guidelines/ci.guidelines.md` rule 11 ("Never raise a timeout to make a slow or flaky run pass").
- Risk "Part 2 is next": its margin is about 2 min and one 223 s file is most of its test step.
- Risk "Runner variance": the same tests took 882 s and 1103 s of summed time on two runners.
- Risk "Still above the healthy-duration rule": 12 min is not "about twice" a 9 min job; only a fifth job would meet it.
- Questions: open: none

## Evidence of the cause
Job seconds (`gh run view` / jobs API), limit 720:

| Run | part 1 | part 2 | part 3 | part 4 |
|---|---|---|---|---|
| 53187061928 (CR-767 head) | 739, cancelled | 591 | 400 | 385 |
| 53193427661 (main 12be11e7d, no CR-765) | 591 | 560 | 405 | 403 |
| 53193710000 attempt 1 (CR-765) | 721, cancelled | 573 | 384 | 394 |
| 53193710000 attempt 2 (part 1 only) | 691 | - | - | - |
| 53200751152 (main 9f30781c8) | 575 | 558 | 415 | 412 |

- Attempt 1 of 53193710000 printed `ci-visual: passed` at 20:45:05 and was cancelled at 20:45:11, during the upload. The log of 53187061928 was not read.
- Part 1 steps, runs 53193710000 (attempt 2) / 53200751152: setup 53 / 47 s, scenarios (`test:visual --part 1`) 213 / 181 s, `test:breakout` 418 / 341 s. The Chromium tests are about 60 % of the job.
- Part 2: setup 78, scenarios 249, `test:breakout-2` 225 (one file). Part 3: 64, 229, walks 118. Part 4: 63, 347, no test step.
- Summed test time per file in part 1 (s, fast / slow runner): diagramPick 160/190, plantUmlPick 127/154, diagramTextEdit 75/84, diagramFileTextEdit 52/57, diagramTypes 44/51, plantUmlDrawnByHost 43/56, plantUmlTies 33/52. Total of 48 files: 882/1103.
- `node --test` runs 3 files at a time on these runners, in name order. A replay of that schedule over the JUnit times gives 331/403 s against 340/417 s measured.

## Why these three files
- Part 4 has the most room and no test step: one new step, no existing step changes.
- The three run side by side, so part 4 grows by the longest (127/154 s) and part 1 falls by about 100-115 s.
- Rejected: moving `diagramPick` alone (part 4 572-583 s, part 1 still 518-625 s); moving a screenshot group (parts are consecutive e2e groups, `test/visual/`, a wider change); more files to part 3 (10-25 s gained on part 1, a second step to edit).
- Moving `diagramTextEdit` and `diagramFileTextEdit` with `plantUmlPick` instead balances as well (part 1 453-545, part 4 538-547), but touches the files of the CR just merged and groups less plainly.

## Files and entry points
- `package.json:498-499`: remove the three from `test:breakout`; add `"test:breakout-4": "npm run bundle:web-host && node scripts/node-test.mjs breakout-4 out/test/page/plantUmlDrawnByHostInChromium.test.js out/test/page/plantUmlPickInChromium.test.js out/test/page/plantUmlTiesInChromium.test.js"`.
- `justfile:635-646` (comment) and `:665-674`: in the loop, `number` = 4 runs `STUDIO_REQUIRE_CHROMIUM=1 {{ npm }} run test:breakout-4 || failed=1`.
- `test/build/test_workflows.py:346-400`: `PART_4_CALLS` expects `test:breakout-4`; drop the three from `chromium_files`; assert the new script's exact text. Write this first (red).
- `test/build/visualScope.test.ts:15, 111, 196, 237`: `breakoutTests` takes `test:breakout-4` too. Without it the three files leave the visual-scope closure check.
- `CONTRIBUTING.md:654-664`, `docs/how-we-test.md:221-225`: where each Chromium test runs.
- `requirements/tiers/swrs/delivery/SwRS-MDOKFSTUDIO-DELIV-035.md:125` (what each visual part runs, S5), `requirements/tiers/log.md`, then `just requirements-update`.
- Unchanged: the test files and their markers, `scripts/visual-scope-paths.txt` (already holds `package.json`, `justfile`, `test/page/`), `.github/workflows/ci.yml`.
- The three files need no part 1 product: every part installs with `just dev-ci visual` and compiles and bundles in `visual:render` first. Their sources name no web host bundle (their helpers were not traced); keeping `bundle:web-host` (about 1 s) only follows `test:breakout-2`.

## Risks
- Part 2 is next: 558-591 s, `plantUmlFileInChromium` alone is 223 s. Out of this CR; worth a backlog item if it passes about 10 min.
- Runner variance: the slow-runner figures above are the ones to hold against 720 s.
- Still above the healthy-duration rule: total work is about 1960 s, about 8 min per job at best over four jobs.
- The 12 min value is asserted in `test/build/test_workflows.py:433` and written in `ci.guidelines.md:63`; both stay true.
- Parallel CRs: CR-768 and CR-770 worktrees had no change when read. By their requests they are VS Code host code and the Python lock; only `requirements/tiers/log.md` is a likely shared file.

## Evidence plan
- Kind: CI configuration; nothing to see, no screenshot.
- Before: the table above.
- After: the four visual jobs of the PR at its head (the PR changes `package.json` and `justfile`, so they run): each job's duration, and the JUnit counts showing each moved test ran once (`tests-breakout` + `tests-breakout-4` = the `test:breakout` count before, 278 on 53193710000; moved: 7 + 9 + 16 = 32).
- Local: only `test/build/test_workflows.py` and `test/build/visualScope.test.ts`; no Chromium suite (low memory).
- Cannot be shown: that no slow runner ever reaches the limit; one run is one sample. A dispatched second run (`gh workflow run ci.yml --ref <branch>`) gives another.

## Data
`work/investigator/`: job logs (`job-*.log`) and JUnit reports (`junit-p*-run*.xml`) of the runs above.
