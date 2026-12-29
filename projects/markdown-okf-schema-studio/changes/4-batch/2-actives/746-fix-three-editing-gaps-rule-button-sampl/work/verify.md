# CR-746 verification

Result: NOT VERIFIED
Head: 5bf0c573e837b54b7538856766a397d5b301ac30

Failed:

- C1: with a table, an admonition or a figure above the rule, at 100 % zoom, a click 10 px above the line still deletes (or moves) the block above. See "C1".

Everything else below is VERIFIED. No claim is UNVERIFIED.

## Setup

- Judged SHA of every claim: `5bf0c573e837b54b7538856766a397d5b301ac30`. Base: `b9c26872f3c5769c9713745421b7d707ed8181c9`, in a detached worktree `out/vb`, removed at the end. `git status --porcelain` was empty at the end.
- Compile: `node node_modules/typescript/bin/tsc -p .` passed at head and base.
- I ran five test files at head because the CR adds or changes what they cover: `STUDIO_REQUIRE_CHROMIUM=1 node scripts/node-test.mjs <suite> out/test/<file>.test.js`, one at a time. Logs: `verifier/head-<file>.log`, `verifier/base-<file>.log` (base = base sources with the head's test files).
- I did not run `just check`, the gate or CI.
- Probes: `verifier/probe*.cjs` and their logs, run with `node --import ./scripts/register-myst-patches.mjs`. Before and after: `verifier/evidence/before-after.md`.

## Claims

C1: FAILED (5bf0c57). The claim holds for a paragraph, list, code block, heading or labelled rule above the rule, and fails for a table, an admonition or a figure.

- Holds: `blockEditorInChromium` head: pass 13, fail 0, skipped 0. Base: pass 11, fail 2 ("rule 0 at 100 %: up ends 5.546875 px into the rule" and "a click at the x of left edge").
- Fails: `probe2.cjs`, `probe3.cjs`, `probe4.cjs` (built page, Chromium, 14 px, 100 %, real `page.mouse.click` at box centre - 10 px, x of each button):
  - `probe3-head.log`, `table above @100`: `under=BUTTON.Delete block -> previewBlocksDelete@11`. Same for `admonition above @100`, `figure above @100` and a table before the last rule of a page.
  - Move up and Move down give `previewBlockMove@11` in the same cases.
  - `probe-head.log`, "other rules": rule 3 (after a table) and rule 4 (after `:::{note}`): `remove=previewBlocksDelete`, `up/down=previewBlockMove`.
- Cause: `height: 0.8em` shortens the button box only. The buttons have no padding and `overflow: visible`, so the line box of the glyph overflows and takes the pointer. `probe2-head.log`, table above at 100 %: box ends 0.00 px, glyph box ends 2.67 px below the top of the rule's zone, pointer taken down to 2.30 px (admonition, figure: 2.55 px). The click is at 2.50 px.
- Where it passes, the buttons still take the pointer inside the zone: 0.55 px (paragraph, list, quote), up to 2.05 px (card at 100 %, most blocks at 70 %).
- So the spec's "A click there opens the rule's editor" and EDIT-134 S1 as this CR writes it ("anywhere across the column, its left edge included") are not met.
- Why the tests pass: they check the bottom of the button box, not what takes the pointer, and click only the first rule, which is under a paragraph.
- Hint, not a fix I made: in a stylesheet added to the probe's page only, `overflow: hidden` on these buttons made table, admonition, figure and paragraph post `previewEditOpen` (`probe6.cjs`, `probe6-head.log`). Check that the `×` stays whole if it is used.

C2: VERIFIED (5bf0c57), as worded (the button box). `probe-head.log`, "cr-tests body": with a paragraph, list, code block and heading above, the Delete block box ends 0.00 px at 70 %, 2.00 to 3.41 px above the rule's box at 100 % and 16.00 to 18.81 px above at 200 % (the largest, `MAX_VIEW_ZOOM`). The head Chromium test asserts the same. See C1 for the glyph that overflows the box.

C3: VERIFIED (5bf0c57). Head Chromium test passes: a click on the centre of Delete block posts only `previewBlocksDelete` with the line of the block above, and `|remove.left - down.right| < 0.5`. In front of a paragraph the four boxes are identical at base and head: `probe-base.log` and `probe-head.log`, "bar in front of a paragraph" (Delete block `x=32.75 y=-10.08 w=17.63 h=17.63`).

C4: VERIFIED (5bf0c57). "a horizontal rule takes a click 10 px off its line and keeps the spacing of a bare rule" passes in `head-blockEditorInChromium.log`; the diff of that file only adds tests after it.

C5: VERIFIED (5bf0c57). `sampleInsertion` head: 17 pass, 0 fail; base: 4 pass, 13 fail. `probe.cjs`, caret at `one t|wo`, per action: paragraph whole, sample after it, same words selected = true for all 17 actions at head, false for all 17 at base. Collapsible source: before `one t`, block, `wo`; after `one two`, block.

C6: VERIFIED (5bf0c57). `sampleInsertion.test.ts` covers, for `mermaid` and `math` (one per helper): several lines, a block directly after (list, fence, quote, heading), end of paragraph, blank line, empty text, before the first character, after a heading. `probe8.cjs` added: a table, ordered list, directive or rule directly after (sample between, base splits); a table action inside a table goes after it, same at base and head.

C7: VERIFIED (5bf0c57). `editActions` head: 187 pass, 0 fail. The diff of `editActions.test.ts` changes table assertions only, and no test of an action that wraps a selection. One selection test did change: TABLE-015 S5, "a table keeps a selection and goes after its paragraph" (was split after the selection). A table does not wrap, and `02-answers.md` Q3 decides this; the pull request should say so.

C8: VERIFIED (5bf0c57). `slashMenu` head: 54 pass, 0 fail; base: 53 pass, 1 fail ("... goes after it, in one replacement"). On the built page (`probe7.cjs`), `/mermaid` and `/collapsible` typed at `one |two`: head gives `one two` then the sample, base gives `one `, the sample, `two`; one native undo gives back the typed text at both. `/table` only removes its query on Enter at both (not used as proof).

C9: VERIFIED (5bf0c57). `git diff b9c26872f 5bf0c57 -- src/page/features/editorChrome.ts` removes the `state.activeBlockEdit.target === figure` block and nothing else in `openFigureEditor`. `runtimePaletteActions` head: 61 pass, 0 fail, including "T32: while the editor of a figure is open its Edit figure button is hidden"; the test file is not in the diff.

C10: VERIFIED (5bf0c57). Captures of the two scenarios `block-editing/v60...light-900` and `v61...dark-900` at head (2 passed) and base (2 passed). I opened the four images and the enlarged crop: the `×` is whole and readable, light and dark. Seen, not a failure of the claim: in front of the rule the two arrows and Delete block are now flat ovals, the arrows reach the edge of theirs, and `+` stays round, so the bar is not even.

C11: VERIFIED (5bf0c57). Handoff note: "before first push at 5bf0c57: just check: pass" (`$CHANTIER handoff CR-746`; not rerun). `gh pr checks 901`, head `5bf0c573e...`: every job that ran passed (checks, static, static-unit, static-windows, static-windows-unit, security, embed, viewer-graph, equality 1-4, visual 1-4, visual-scope, report); the real VS Code jobs are skipped on a pull request.

## Images looked at

`verifier/evidence/c10-before-b9c2687-rule-bar-{light,dark}.png`, `c10-after-5bf0c57-rule-bar-{light,dark}.png`, `c10-crop-b9c2687-5bf0c57-bars.png`, and the CR's `evidence/c10-after-rule-bar-{light,dark}.png`: page content and toolbar only, no login name, home folder or path.
