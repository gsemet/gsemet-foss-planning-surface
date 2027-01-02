# CR-737 verification, round 3 head

Result: VERIFIED. C1 to C13 and the two added behaviours hold.
Head: a847d01aa4f81b8ac8c434e57024dda4202b48e7
open: none
C13: pictures captured and checked here; their place in the PR description is for the description pass.

## Proofs used (all judged at a847d01)

- **T** (Chromium tests, run here): `npm run compile`, then `STUDIO_REQUIRE_CHROMIUM=1 node --import ./scripts/register-myst-patches.mjs --test --test-concurrency=1 out/test/page/listDirectionInChromium.test.js`: `tests 12, pass 12, fail 0, skipped 0`. (Without the `--import` preload the render fails on a module path: a wrong command of mine, not a result.)
- **U** (run here): `node --test out/test/security/html-policy.test.js`: `tests 36, pass 36, fail 0`.
- **B** (the same test file against base `2308f56`, detached worktree, compiled there): `tests 12, pass 2, fail 10`. The two that pass are the "English lists look the same" and "properties list looks the same" tests, as they should.
- **P** (own probe, not the Coder's test): `verifier/probe.test.cjs` on base and head, through the real renderer, sanitizer, page builder and style sheet, at 900 and 460 px; `node verifier/compare.cjs` on `verifier/probe-out/{before,after}.json`. Marker side read from painted pixels and from the pictures.
- **CI**: `gh pr view 890` at head `a847d01`: static, static-unit, static-windows, static-windows-unit, security, viewer-graph, embed, visual 1 to 4, equality 1 to 4, report, checks: SUCCESS; push-only jobs SKIPPED. Run 52468506201.
- Gate: `before first push at a847d01: just check: pass` (`$CHANTIER handoff CR-737`; log `work/gates/pre-push-just-check.txt`, ends `check: passed`). No long gate is configured.

## Claims

C1: proven (a847d01). P: in the mixed bulleted list every Arabic and Hebrew item is rtl, marker right (was left), item ends at x=750 in a column ending 778 (900 px); T test 1 passes; B: the same test fails on base ("مرحبا بالعالم" direction ltr, ink left).
C2: proven (a847d01). P: "الثاني" shows `.2` on the right (was left), `1.` and `3.` stay left; T test 1 reads the list markers as 1, 2, 3 from the accessibility tree.
C3: proven (a847d01). P: Arabic task box x=755.3 to 768.7, text ends 750.7, column ends 778 (gap 4.6 px); radio 755.6 to 769.6; T test 2: a click on the Arabic box changes only its own line `- [x]` to `- [ ]`, and a refusal note leaves the item rtl.
C4: proven (a847d01). P: Arabic in English ends x=750 like a top-level one; Arabic in Arabic ends x=722 (2em further in); English in Arabic keeps left 178, right limit 722 (4em in, accepted in 02-answers.md); four alternating levels also keep each marker on its side.
C5: proven (a847d01). P, real base build against head: every left-to-right item has `dLeft=0 dTextLeft=0 dTop=0`; the English-only page with a `[TOC]` and every block kind in an item gives a byte-identical picture at 900 and 460 px (`samePicture=true`).
C6: proven (a847d01). P (`after-more-460.png`): two-paragraph item, heading item, bold-first item rtl, marker right; "npm مرحبا", "`code` مرحبا", "12345" ltr, marker left; the second English paragraph stays ltr. T test 4 checks each element's `dir` and direction.
C7: proven (a847d01). P: the quoted list and the raw `<ul dir="rtl">` keep each marker inside its box on the side of the item's own text; also a list in a note. T test 5 passes.
C8: proven (a847d01). U passes, with "emits dir=auto on block elements and keeps only ltr, rtl and auto"; `git diff --numstat 2308f56 a847d01 -- test/security/html-policy.test.ts`: `58 0` (only additions, so its assertions are unchanged); the new test covers first paragraph, first heading, second paragraph and an author's `dir`.
C9: proven (a847d01). P: `buildHtmlExport` of the built page, file opened in Chromium: the 16 items have the same marker sides as the preview (`after-export-900.png`; before: `before-export-900.png`); T test 6 passes.
C10: proven (a847d01). T test 7: edit mode on and off, then "English item two" changed in the source and applied as a content patch to the open page: markers on the side of their text both times.
C11: proven (a847d01). T test 11: Arabic `[TOC]` entries have the bullet on the right, inside the column, indent 1.4em; P: the properties list with an Arabic value gives the same picture on base and head at 900 and 460 px (`sameListPicture=true`).
C12: proven (a847d01). CI visual-3 (job 162314361453): `✔ walk PREVIEW-001 S2: Arabic text stands on the right, English text on the left`; visual (job 162314361394): `passed: rendering-core/v17-cjk-rtl-light-900`, `passed: rendering-core/v18-cjk-rtl-light-460`. No file of `test/walks/` or `test/shared/` is in the diff.
C13: proven for the pictures and the width (a847d01, before 2308f56): `verifier/evidence/before-after.md`. P at 460 px: document `scrollWidth 460 / clientWidth 460`, no horizontal scroller in the content, rightmost element at 423.2, on every probe page; 900 px: 900/900.

## Added behaviours

- Blocks of a right-to-left item read left to right: proven (a847d01). `after-blocks-900.png` / `-460.png`: code `print("hello");`, table columns `one | two`, formula `a = b + 1.`, note, raw block and quote are ltr and on the left. Base picture `before-blocks-900.png` shows `;print("hello")`, swapped columns, `.a = b + 1`. T test 8 and U pass.
- Inline code and formulas in right-to-left text: proven (a847d01). After: `print("a");`, `x+1.`, `x = y;` in a table cell and `f(x);` in a heading; before: `;print("a")`, `.x+1`, `;x = y`, `;f(x)`. T test 10 passes.

## Look (each image opened)

- `before-lists-900.png`, `before-lists-460.png`: Arabic bullets and number stranded on the left, boxes at the right edge of the column. `after-lists-900.png`, `after-lists-460.png`: all beside their text on the right; English items as before; no clipping.
- `before-export-900.png`, `after-export-900.png`: the same change in the exported file (its task boxes are disabled before and after).
- `before-blocks-900.png`, `after-blocks-900.png`, `after-blocks-460.png`: as described under Added behaviours.
- `before-more-460.png`, `after-more-460.png`: C6, C7, nesting; after, each marker is on its item's side. The page's first line is shorter at 460 px (room kept for the toolbar) and its bullet follows the text.
- No image shows a user name, a home folder or any path. No dark pair: the change does not depend on the theme.

Pictures in `work/evidence-pics/` were not used. No server or background task was started. The detached base worktree is removed; the branch worktree is clean at the head.
