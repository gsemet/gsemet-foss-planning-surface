# CR-708 verification

Result: VERIFIED
Head: 5d1c302a773151fa5e1eb1217511cc417ce9c7ec
open: none

Base 1b846272 (origin/main, merge base). PR 850, same head (`git ls-remote`, `git rev-parse HEAD`), tree clean.
C1 to C17 are below. Amendments of the prompt applied to C3, C4, C6, C14, C15 and C16.

## Claims

Every claim is judged at 5d1c302. `W` is the worktree, `CR` the CR folder. My logs and scripts are in `CR/work/verifier/`, CI logs and artifacts in `CR/work/scratch/`.
Run here under the card's exception (the CR adds these checks): `test:walks`, and single tests under temporary breaks. No suite, gate or lint.
PR-text items of C4, C5, C6, C11, C13 and C17 are not judged (a full pass never judges the description).

C1 VERIFIED (5d1c302). `node CR/work/verifier/count.mjs 1b846272 5d1c302a` (count.log):
- base: `preview StRS 18, paths 28, tested 2, accepted 1`; `all scopes: paths 184, without Tested by 137, without Accepted by 124`
- head: `paths 28, tested 28, accepted 28`; `without Tested by 111, without Accepted by 97` (26 and 27 fewer)

C2 VERIFIED (5d1c302). `just requirements-chunks` in W (exit 0, chunks.log), then `python -I CR/work/verifier/site.py W/out/requirements-chunks/preview`:
- `pages 18, paths 28, with a file under Tested by 28, with a file under Accepted by 28`
- "Tested by" is `test/walks/preview.test.ts` on 27 paths and `test/visual/scenarioDefinitions2.ts` on 014 S2.

C3 VERIFIED (5d1c302).
- Windows: `env STUDIO_REQUIRE_CHROMIUM=1 npm run test:walks` after compile and both bundles (walks.log): `tests 57, pass 57, fail 0, skipped 0`; 27 `walk PREVIEW-` passed.
- Linux: `gh run view --job 161482004291 --log` (visual-3, PR run 52219489670): `tests 57, pass 57, fail 0, skipped 0`, 27 preview walks. Heavy visual-3 (job 161489376676): 27 too.
- `git grep walks 5d1c302a -- package.json`: only the `test:walks` line; no walk file in `test:breakout`.

C4 VERIFIED (5d1c302), by the sample the prompt asks for. `node CR/work/verifier/breaks.mjs <log>` from W: one break, rebuild, one test, restore (breaks.log, breaks2.log). All nine failed:
- 003 S1 `Timed out ... waiting for Preview is stale`
- 005 S2 `... waiting for a column of 600 px`
- 007 S2 `the new colour is there at once`: `rgb(30, 30, 30)` for `rgb(255, 255, 255)`
- 011 S1 `... after the edit: the section to be hidden`
- 015 S1 `... waiting for Back to be enabled`
- 017 S2 `... River note 2: to be outlined`
- 018 S1 `the folded section is open`
- fix `hostRequests.ts` removed: `htmlExport.test.js`, "a preview closed while the save dialog is open...": `Error: Webview is disposed`
- fix `linkNavigation.ts` removed: `linkNavigation.test.js`, "a click on a link goes no further...": actual `['cancelled']`, expected `['stopped','cancelled']`
- After: `restored and rebuilt`, `git status after: ""`. The other 20 walks' breaks are the coder's table (`CR/evidence/c4-walk-breaks.md`), not re-proved.

C5 VERIFIED (5d1c302).
- `git grep -E 'postMessage|receiveMessage|Hook|activate\(|\.manager|\.sessions?|show(Save|Open)Dialog|show(Warning|Information)Message|executeCommand'` over `preview.test.ts`, `previewWalk.ts` and the four acceptance files: three hits, all real VS Code commands (`focusActiveEditorGroup`, `files.revert` twice).
- Same patterns over the added lines of the three completed tests: no hit.
- `git grep -E 'dispatchEvent|new ...Event\(|stub|scrollIntoView|\.scrollTo\(|\.focus\(\)|\.click\(\)'`: only Playwright locator clicks.
- Acceptance simulated input: `emulateMedia` in `theme-zoom.acceptance.ts` (007 S2) only. Walk inputs are listed in `CR/evidence/c5-simulated-inputs.md`, matching the walks read in `preview.test.ts`.

C6 VERIFIED (5d1c302). `gh run view 52219585823 --attempt 2`: `success`, head 5d1c302a, 31 jobs success, 0 other.
- Attempt 1 failed in `acceptance (lifecycle-sync)` (not a new shard), and so `report` and `checks`.
- Logs: 24 `STEP done: preview-...` (001 to 006, 007 S2, 008 to 011, 013 to 016, 017 S2, 018) and 4 `ci-acceptance: passed`.
- The other three under their suite names: `STEP done: project-features` (002 S1), `passed: real-input/toolbar` (007 S1), `PASS scroll E2E: anchor-choice` (017 S1); 3 `ci-integration: passed`. 27 in all.
- Job times: rendering-core 133 s, layout-width 74 s, theme-zoom 72 s, toolbar-navigation 107 s, trust-security 145 s; limits 5 min job, 4 min test step (`ci.yml`).

C7 VERIFIED (5d1c302). Read both 003 S1 walks: each makes the real failing text, asserts the reason is `Maximum call stack size exceeded`, then that a normal text renders. The walk passed (walks.log, CI Linux); the acceptance logs `STEP done: preview-003-s1-stale (8127 ms)`.

C8 VERIFIED (5d1c302). Read both 007 S2 walks: with `no-preference` the recorder must record the transition; with `reduce` it must record `[]`; the acceptance reads `matchMedia("(prefers-reduced-motion: reduce)")` in the preview frame before the press. Both passed (walks.log; `STEP done: preview-007-s2-reduced-motion (5994 ms)`); the 007 S2 break of C4 fails.

C9 VERIFIED (5d1c302). Artifact `e2e-acceptance-toolbar-navigation-attempt-1` of run 52219585823 holds `acceptance/preview-018-export.html` (250169 bytes). Searched, data URIs decoded: 0 `<script`; the only address is the XML namespace `http://www.w3.org/2000/svg`; the only `src` is a `data:` image; no comment marker or control; no user name, home folder or runner path.

C10 VERIFIED (5d1c302).
- `git diff 1b846272 5d1c302a` of `projectFeatures.test.ts`, `previewWindow.ts`, `scroll-sync-suite.ts`: the earlier assertions are all there, some moved into the marked functions.
- Integration artifacts: `theme-zoom/r01` to `r08` and `toolbar-navigation/r02`, `r03` produced. `theme-zoom/r03` has no PNG: `capture: false` in `captureRegistry.ts` at base and head (assertion-only, its `.json` and `.md` are there).
- Logs `PASS` for the scroll suite scenarios; `lifecycle-sync/r10` to `r15` present.

C11 VERIFIED (5d1c302). count.log: base `77 SwRS, 421 scenarios, with no test marker 92`; head `with no test marker 0`. Spot-checked against their tests: 007 S4, 029 S1 and S2, 072 S1 and S2 (values match the tables), 045 S6.

C12 VERIFIED (5d1c302). Forge checks of PR 850 (`gh pr checks`): `static`, `static-unit`, `static-windows`, `static-windows-unit`, `security` pass.
- `static` job 161481795255: `check: check-markers passed`, `check: requirements-lint passed`, `check: passed`.
- Driver's note: `before first push at 9ddaf84: just check: pass`.
- `git diff --stat ... '*baseline*'`: only `marker-baseline.json`, one entry 5 to 4.
- No long gate: `handoff CR-708` lists none in chantier.yaml or the project's rules (head 5d1c302).

C13 VERIFIED (5d1c302). PR run 52219489670: every job that ran is `pass`. visual-3, the only job running walks (`justfile` line 653): 317 s on the PR run, 328 s on the heavy run, under 540 s (282 s before). Longest preview walk 5.5 s (004 S2).

C14 VERIFIED (5d1c302). `git diff --name-only 1b846272 5d1c302a -- src`: `mystNormalize.ts`, `linkNavigation.ts`, `hostRequests.ts`, the three the amendment allows. count.log: `StRS with acceptance_exemption: true: 0`.

C15 VERIFIED (5d1c302). `git diff --numstat ... requirements/tiers/strs`: only `StRS-MDOKFSTUDIO-PREVIEW-003.md` (5 and 5): the four places of section 6 and one generated link.
- site.py: the built page shows the new step 1 line, step 2 and diagram text; every old phrase counts 0.
- The sentence under the diagram is not rendered on that page (`What the writer sees`: 0); it is corrected in the source, line 71.

C16 VERIFIED (5d1c302). `git diff` of `SwRS-MDOKFSTUDIO-PREVIEW-008.md`: title (frontmatter, heading), description and statement as section 6; no scenario line changed.
- `git grep 'lists its diagnostics' 5d1c302a`: only `requirements/id-mapping-2026-12.md:27`.
- CI `check/requirements-lint.log` (heavy run artifact `reports-static-attempt-1`): wording `751 requirements checked, 2 warnings`, EDIT-139 and EDIT-140; none for PREVIEW-008.
- `log.md` has the dated 2026-12-28 entry naming both corrections and their reason.

C17 VERIFIED (5d1c302).
- `preview.test.ts`: `openWindow` for 001 S1, 015 S1, 016 S1, 017 S1, 017 S2.
- `git grep -i 'cursor|selection|visibleTextEditors|revealRange' -- test/walks/bench.ts`: no hit; its `typeInEditor` (at base) and new `deleteTyped` are document edits.
- Window diff: `undo(file)` and `enableApplyEdit()`, each naming its real-window test.
- `git diff --numstat -- test/host test/walks`: `openPreviews.test.ts` 105 added, 0 removed; no earlier walk file changed. CR-703 walks passed (C3); `static-unit` and `static-windows-unit` pass.

## Look

PR 850 carries no image (body searched for image syntax and links: none). I captured none. CI captures stay in `scratch/`; none copied.

## Background tasks

None started.
