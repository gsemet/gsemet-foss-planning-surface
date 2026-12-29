# CR-746 verification

Result: VERIFIED
Head: 112aa57ab34f50ba6ab80053124a9bb243a9e91c

open: none

The C1 failure of the pass at 5bf0c57 is fixed. Images to attach: see "Images".

## Setup

- Re-proved at `112aa57ab34f50ba6ab80053124a9bb243a9e91c`. Base: `fa2bc1ad7b5e923bad5e2a89faa6e22fef3cc4f5` (origin/main), in a detached worktree `out/vb`, removed at the end. `git status --porcelain` was empty at the end.
- Delta since 5bf0c57: commit 112aa57a (`editModeStyles.ts`, `blockEditorInChromium.test.ts`, a verification note of EDIT-134, one blank line in `log.md`) and two rebases. `git diff --stat 5bf0c573e 112aa57ab` over the CR's source and test files lists only those two code files and `test/site/e2eGroups.test.ts` (counts moved by the base). No sample insertion, figure editor or slash menu file of the CR changed.
- Compile: `node node_modules/typescript/bin/tsc -p .` passed at head and base.
- Targeted tests, one at a time (`node scripts/node-test.mjs unit out/test/<file>.test.js`): `blockEditorInChromium` (the CR changes what it covers) at head and base, `sampleInsertion` and `editActions` at head. I did not run `just check`, the gate or CI.
- Probes: `verifier/probe9.cjs`, `probe10.cjs`, `probe.cjs`, each run with `node --import ./scripts/register-myst-patches.mjs`; logs beside them.

## Claims

C1: VERIFIED (112aa57). `probe9.cjs <root> 70|100|200` (`probe9-head-{70,100,200}.log`, "failures 0" each): built page, a fresh page per click, real `page.mouse.click`, pointer first resting on the button above. Under a paragraph, table, admonition, figure and card, at the left edge and at the x of up, down and Delete block, both 10 px above the line and 0.5 px below the top of the rule's zone post only `previewEditOpen` for the rule's line. Fails on the base: `base2-blockEditorInChromium.log` (base sources, head test) gives "a click at the x of left edge", and `probe-base-fa2bc1a.log` posts `previewBlocksDelete` and `previewBlockMove`. Head `head2-blockEditorInChromium.log`: 13 pass, 0 fail, 0 skipped, including the new `elementFromPoint` sweep over ten kinds of block.

C2: VERIFIED (112aa57). `probe-head-112aa57.log`, "cr-tests body" (paragraph, list, code, heading above): all three button boxes end at the top of the rule's box at 70 %, 2.00 to 3.41 px above it at 100 %, 16.00 to 18.81 px above at 200 % (`MAX_VIEW_ZOOM`). `probe9` logs: no button bottom below the rule top under the five kinds. The head test asserts it (pass); on the base it fails with "up ends 5.546875 px into the rule".

C3: VERIFIED (112aa57). `probe9` logs, at 70, 100 and 200 %, five kinds: a real click on the centre of Delete block posts only `previewBlocksDelete` for line 11, the block above; up and down centres post `previewBlockMove`; `remove.left - down.right` is 0.00 to 0.02 px. In front of a paragraph the four boxes are identical at base and head (`probe-base-fa2bc1a.log`, `probe-head-112aa57.log`: Delete block `x=32.75 y=-10.08 w=17.63 h=17.63`).

C4: VERIFIED (112aa57). "a horizontal rule takes a click 10 px off its line and keeps the spacing of a bare rule" passes in `head2-blockEditorInChromium.log`; the CR's diff of that file against fa2bc1a removes only a type import line, no assertion.

C5: VERIFIED (carried from 5bf0c57: the sample insertion code is unchanged). Rerun at 112aa57: `sampleInsertion` 17 pass, 0 fail (`head2-sampleInsertion.log`); `probe-head-112aa57.log` gives "paragraph whole, sample after it, same words selected = true" for every action at `one t|wo`. Base failure: from the 5bf0c57 pass (4 pass, 13 fail).

C6: VERIFIED (carried from 5bf0c57: code and `sampleInsertion.test.ts` unchanged; the 17 tests pass again at 112aa57).

C7: VERIFIED (carried from 5bf0c57: code and `editActions.test.ts` unchanged). Rerun at 112aa57: `editActions` 187 pass, 0 fail (`head2-editActions.log`). Still to say in the pull request: TABLE-015 S5, a table no longer splits after a selection and goes after its paragraph (`02-answers.md` Q3, as the earlier pass noted).

C8: VERIFIED (carried from 5bf0c57: slash menu and sample insertion code and `slashMenu.test.ts` unchanged by the delta; CI `static-unit` passes at 112aa57).

C9: VERIFIED (carried from 5bf0c57: `editorChrome.ts` and `runtimePaletteActions.test.ts` unchanged by the delta).

C10: VERIFIED (112aa57). New captures of `block-editing/v60...light-900` and `v61...dark-900` at head and base (2 passed each). The `×` and both arrows are whole, light and dark. `probe10.cjs` (`probe10-head.log`): the bar with the CR's clip against the same bar with `overflow: visible`, at 70, 100 and 200 % and device scale 1, 1.5 and 2: no differing pixel, except one faint pixel (delta 14 of 255) at scale 1, 70 and 100 %. Control: `overflow: hidden` differs by up to 245, so the comparison sees a cut. Seen, not a failure: the three shortened buttons are flat ovals beside a round `+`, and at 70 and 100 % the arrows fill most of their height.

C11: VERIFIED (112aa57). Handoff note: "before first push at 112aa57: just check: pass" (`$CHANTIER handoff CR-746`; not rerun). `gh pr checks 901` at head `112aa57ab...`: every job that ran passed (checks, static, static-unit, static-windows, static-windows-unit, security, embed, viewer-graph, equality 1-4, visual 1-4, visual-scope, report); the real VS Code jobs are skipped on a pull request.

## Note, not a claim

An engine without `overflow-clip-margin` (the embedded Studio in such a browser) would cut inside the border, as `work/coder/r4.md` says; only Chromium was run.

## Images

To attach, in `work/verifier/evidence/` (captions in `before-after.md` there):

- `c10-before-fa2bc1a-rule-bar-light.png`: "Before (fa2bc1a; after is 112aa57), light theme: round buttons above a horizontal rule"
- `c10-after-112aa57-rule-bar-light.png`: "After (112aa57; before is fa2bc1a), light theme: the move and Delete block buttons are shorter in front of the rule"
- `c10-before-fa2bc1a-rule-bar-dark.png`: "Before (fa2bc1a; after is 112aa57), dark theme: round buttons above a horizontal rule"
- `c10-after-112aa57-rule-bar-dark.png`: "After (112aa57; before is fa2bc1a), dark theme: the move and Delete block buttons are shorter in front of the rule"
- `c10-crop-fa2bc1a-112aa57-bars.png`: "The bars enlarged: fa2bc1a (left), 112aa57 (right); light theme (top), dark theme (bottom)"

Looked at, all five and the CR's `evidence/c10-after-rule-bar-{light,dark}.png`: page content and toolbar only, no login name, home folder or path.
