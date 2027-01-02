# CR-771 verification, pass 2: VERIFIED

Head: 89543675f95741aad63e1da1fb3511e0d07f4ff5

- open: none (C7, the pass 1 failure, is proved). Not judged in a full pass: the PR description part of C8.

## Method

- Judged head 89543675f (worktree clean, equal to PR 943 `headRefOid`), base 09acf15cf. Pass 1 (`verifier/verify-pass1.md`) judged 3d33fd5.
- Delta: `git range-diff`: commit 1 differs only by CHANGELOG and log context from the CR-768 rebase; commit 2 (89543675f) is the toolbar fix (`diagramTooltip.ts`, `diagramSetTarget.ts` exports one constant, `diagramStyles.ts` z-index 1050 to 1101, EDIT-142 S10/S11, one page test).
- `git diff 7f70039b0 09acf15cf -- src` touches only `src/host-vscode/testHooks.ts` and `src/session/`: no page or style code.
- Own runs at this head after `npm run compile && npm run bundle`: `node verifier/probe.cjs <worktree> after scratch/p2/evidence` and `node verifier/toolbar.cjs <worktree>`. No detached worktree made in this pass.
- CI: heavy run 53237920329 (head_sha 89543675f) completed, success, no job failed; PR run 53237882220 (same SHA) success.

## Claims

C1 PROVED at 89543675f. PR run job `visual` 164866110830: 254 tests, 254 pass, 0 skipped, `CR 771 C1 C2 C3` passes. Probe, light and dark: `click: comment 1 edit 1 "Comment\nEdit\nDouble-click to edit"`. The `.mmd` part: carried from 3d33fd5: code unchanged, same tests in that run.

C2 PROVED at 89543675f. Same `CR 771 C1 C2 C3` and `CR 765 C10` pass; job `embed` 164866049802: 34 tests, 33 pass, 1 skipped, 0 fail. Probe: `comments hidden: tooltip 0 edit 0`, `double-click field 1`.

C3 PROVED at 89543675f. Job 164866110830: `CR 771 C3: ... at each of its edges` and `CR 771 C3: the floating toolbar covers no button of the tooltip, and the field stands over it` pass (the second with Set target too).
Toolbar, EDIT-142 S10 and S11, own probe (`toolbar.cjs`): toolbar x 812-946, y 12-146; a box at (831,176) under it; Comment (832-906, y 196-221) and Edit (910-952) are placed below the box, each hit by `elementFromPoint`. Field scrolled into the toolbar's rows (y 117-136, toolbar bottom 146): still hit, so it is over the toolbar.
Limit stated in S10: in a window with no clear place, the tooltip stays under the toolbar (not probed).

C4 PROVED at 89543675f. `CR 771 C4: the field takes the place, the font and the colour ...` and `... 11 CSS pixels` pass in job 164866110830.

C5 PROVED at 89543675f. `CR 771 C5 C6`, `C5: where Mermaid does not wrap`, `C5: the open field stays on its label through a zoom` pass in job 164866110830.

C6 PROVED at 89543675f. Probe outcomes at this head are identical (`cmp`) to the outcomes of the base before the CR (`verifier/outcomes-before.json`, base 7f70039, same page code as 09acf15cf). Paste and composition cases as in pass 1. Job 164866110830: 0 fail.

C7 PROVED at 89543675f. Heavy run 53237920329, job `integration (2)` 164866181034: `passed: real-input/diagram-text-edit (8960 ms)`, the scenario that failed at its Edit step in pass 1. `integration (1)`, `integration (3)`, both `stress`, `perf` and every acceptance job: success. Probe replica of the steps: `field 1 focused true`.

C8 PROVED for the scenarios at 89543675f: visual jobs pass in the PR run (`visual-2` 12/12, `visual-3` 178 pass 1 skipped, `visual-4` 32/32) and in the heavy run; `test/visual/diagramPickScenarios.ts` is unchanged by commit 2. PR description pictures: not judged in a full pass.

C9 PROVED at 89543675f. `gates/resolver-check-89543675f.txt`: `check: passed` (unit, security, check-secrets among the steps); CI `static`, `static-unit`, `static-windows`, `static-windows-unit` success (requirements lint is in `ci-static`). Not re-run here (card).

## Pictures for the owner (`verifier/evidence/`)

- before-tooltip-light.png, before-tooltip-dark.png, before-edit-light.png, before-edit-dark.png: carried from 3d33fd5: base 7f70039, equivalent to 09acf15cf for page and style code (see Method).
- after-tooltip-light.png, after-tooltip-dark.png, after-edit-light.png, after-edit-dark.png: retaken at 89543675f, all four byte-identical (`cmp`) to those of pass 1.
- Look: carried from 3d33fd5 (unchanged files): each was opened, cropped to the diagram, neutral sample text, no username or home path.
