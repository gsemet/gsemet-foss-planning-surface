# Before and after: the comment journey of `just perf-campaign`

Command, run in each checkout from its root, the machine idle (load before each launch 1 to 15 %, the 20 % rule held):

    just perf-campaign --document 500k,2m,comments --journey comment --launches 3

- Before: detached worktree of origin/main, 36a98abc039754a8731010edcef2fa1dd28e9437 (run folder `20261212-120513-36a98abc`, summary copied as `perf-before-summary-36a98ab.md`; the worktree used the head worktree's `node_modules`, `package.json` and `package-lock.json` being identical at both SHAs, and is removed).
- After: the CR worktree at 0eba8a1fe983a08c4a89abf5e447f09784873690 (run folder `20261212-122411-0eba8a1f`, summary copied as `perf-after-summary-0eba8a1.md`).
- Both: VS Code 1.150.0, AMD Ryzen 7 7800X3D, 3 launches of 5 saves = 15 samples per figure. The campaign tool (`test/integration/perf*.ts`, `test/probe/`) is identical at both SHAs (the CR changes none of them).

| document | figure | before median / p95 (ms) | after median / p95 (ms) | samples |
|---|---|---|---|---|
| 500k mix | Save to highlight (comment creation), target 500 | 1579.6 / 2526.9 | 1317.2 / 2406.5 | 15 / 15 |
| 2m mix | Save to highlight | 5382.2 / 6324.3 | 4570.5 / 5740.9 | 15 / 15 |
| 2m comments variant | Save to highlight | 3952.5 / 4340.7 | 3394.6 / 3856.7 | 15 / 15 |
| 500k mix | Comment button to compose box (not this CR's) | 113.7 / 181.7 | 104 / 139.3 | 15 / 15 |
| 2m mix | Comment button to compose box | 410.9 / 527.5 | 411.3 / 507.2 | 15 / 15 |
| 2m comments variant | Comment button to compose box | 130.9 / 142.8 | 131.4 / 154.8 | 15 / 15 |

Full page document assignments (the reload count) during the comment journey, per launch: before 0, 0, 0 on each document; after 0, 0, 0 on each document (total 0). It was already 0 at the base.

Content patches posted by the host during the journey (the probe's `contentPatches`, `renders.before.patches` -> `renders.after.patches` in each `launches/<doc>-<n>.json`): before 0 -> 5 in each of the 9 launches; after 0 -> 5 in each of the 9 launches. The journey saves 5 comments, so at the head every save still renders and posts a content patch: none of the 45 saves took the in-place update.

Cause (read, not proved by a run): `src/session/features/threadChanges.ts` (eligibility, `stage.dependencies.length === 0 && stage.diagnostics.length === 0`) sends a stage with included files or diagnostics to the render path, and every generated campaign document has included files (`test/probe/perfComplexDocument.ts`, `includes: 8` per unit). The PR's Known gaps names "a stage with diagnostics or included files" but gives the placement check's two renders as the reason the 500 ms is not met.

The gain (500k: -262 ms, -17 %; 2m: -812 ms; comments: -558 ms) therefore comes from the cheaper placement check (the held render of the text before), not from the skipped render.

Not captured: a campaign on a document without included files (none exists in the campaign; adding one is a code or tool change, not the Verifier's).

CI KPI "comment creation" (`just perf-kpi` at 0eba8a1, log `work/scratch/perf-kpi-after.log`): `comment-create: median 375.1 ms, maximum 1170 ms, ratio 0.32 (met) [27 samples]`; `comment-selection: median 7.3 ms, maximum 40 ms, ratio 0.18 (met) [42 samples]`; `perf KPI: compared on this machine, the maximums hold for the CI runner`. No "before" KPI was run (not asked).
