# CR-685 page-scans: measure in a real VS Code window (C8, C9, C10)

Measured on 2026-12-25 and 2026-12-26.

## Result (2 MB mixed document, median)

| Action | Before | After | Samples (before / after) |
| --- | --- | --- | --- |
| Click on another block, a changed editor open, to that block's editor (save and render included) | 11.3 s (7.9 to 12.3 s) | 2.1 s (0.8 to 2.6 s) | 6 / 9 |
| Arrow key in edit mode, no editor open, to the new selection | 60 s (55 to 87 s) | 132 ms (88 to 536 ms) | 8 / 12 |

Enter and Escape were not timed in the window; the page tests count their reads (`tests.md`).

The machine was loaded, more for "after" than for "before", and the two were not produced the same
way (next section). So the gain is a lower bound more than an exact figure.

## How each side was produced

Same document, same measuring code, same number of samples for each launch (3 clicks, 4 arrow keys),
timed after the figures the `type` journey already had.

- **Before**: two short launches that ran the `type` journey only,
  `node out/test/integration/perfCampaign.js --document 2m --journey type --launches 1 --max-wait-minutes <n> --budget-minutes 9.8`.
- **After**: the three launches of `just perf-campaign` with no argument, where the `type` journey runs
  in a window that has already run `open` and `comment`.

Commits:

- Before: `0a076aa7` (the base of the branch), `src/` unchanged.
- After: `0a076aa7` plus the final change of the branch, not yet committed (the report folder therefore
  keeps the same sha). The measured `src/` diff has the stable patch id
  `82133a01f57eb42b431cd69bc26fb238bfaf914e` (`git diff -- src | git patch-id --stable`).

## Samples (ms)

| Launch (report folder under `out/reports/perf-campaign/`) | Load at start | Click on another block | Arrow key |
| --- | --- | --- | --- |
| before A, `20261225-233608-0a076aa7` | 30 % (noisy) | 12274, 11487, 11652 | 59939, 73897, 54583, 56974 |
| before B, `20261225-234502-0a076aa7` | 21 % after 42 s wait | 7890, 9481, 11050 | 58471, 60516, 79234, 86651 |
| after 1, `20261226-011217-0a076aa7` | 51 % after 120 s wait (noisy) | 818, 1368, 1269 | 152, 153, 99, 91 |
| after 2, same folder | 100 % after 120 s wait (noisy) | 2150, 2183, 2128 | 536, 431, 108, 112 |
| after 3, same folder | 91 % after 120 s wait (noisy) | 2138, 2565, 2135 | 398, 400, 94, 88 |

- Before B ran out of its time budget after its last sample: its figures come from its launch log.
- A first trial before, `20261225-232630-0a076aa7` (80 % load, a different number of samples, cut),
  is left out: its clicks took 11.9 to 22.1 s.
- Earlier "after" figures, taken the same way as "before" (two short launches, folders
  `20261226-002210-0a076aa7` and `20261226-002955-0a076aa7`, load 33 % and 52 %): click 1.2 s
  (0.9 to 1.6 s, 6 samples), arrow key 96 ms (64 to 126 ms, 8 samples). Their `src/` (patch id
  `a58bbb4014977292bb7f3dbedef6cb07f515b8df`) differs from the final one only in how `readBlockTree`
  builds its lists of children, so they are a cross-check, not the figures of the result.

## Document

`2m` of `just perf-campaign`: 2,026,526 bytes (main file 1,854,430), 15,415 lines, 24 each of Mermaid,
PlantUML, Vega-Lite and draw.io, 144 admonitions, 24 grids, 24 tab sets, 200 tables, 32 includes,
16 images, 400 threads; sha256 `36efa232286750eaa3ac0f6e360599ab326cb3417ca5643c24a93f3ac1fd15d3`.

## Machine and load

AMD Ryzen 7 7800X3D (8 cores, 16 logical), 31 GB, Windows 11 Home build 26200; VS Code 1.151.1
(Electron 43.8.13, extension host Node 24.22.3), extension 1.18.0, no PlantUML JAR.

The machine was not idle, contrary to the specification's "same idle machine". Before: a video export
and the test runs of other work (load at start 30 % and 21 %). After: a rendering job and the headless
Chromium runs of other work (load at start 51 %, 100 % and 91 %; at the end of the launches 81 %, 97 %
and 79 %). No other VS Code app-window test run was seen when the runs were started, and no process
was stopped.

## C9: the two measures joined the campaign

Condition tested on 2026-12-26 with the measuring code in the tree, both commands with no argument,
one after the other, on the loaded machine above:

| Command | Start to end (local time) | Duration | Exit |
| --- | --- | --- | --- |
| `just perf-campaign` (compile and bundle included) | 02:12:01 to 02:39:46 | 27 min 45 s | 0 |
| `just perf-kpi` | 02:39:46 to 02:45:26 | 5 min 40 s | 0 |
| Both | 02:12:01 to 02:45:26 | **33 min 25 s** (limit 45) | |

- Campaign budget: 27 min 28 s of 38 min, 6 min of it waiting for a quiet machine. Launches not run:
  none. Launches cut by the budget: none.

| Launch | Exit | Seconds | Cut by the budget |
| --- | --- | --- | --- |
| 2m-1 | 0 | 403 | no |
| 2m-2 | 0 | 459 | no |
| 2m-3 | 0 | 419 | no |

- Every KPI and both new figures have samples (medians of a loaded machine, not a baseline):

| Figure | Samples | Median (ms) |
| --- | --- | --- |
| Campaign KPI: Comment button to compose box | 15 | 43.3 |
| Campaign KPI: Save to highlight | 15 | 1735.4 |
| Campaign KPI: block open | 9 | 964.6 |
| Campaign KPI: block commit to re-rendered | 9 | 1434 |
| Campaign KPI: keystroke in source editor to preview | 24 | 784.7 |
| Campaign KPI: thread first action to the reply shown | 9 | 3953.3 |
| `perf-kpi`: comment-selection | 42 | 11.85 |
| `perf-kpi`: comment-create | 27 | 168 |
| New: click on another block, to its editor | 9 | 2134.5 |
| New: arrow key to the new selection | 12 | 131.9 |

So the measuring code is kept: three files under `test/`, run after the existing steps of the `type`
journey, figures of the detailed tables with no limit and not KPIs, described in "Performance
campaign" of `CONTRIBUTING.md`.

## C10: link with the freezes of the 2026-12-11 report

- **The link is not confirmed.** The report's long waits (a commit of up to 35 s, turning edit mode
  off in 14 to 32 s) are other actions than the two measured here: the report did not time these two,
  and this measure did not time those two against the old code. So the CHANGELOG line claims no fix
  of them.
- What the measure does show: on the old code, on the 2 MB document, the click took about 11 s and
  one arrow key about 1 minute.
- Not done: the repeated page scans of `src/page/features/blankRunHosts.ts` (`chainOf`, `heldHost`
  and `placeInHost` call `mappedChildren` once per blank run), and those of `finishMoveRefusal`.
