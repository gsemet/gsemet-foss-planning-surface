# CR-685 page-scans: measure in a real VS Code window (C8, C9, C10)

Measured once, on 2026-12-25 and 2026-12-26.

## Result (2 MB mixed document, median)

| Action | Before | After | Samples (before / after) |
| --- | --- | --- | --- |
| Click on another block, a changed editor open, to that block's editor (save and render included) | 11.3 s (7.9 to 12.3 s) | 1.2 s (0.9 to 1.6 s) | 6 / 6 |
| Arrow key in edit mode, no editor open, to the new selection | 60 s (55 to 87 s) | 96 ms (64 to 126 ms) | 8 / 8 |

Enter and Escape were not timed in the window; the page tests count their reads (`tests.md`).

## Samples (ms)

| Launch (report folder under `out/reports/perf-campaign/`) | Load at start | Click on another block | Arrow key |
| --- | --- | --- | --- |
| before A, `20261225-233608-0a076aa7` | 30 % (noisy) | 12274, 11487, 11652 | 59939, 73897, 54583, 56974 |
| before B, `20261225-234502-0a076aa7` | 21 % after 42 s wait | 7890, 9481, 11050 | 58471, 60516, 79234, 86651 |
| after A, `20261226-002210-0a076aa7` | 33 % after 270 s wait (noisy) | 1075, 1352, 893 | 103, 107, 75, 64 |
| after B, `20261226-002955-0a076aa7` | 52 % after 300 s wait (noisy) | 1191, 1609, 1228 | 121, 126, 89, 81 |

- Before B ran out of its time budget after its last sample: its figures come from its launch log.
- A first trial before, `20261225-232630-0a076aa7` (80 % load, a different number of samples, cut),
  is left out: its clicks took 11.9 to 22.1 s.

## Commits and command

- Before: `0a076aa7` (the base of the branch), `src/` unchanged.
- After: `0a076aa7` plus this round's change, not yet committed (the report folders therefore keep the
  same sha). The measured `src/` diff has the stable patch id
  `a58bbb4014977292bb7f3dbedef6cb07f515b8df` (`git diff -- src | git patch-id --stable`).
- For each, `npm run compile && npm run bundle`, then, twice:
  `node out/test/integration/perfCampaign.js --document 2m --journey type --launches 1 --max-wait-minutes <n> --budget-minutes 9.8`,
  with the measuring code of `../work/measuring-code.patch` applied.

## Document

`2m` of `just perf-campaign`: 2,026,526 bytes (main file 1,854,430), 15,415 lines, 24 each of Mermaid,
PlantUML, Vega-Lite and draw.io, 144 admonitions, 24 grids, 24 tab sets, 200 tables, 32 includes,
16 images, 400 threads; sha256 `36efa232286750eaa3ac0f6e360599ab326cb3417ca5643c24a93f3ac1fd15d3`.

## Machine and load

AMD Ryzen 7 7800X3D (8 cores, 16 logical), 31 GB, Windows 11 Home build 26200; VS Code 1.151.1
(Electron 43.8.13, extension host Node 24.22.3), system Node 24.24.0, extension 1.18.0, no PlantUML
JAR.

The machine was not idle, contrary to the specification's "same idle machine": a video export and the
test runs of other work used it. No other VS Code app-window test run was seen at any check, and no
process was stopped. The load at start was higher for the "after" launches (33 % and 52 %) than for
the "before" ones (30 % and 21 %). The ratios (about 9 times for the click, about 600 times for the
arrow key) are far larger than this spread, but the absolute figures are not those of an idle machine.

## C9: did the two measures join the campaign?

No: measured once. The join condition (`just perf-campaign` and `just perf-kpi`, with no argument,
end in 45 minutes together, every launch finished and every KPI sampled) was **not tested**, so it is
neither shown nor refuted: these runs take longer than the 10 minutes one command may run in this
round, and the machine was not idle. The measuring code is not committed. It is kept in
`../work/measuring-code.patch` (three files under `test/`; applies on `0a076aa7`).

## C10: link with the freezes of the 2026-12-11 report

- **The link is not confirmed.** The report's long waits (a commit of up to 35 s, turning edit mode
  off in 14 to 32 s) are other actions than the two measured here: the report did not time these two,
  and this measure did not time those two. So the CHANGELOG line claims no fix of them.
- What the measure does show: on the old code, on the 2 MB document, the click took about 11 s and
  one arrow key about 1 minute.
- Not done: the repeated page scans of `src/page/features/blankRunHosts.ts` (`chainOf`, `heldHost`
  and `placeInHost` call `mappedChildren` once per blank run), and those of `finishMoveRefusal`.
