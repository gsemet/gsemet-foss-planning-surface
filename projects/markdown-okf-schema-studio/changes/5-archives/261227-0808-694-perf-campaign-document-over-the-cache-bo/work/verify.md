# CR-694 verification

Result: VERIFIED
Head: defc8a0122648b276c5ff67d6e55ed030b3d11f6
Claims: C1 to C8 proven; C9 and C10 do not apply (the document joined, with three launches).
Note (C6): the machine was not strictly idle (3 of 6 launches marked noisy); the description says so.
open: none

All claims judged at defc8a0122648b276c5ff67d6e55ed030b3d11f6 (= PR 839 head, one commit on origin/main 89eb0426).
`gates/` means `work/gates/`. PR body as posted equals `work/pr-body.md` (diff: one trailing blank line).

## Commands run here

`fnm exec -- npx tsc -p .` then `node --test out/test/build/perfComplexDocument.test.js out/test/build/perfCampaign.test.js`: tests 38, pass 38, fail 0. The CR adds these checks (card's way out). `git status --porcelain` stayed empty.

Old runner: `git show origin/main:test/integration/perfCampaign.ts`, transpiled with esbuild over `out/test/integration/perfCampaign.js`, then `node --test out/test/build/perfCampaign.test.js`: tests 34, pass 28, fail 6. Built file restored, then 34 pass, 0 fail.

## Claims

C1: proven. Test "the chunks document is cut into about 400 render chunks ..." passes. It calls the product's `splitIntoRenderChunks` on the body without frontmatter, asserts the result is defined (not rendered whole), 380 to 420, and more than `MAX_CACHED_CHUNKS`, imported from `src/core/render/incrementalRender.ts` (only product change: `export`).

C2: proven. The pinned-values test passes with `chunks` (1,968,876 bytes, 32,083 lines, SHA-256 23841ba2...). The diff of `perfComplexDocument.test.ts` only adds lines, so the six existing values are unchanged.

C3: proven. Tests pass: three `2m` launches with the default journeys then three `chunks` with `live`; KPIs all on `2m`; `chunks` at 900 ms gives exit 0. `KPIS` is unchanged in the diff (comment only). On the base runner 6 tests fail, the default-run ones among them.

C4: proven. "chunks runs alone when it is named, and not when only journeys are named" and "a budget that ends during or before the chunks launches ..." pass (exit 0; `cut` = chunks-1, `notRun` = chunks-2, chunks-3 during; all three not run before).

C5: proven. `git diff origin/main...HEAD -- test/build/perfCampaign.test.ts`: changed assertions are in the five tests the description names (default run; "open first"; long waits and slow launches; `--budget-minutes`; 25 % load), each due to the three added launches. The other edits are stubs (`minutes` gets the time left; KPI-table `alter`), no assertion.

C6: proven from records (not run again). `gates/times.log`: commit defc8a0, campaign 05:35:33 to 06:02:07 exit 0, KPIs 06:02:07 to 06:06:27 exit 0: 30 min 54 s, under 45. `campaign-report.json`: sha defc8a0, dirty false, notRun [], cut [], failures [], six launches exit 0, six KPIs sampled (15, 15, 9, 9, 24, 9). `kpi.md`: both `perf-kpi` KPIs sampled (42, 27), 3 launches. CR-685 is not in the base, so no rerun is due.
Idle machine: `gates/load.log` ranges 13 % to 90 % (campaign's own work included); 2m-2, chunks-1, chunks-3 noisy, `2m` KPIs marked noisy. Load can only lengthen the run, so the 45 minute result holds; the absolute figures are upper values. Disclosed under Known gaps.

C7: proven from records. `campaign-report.json`, `live`: `chunks` 131.2 / 159 ms, 24 samples; `2m` 264.2 / 440.8 ms, 24 samples. `pre687-report.json`: sha 87315de3 (parent of 44bab38a, "keep typing fast in very large documents", `git log -2 44bab38a`), dirty true (overlay), one launch, noisy, `chunks` 839.3 / 861.1 ms, 8 samples, same document SHA-256 23841ba220d12706. `pre687-times.log`: 06:12:34 to 06:14:27 exit 0. The description's table, times and noisy counts match.

C8: proven. CONTRIBUTING.md "Performance campaign" describes the document, its reason, the default run and both argument defaults; its cache sentence matches `boundedCache.ts` (entries of the last render stay). `just check`: `gates/check.log` ends "check: passed" (unit, security included); SHA from the Driver's note "before first push at defc8a0: just check: pass". `gh pr checks 839` here: every run job passes (static, static-unit, static-windows, static-windows-unit, security, embed, viewer-graph, visual 1 to 4, equality 1 to 4, checks, report); heavy and release jobs skipped on a PR.

C9: does not apply: `campaign-report.json` of the three-launch run (judged at defc8a0) shows six launches finished within 45 minutes, so the document joined.

C10: does not apply: `AFTER_KPIS` takes the common `--launches` default of 3 (diff of `perfCampaign.ts` at defc8a0; test names chunks-1 to chunks-3), so there is no one-launch default.

## Images

None captured, none carried by the PR.
