# CR-667 verification

Result: VERIFIED
Head: 3d2c2b1fd022832e1f45c5dca36d2712f74e62cf
Base: origin/main d2b79f1014a1f9cfdf7d549882d30e6706bdc74c
open: none

Every claim below is judged at 3d2c2b1. Evidence and probes: `work/verifier/`, `work/verifier/evidence/`.

## The box opens on a page with a `% text` line (spec 1, evidence 1 and 2): met

- `npm run compile`, `bundle`, `bundle:web-host`, then
  `STUDIO_REQUIRE_CHROMIUM=1 node scripts/node-test.mjs breakout out/test/page/percentCommentLineInChromium.test.js out/test/page/modules/commentCompose.test.js`:
  tests 44, pass 44, fail 0, skipped 0.
- Own probe, real mouse drags and triple clicks on the built page (`probe-flow.cjs`, `flow-head.log`): box open and no
  page error on the request's page (each paragraph), a page ending in `% text` (with and without a final newline, two
  such lines, CRLF), a tight list item, a definition, a quote, a note, under a heading, on the first line, after front matter.
- Code read: the diff of `src/page/features/rawCopy.ts` gives `""`, `false`, `[]`, `null` for a non-element; `isText`, `data`,
  `parent`, `children` unchanged; no `try`/`catch`; no diff in `rawCopyTree.ts`, `commentCompose.ts`, `textRetarget.ts`.

## Raw copy puts the Markdown on the clipboard (spec evidence 3): met

- The two copy tests pass (44/44 above). `flow-head.log`: every gesture ends with `prevented: true` and the source text.

## The grip release, third user of the adapter: works too

- `flow-head.log`: on a page ending in `% text`, dragging the end grip posts 1 `previewCommentRetarget` (6-22), no error.
  `flow-base.log`: 0 posted, `Cannot read properties of undefined (reading 'toLowerCase')`.

## Before and after (spec evidence 4): met

- Detached worktree of origin/main d2b79f1 (it holds CR-663), head's two test files, built, same command: tests 44,
  pass 35, fail 9: the unit test of the last-line page, the word, both triple clicks, the tight item, the definition,
  Save, and the copy of a word (`toLowerCase` of undefined). Named as passing before: the request's page (3 cases)
  and the copy across its two paragraphs. Worktree removed after.
- `flow-base.log`: on the failing gestures the button shows, no box, the copy is not taken over.
- Screenshots `before-comment-box.png` (button, no box) and `after-comment-box.png` (box, quote `words`): each opened;
  both show their claim; no user name or home path.

## Ends sent as on the same page without the line (SwRS REVIEW-014 S8): met

- `probe-s8.cjs`, `s8-head.log`: triple clicks and ranges with element boundaries, page with and without the line.
  For the six pages with the line between blocks, last, at the end of an item or definition, or in a note or heading
  place: all equal. The three pages where the line splits a paragraph read "differing" there only because my twin merged
  the two paragraphs; `probe-s8-split.cjs` (empty line in its place), `s8-split-head.log`: 65 selections, differing 0.

## Save refused and placed cases (Known gaps, first bullet; REVIEW-046 Known issue): accurate, no case differs

- `probe-planner.cjs`: selection the built page posts, then `planNewThread` of this head (with CR-668). All 39 cases of
  `coder/r2.md`, the PR's `one`/`two` page and 6 nested ones: as written, without the line, with a blank line before it
  (refused ones), and with 1 and 30 other threads each side. `planner-head.log`: all as described, except the
  30-thread variant, which my probe could not click (passage off screen); rerun with the passage scrolled into view,
  `planner-head-30threads.log`: cases 47, differing 0. Refusal text: "The comment cannot be placed here."
- `probe-planner-extra.cjs`, `planner-head-extra.log`: table or definition list inside a note, quote or item with the
  line inside, quote in quote, note in quote, note in note: all placed; two `% text` lines and CRLF after a paragraph:
  refused. Its 2 "DIFFERS" are the probe's: its "without" variant left the second `%` line in place.
- The bullet's "A blank line before the line avoids it" holds for every refused case; `one` refused, `two` placed. This PR
  changes no file of `src/core` (`git diff --stat origin/main...HEAD`).

## Triple click on the last paragraph (Known gaps, second bullet): accurate

- `flow-head.log` and `flow-base.log`: last or only paragraph, with and without a `% text` line: the passage is selected,
  no Comment button. A drag on a word of that paragraph opens the box.

## `just preflight` as one command does not finish (Test plan): accurate

- `justfile`: `preflight: clean format`, `clean` runs `rm -rf out`, then `ci-static` runs `check`, which builds no
  web host bundle. `gates/preflight.log`: the clean, the web-host tests skipped as not built, `unit FAILED (1722.6 s)`,
  no report of `cfmSpec.browser.test` and no `ci-security` after it.
- One file only: `out/test/site/cfmSpec.browser.test.js` with `out/embed/host` moved aside: 4 tests fail in under
  0.2 s each and the process is still running after 150 s (stopped with its tree, my PID 27460; bundle put back).
  With the bundle: 4 pass, exits (`cfm-nobundle.log`, `cfm-bundle.log`). The diff touches neither file nor `justfile`.

## Requirements, changelog, existing tests (spec 2, 3, evidence 5): met

- `git diff origin/main...HEAD`: REVIEW-014 S8 and its Known issue removed, EDIT-055 detail, REVIEW-046 Known issue,
  `log.md` entry, `@tests_req` markers; `CHANGELOG.md` one `fix:` line and CR-663's `% comment` words removed.
  Existing tests: one test added to `commentCompose.test.ts`, one file name added to the list of `test_workflows.py`;
  no assertion changed. `requirements-lint` runs in CI `static` (pass).

## Gates and CI (spec evidence 6): met

- `gh pr checks 787` at 3d2c2b1: checks, static, static-windows, security, embed, viewer-graph, visual-scope, visual,
  visual-2, visual-3, visual-4, report: pass; the real VS Code jobs skipped.
- CI `visual` log: the new file runs in `test:breakout`: tests 113, pass 113, fail 0, skipped 0.
- Driver's notes (proof by exception): `before first push at 35b6721: just check: pass` and the Windows preflight stages
  one by one (`gates/stages.log`: every `STAGE rc=0`). `git range-diff`: 35b67216 = 9baa3ef2, same patch; 9baa3ef..3d2c2b1
  is one changelog line. No long gate is configured for this CR (`handoff CR-667`).

## Notes for the description (not part of this verdict)

- No screenshot in the PR body; the pair above is ready to attach (d2b79f1 and 3d2c2b1).
- The table's header says "a page that ends in a `% text` line", but its list item and definition row holds on pages
  that do not end in one. Releasing a comment's grip is fixed too and is named only as a user in Blast radius.
