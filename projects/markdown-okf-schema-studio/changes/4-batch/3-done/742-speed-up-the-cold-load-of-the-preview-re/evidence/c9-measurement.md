# C9: first preview of a window, three versions

Times in ms, from the opening request to the first contentful paint of the page that holds the rendered document.

## Result

The gain of 969a23d3 over main is much smaller than the first figures (0.93 s, 11.5 times). Main itself
opens this preview in 0.45 to 0.82 s (medians), not 4.71 s or 10.7 s: the first figures are not reproduced.

- Side preview, window at rest (side-settled): 448 -> 269 ms, 1.67 times (main ranges from 302 to 980).
- Side preview asked at window start: 646 -> 584 ms, 1.11 times.
- Studio tab: 816 -> 769 ms at window start (1.06), 550 -> 533 ms at rest (1.03).

Only the side preview at rest differs by more than the spread of the samples suggests; the others are within it.
The worker is ready at about the same time on main and on 969a23d3, so it does not explain the gain.

## Figures

| Case | Version | Samples (lost) | FCP median | min | max | main / version | Worker ready, median (min-max) | Counted FCP samples, ms |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| side-early | main 27cd6f62 | 5 (1) | 646 | 528 | 702 | 1.00 | 166 (119-213) | 528, 702, 591, 648, 646 |
| side-early | 37832cd3 | 5 (1) | 484 | 440 | 675 | 1.33 | 2244 (2197-2307) | 440, 475, 486, 484, 675 |
| side-early | 969a23d3 | 6 (0) | 583.5 | 451 | 799 | 1.11 | 167 (135-407) | 452, 484, 799, 683, 451, 789 |
| side-settled | main 27cd6f62 | 6 (0) | 447.5 | 302 | 980 | 1.00 | 95.5 (47-354) | 308, 501, 980, 302, 427, 468 |
| side-settled | 37832cd3 | 5 (1) | 254 | 219 | 361 | 1.76 | 2103 (2084-2180) | 219, 254, 235, 361, 267 |
| side-settled | 969a23d3 | 6 (0) | 268.5 | 252 | 393 | 1.67 | 54 (49-105) | 268, 269, 252, 254, 393, 269 |
| tab-early | main 27cd6f62 | 6 (0) | 816 | 640 | 1237 | 1.00 | 418 (308-612) | 744, 640, 766, 866, 1237, 1006 |
| tab-early | 37832cd3 | 6 (0) | 722.5 | 636 | 907 | 1.13 | 2495 (2413-2555) | 671, 636, 907, 716, 729, 891 |
| tab-early | 969a23d3 | 5 (1) | 769 | 664 | 911 | 1.06 | 412 (335-556) | 664, 769, 911, 840, 693 |
| tab-settled | main 27cd6f62 | 5 (1) | 550 | 462 | 620 | 1.00 | 259 (232-299) | 462, 620, 600, 550, 476 |
| tab-settled | 37832cd3 | 5 (1) | 515 | 408 | 752 | 1.07 | 2379 (2303-2566) | 408, 752, 652, 515, 425 |
| tab-settled | 969a23d3 | 6 (0) | 533 | 442 | 627 | 1.03 | 267.5 (246-358) | 442, 532, 534, 514, 563, 627 |

## Method

- Versions, packaged VSIX each (`npm ci`, `npm run package`, Node 24): main 27cd6f626c59abdf3e01f7a5a0ffd6a9869b0dc5,
  the first commit 37832cd3a7c7346152c50dfab8f4e9d08c45cc65 (built on its own older base b554c895, so it also lacks
  what main added since), this change 969a23d3ee9b86e6f6c3b5210e71c45d5686fb61.
- VS Code 1.151.1, Windows 11. Each sample: a new process, new user-data and extensions folders, the VSIX installed
  into them, `vscode.npm` and Copilot Chat disabled, workspace trust off, updates, telemetry and welcome pages off.
- Workspace: a fresh shallow clone of the public pingdotgg/t3code at 4241dfe2739b5fd5d4782aefb192d8dae59ba28b
  (41,676 tracked files, about 700 MB, no `node_modules`). Document: `CONTRIBUTING.md` (147 lines, 6,422 bytes).
- A small harness extension (`c9-harness-extension.js`, loaded as a development extension) sends the opening request
  and records the render worker's "ready" message. "early": asked as soon as an extension can activate;
  "settled": ten seconds later. Side preview: the document is opened as text, then `openPreview`. Studio tab:
  `vscode.openWith` with the Studio editor.
- The paint time is read after the open, through the debugging port: `performance.timeOrigin` plus the
  `first-contentful-paint` entry of the webview frame whose text holds the last paragraph of the document.
- Order: per round and case, the three versions back to back, rotated each round. Round 0 warms the disk cache and is
  not counted; rounds 1 to 6 are. The disk cache is never cold.
- Command (`CODE_DIR` the VS Code folder, `ROOT` a short scratch folder holding `t3/`, `vsix/`, `harness/`,
  `PW` the playwright-core folder, `OUT` the result file): `node ROOT/harness/measure.js 6`, the three harness files
  of this folder placed in `ROOT/harness/` without their `c9-harness-` prefix.

## Conditions and limits

- Free memory at launch: 8.75 to 11.91 GB of 31.1. No VS Code process before any sample; no build or test
  of mine alongside. Open windows of the machine's owner, left open: Chrome, T3 Code, a voice tool, a screen
  clip tool, the NVIDIA overlay.
- 6 of 84 samples lost, across the three versions, never more than one of a cell: the script looked for the page
  before the debugger had listed it. A repeat with more output showed the rendered document in the frame at the next
  look. All samples are in `c9-samples.json`.
- How the first figures were made is not recorded, so why they are so much larger is not known. A workspace with
  installed dependencies, or a busier machine, was not measured.
