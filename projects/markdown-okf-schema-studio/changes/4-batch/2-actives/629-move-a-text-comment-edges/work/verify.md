# Verify CR-629 (PR 744)
Result: VERIFIED, with one UNVERIFIED claim (row 14, real VS Code window).
Head: 62b5e6644d639d22369927c7596e116002f80269
UNVERIFIED: Row 14 real-window scenario (`scenarioCommentRetarget` sibling in `test/integration/realInput/codeRetarget.ts`): needs the heavy CI (`gh workflow run ci.yml --ref <branch> -f heavy=true`), skipped in the PR run (integration, acceptance, perf, stress SKIPPED). Not run locally. Row 17 heavy jobs: same reason.
open: row 14 and the heavy run of row 17 (long gate, the steering session's)
Wording: none (the PR description was not given to this pass).

All claims judged at 62b5e6644d639d22369927c7596e116002f80269 (worktree head, `git rev-parse HEAD`).

## Forge checks (row 17, unit and static)
`gh pr checks`/rollup at 62b5e66: static, static-windows, security, embed, viewer-graph, visual, visual-2, visual-3, visual-4, visual-scope, checks, report all SUCCESS; integration, acceptance, perf, stress, release SKIPPED (PR run). `gh run list`: run 50318007806, pull_request, 62b5e66, success. Unit step cited from CI (local unit hangs in host-web, a local limit), not run here.

## Targeted tests run locally (npm run compile, npm run bundle:web-host, then node scripts/node-test.mjs)
Command: `node scripts/node-test.mjs t out/test/core/comments/inFileTextMove.test.js out/test/session/textRetargetComments.test.js out/test/session/retargetComments.test.js out/test/session/modeGate.test.js out/test/session/threadChangeSession.test.js out/test/core/protocol/pageToHost.test.js out/test/page/textGripsInChromium.test.js out/test/page/textGripDragInChromium.test.js out/test/page/threadChangeInChromium.test.js ...`
Output: `tests 223, pass 223, fail 0, cancelled 0, skipped 0`, at 62b5e66.
- Row 1, 2, 3 (grips show on hover/popover/focus, not when hidden; read-only from the start and on mode change; which threads: paragraph, heading, cell, list, quote, note, image-with-text, and non-grip cases): `textGripsInChromium.test.ts`, `textGripDragInChromium.test.ts` (read-only tests at lines 285 and 320), real Chromium, pass.
- Row 4 (limits, both edges, no swap, zero-width/image, whole image): drag tests lines 57-107, pass.
- Row 5 (one message on release, none during drag, Escape, release at start): line 125, pass.
- Row 6 (refusal table rows, 15 s timeout): lines 181, 230, pass.
- Row 7, 8, 9, 10 (planner moves, no-change no-write, refusal rows): `inFileTextMove.test.ts` (15 cases), `textRetargetComments.test.ts` (posts `text`, one undo step, ok with no write, refusal table), `retargetComments.test.ts` (changed two rows), pass.
- Row 11, 12 (0 renders for moved start and end, paragraph, heading, cell, own-line markers, with and without conf.py: 8 `CR 629:` cases, all pass; in place equals full render in Chromium: `threadChangeInChromium.test.ts`, pass).
- Row 13 protocol and mode gate: `pageToHost.test.ts`, `modeGate.test.ts`, pass.
The web host equality file `editEqualityInChromium` was not in the run (CR-614 file); CI static/visual cover it as the forge list shows.

## Real flow in the browser: grips and look (row 15)
Command: `npm run visual:render`, then `uv run --no-sync --group docs python test/visual/capture.py --scenario review-annotations/v49-text-grips-paragraph-light-900 ... v50 ... v51 ... v52` -> `{"status": "passed", "scenario_count": 4}`; each scenario asserts two grips (start, end) at the two ends of the highlight, the highlight text, no marker text on the page.
Images (work/verifier/evidence/), each opened once:
- v49-text-grips-paragraph-light-900.png: two blue grips at the two ends of the highlighted words, popover open. No username, no home folder: pass.
- v50-text-grips-paragraph-dark-900.png: same in dark theme, readable contrast. Pass.
- v51-text-grips-cell-light-900.png: grips at the ends of the highlight in the "Owner" cell. Pass.
- v52-text-grips-cell-dark-900.png: same, dark. Pass.
Observation (not a fault): a grip is drawn over the first and the last glyph of the highlight (seen as "ists every breaking change" and "on-cal"), as the code grips are drawn; the text itself is unchanged (asserted by the scenarios).
The existing reference images were not touched: `git diff --stat origin/main...HEAD` lists no png under test/visual.

## Documents (row 16)
`CHANGELOG.md` line 6 holds the `feat:` line under Unreleased; the diff stat lists `docs/user/review-comments.md`, the glossary and requirements changes (SwRS REVIEW-082, -083 new).

## Background tasks
None started.
