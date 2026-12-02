# CR-527 verification (restack: conflict resolved)

Head: 7140d14f03e9f7b2216ff4234247d6697e4d29d1

Move judged: old head d5c211ce65ccb68104b84e52927bfa7227319328 (VERIFIED; that judgment is kept whole as `verifier/verify-d5c211c.md`), rebased onto
abd7bc9c (conflicts in CHANGELOG.md and requirements/tiers/log.md, resolved) then onto 35b1e0dd (clean, dependabot bump). Old base 0e7bcf5f, new base
`origin/main` 35b1e0dd3c4a136495cec6eb0935a23221d15df1 (`git merge-base HEAD origin/main` gives that SHA). `git status --short` was empty after every command below.

## The move (judged at 7140d14)

M1. The CR's patch is unchanged except the two files whose conflict was resolved. 7140d14.
Command: `git range-diff 0e7bcf5f..d5c211ce 35b1e0dd..HEAD`: commit 1 `=`, commit 3 `=`, commit 2 `!` (only the hunk context of CHANGELOG.md and requirements/tiers/log.md differs).
Command: `git diff 0e7bcf5f d5c211ce -- . ':!CHANGELOG.md' ':!requirements/tiers/log.md' | git patch-id --stable` gives `2ab52d469f46ee104ec8a51ba8c8c895eefbd289`; `git diff 35b1e0dd HEAD -- . ':!CHANGELOG.md' ':!requirements/tiers/log.md' | git patch-id --stable` gives the same `2ab52d469f46ee104ec8a51ba8c8c895eefbd289`. The CR's whole patch outside those two files is the one judged, including the glossary, package.json and the lock, which main also touched.
Command: `git diff 35b1e0dd HEAD -- CHANGELOG.md requirements/tiers/log.md` shows the CR's additions only: the 4-line "An Excalidraw drawing is drawn natively ... (CR-527 diagrams-native, PR #561, issue #557)" bullet after the CR-531 bullet and before the CR-526 one, and the "A common diagram renderer and Excalidraw drawn natively (CR-527)" section of the log after the CR-531 section and before the CR-526 one; nothing of main's or of CR-526 lost.
PASS.

M2. What the base brought does not touch what the proof runs. 7140d14.
Command: `git diff --name-only 0e7bcf5f 35b1e0dd` (27 files): the glossary and okfreq skill under `.agents/`, CONTRIBUTING.md, docs/how-we-*, images/, project.guidelines.md, three CORE SwRS and their index, `test/build/checkMarkers.test.ts`, `test/site/*`, package.json (one file added to `test:viewer-graph`), package-lock.json (cross-spawn 7.0.6 to 7.1.2, a dev dependency). No file of `src/`, `test/core`, `test/page`, `test/visual`, `skills/`, `sphinx/` or `scripts/`. The five files both sides touched (glossary, CHANGELOG.md, package-lock.json, package.json, requirements/tiers/log.md) merged with the patch-id above unchanged.
So the renderer, the page and the Excalidraw drawer source are the ones judged. The claims that run them are carried (below); the ones the base could touch (build output, unit run, requirements, gates, CI) are judged again.
PASS.

## Claims judged again at 7140d14f03e9f7b2216ff4234247d6697e4d29d1

AC12. bundle. 7140d14.
Command: `fnm exec -- npm.cmd run bundle` (exit 0, `verifier/evidence/bundle-7140d14.log`) on the `out/` the preflight compiled; `ls -l out/bundle/excalidrawPreview.js out/bundle/excalidraw/LICENSE`: 1653346 bytes (as at d5c211ce and in the PR body) and 11179 bytes.
Command: `node scripts/node-test.mjs ac out/test/core/render/excalidrawForms.test.js out/test/core/render/diagramFigures.test.js out/test/core/render/diagramFiles.test.js out/test/core/render/diagramKinds.test.js out/test/page/excalidrawCsp.test.js out/test/page/excalidrawPage.test.js out/test/page/excalidrawExport.test.js out/test/page/excalidrawClick.test.js out/test/page/diagramFileClick.test.js out/test/build/bundleSplit.test.js` (exit 0, `verifier/evidence/ac-targeted-7140d14.log`): `ℹ tests 80 ℹ pass 80 ℹ fail 0 ℹ skipped 0`, with "the Excalidraw drawer is one classic script within its size budget without Mermaid, locales or the font subsetter".
PASS.

AC5 and AC6 on the rebuilt bundle. 7140d14.
Same run, Chromium with the built bundle: "an Excalidraw fence and file are drawn under the page's policy with nothing fetched and no worker or WebAssembly" (AC5) and "the bundled fonts apply inside the data: SVG image: the same scene without its font rules looks different" (AC6) pass.
PASS.

AC1, AC2, AC3, AC4, AC8, AC9, AC10, AC11 (page tests), AC14, re-run in the same 80 tests. 7140d14.
`excalidrawForms`, `diagramFigures`, `diagramFiles`, `diagramKinds` (forms, links, options, refusals, kinds registry), `excalidrawPage` (error, unavailable, theme), `excalidrawExport` (HTML export), `excalidrawClick` and `diagramFileClick` (clicks) all pass in `ac-targeted-7140d14.log`; the rest of their lists is in the full unit run (AC13).
PASS (the real-window click scenario stays out of scope, as before).

AC13. no regression. 7140d14.
Source: the stack-driver's `just preflight` at this head, `work/preflight-7140d14.log` (its first line is `rm -rf out .artifacts`, the clean of the target; the head is in the file name and `git rev-parse HEAD` gave 7140d14f03e9f7b2216ff4234247d6697e4d29d1 at the time), last line `exit 0`. It shows `ℹ tests 5713 ℹ pass 5705 ℹ fail 0 ℹ skipped 8` (5698 before, plus 15 tests main brought in `test/site`), `check-boundaries: passed (430 modules)`, `check-limits: passed (1446 files, 0 on the size baseline)`, `check-settings: passed (21 settings)`, `check-no-merge-commits: passed (3 commits since origin/main, no merge commit)`, the Sphinx contract `4 passed`, `ci-static: passed`, and `preflight: visual, viewer-graph, integration, acceptance, report and gallery stages skipped on Windows; CI runs them`.
No test of the CR was edited by the move (M1), so no assertion was removed or weakened: the d5c211ce reading of `git diff origin/main..HEAD -- test/` holds (carried from d5c211c: the patch-id is identical).
PASS.

AC15. requirements. 7140d14.
Command: `uv run --no-sync --group requirements okfreq validate requirements --check-links --project-root .` exit 0, `1241 requirements, 0 errors, 26 warnings` (`verifier/evidence/okfreq-validate-7140d14.log`, the home folder scrubbed from its paths); `grep -c DIAG` of it = 0 (the 26 warnings are the old BLOCK, GFM and PALETTE broken-link notes, as at d5c211c).
The preflight log shows `0 indexes would change`, `0 requirement OKF projections would change` and the `update-coverage requirements --check` stage passing: the CORE-069, CORE-082 and CORE-086 changes of main sit beside DIAG-128..137 with no coverage or index diff.
PASS.

AC17. gates and CI. 7140d14.
`just preflight` (static stage, Windows): exit 0, see AC13. Command: `gh run view 46772945190 --json headSha,conclusion,status`: `headSha 7140d14f03e9f7b2216ff4234247d6697e4d29d1`, `conclusion success`, `status completed`. `gh pr checks 561`: checks, report, static, static-windows, viewer-graph, visual, visual-2 pass; integration, acceptance, stress, gallery, perf-547, release-check, toc-loop skipping (heavy jobs, project rule). The heavy run 46762232666 was at d5c211c; there is none at this head: UNVERIFIED here, the Driver's (`heavy=true` if wanted).
`gh pr view 561 --json headRefOid,isDraft,state,baseRefName,mergeable`: head 7140d14f03e9f7b2216ff4234247d6697e4d29d1, draft, OPEN, base main, MERGEABLE; `git rev-parse origin/main` = 35b1e0dd, the head's base.
PASS for what is mine; heavy CI at this head UNVERIFIED (Driver).

## Claims carried

AC2, AC3, AC4, AC7, AC8 (visual part), AC9, AC10, AC14, AC16 and the screenshots v23 to v26: carried from d5c211c: the CR's patch outside CHANGELOG.md and the requirements log is patch-id identical (M1) and the base changed no file these claims run (M2). Their text and evidence are in `verifier/verify-d5c211c.md` and the `verifier/evidence/` folder; the four screenshots were opened then and nothing is recaptured now, so no new image to check. The probes of the figure markup (`evidence/render-sample.html.txt`) are carried the same way; their test names re-ran green above.

## PR description

`gh pr view 561` at this head: the body still names d5c211c, the count 5698, the old preflight log and the heavy run 46762232666 (`Local gates at d5c211c`, `Verified at d5c211c`, `CI green at d5c211c`). The size 1,653,346 bytes still holds (AC12). It is the record of the previous head, not a claim I can confirm at 7140d14: the Driver refreshes those three lines to 7140d14 (5713 tests, `work/preflight-7140d14.log`, run 46772945190) in the description pass. Not a failure of the CR.

## Not covered, stated

- Real VS Code window click scenario and heavy CI at this head: not run by me (Driver).
- The full visual campaign and a new capture of v23 to v26: not run; CI `visual` and `visual-2` pass at the head (run 46772945190).
- The Minors listed as Known gaps in the PR are declared and non-blocking by the specification's acceptance table (carried).

VERIFIED
