# CR-735 verification

Result: VERIFIED (C1 to C9)
Head: a6d27496b52f9b1380337b7b43ebd389a57db8b6
Base: c83b8613fa95ea9d98b5671aff1dfc8179dbcc00 (also `git ls-remote origin refs/heads/main` at the time of this pass)
open: none

## Claims

All judged at a6d2749. Paths are relative to the worktree, or to this `work/` folder for `verifier/`.
Targeted run (after `tsc -p .`): `node scripts/node-test.mjs unit out/test/core/render/{blockBreakInContainer,mystScenarios,mystFeatures}.test.js`
gives exit 0, tests 86, pass 86, fail 0, skipped 0 (`verifier/head-tests.log`).
Own probe `verifier/probe.cjs` renders the Verifier's inputs with the base and head renderers (`verifier/probe.txt`).

C1 PASS (a6d2749). Head: "a code cell at the root shows its code and its output note, with no +++ paragraph" passes.
Base: the head's two test files laid on a detached worktree of c83b861 (source unchanged), compiled and run: exit 1, pass 28,
fail 11, this test among them, actual list starts with `p: +++` (`verifier/base-tests.log`).
Probe, root: base 1 `+++` paragraph, head 0, one code block, one output note.

C2 PASS (a6d2749). The tests for note, quote, list item, GitHub alert, context tags (with and without blank lines) and after a
root `+++` pass at head and fail on base. Probe: those, plus card, grid card, tab, dropdown, footnote, definition and two cells
in a note: base 1 (2 for two cells), head 0; head HTML is the base HTML less the `+++` paragraph, nothing else (whitespace ignored).

C3 PASS (a6d2749). "a +++ line written after a code cell in a note is the only +++ paragraph" passes: order Note, code, output
note, `+++`, b. "a written +++ line that names the kind of a code cell still renders as text" passes.
Probe: written line after a cell: base 2, head 1; `+++ {"kind": "notebook-code"}`: head shows it as text, HTML identical to base.

C4 PASS (a6d2749). "a +++ line in the code of a cell stays in its code block" passes: `pre: a = 1 +++ b = 2`, output note, no
paragraph. Probe: base 1 `+++` paragraph, head 0.

C5 PASS (a6d2749). "a code cell of an included document shows its code and output note, with no +++ paragraph" passes (fails on
base). Probe, `{include}` of a cell and of a cell in a note: base 1, head 0, one code block, one output note.

C6 PASS (a6d2749). The same run holds every test of the three files, "MyST code-cell directives render numbered input without
claiming execution" included. `git diff c83b861 a6d2749 -- test` removes only two lines, a header comment end and the `./dom`
import (now with `hasClass`): no assertion changed. `mystFeatures.test.ts` has no diff.

C7 PASS (a6d2749, base c83b861). `verifier/evidence/before-after.md`: headless Chromium, the visual-test page assembly with the
real renderer, sanitizer, stylesheet and preview runtime, VS Code stubbed (not a real VS Code window). Text of the content,
before: `+++`, `print(1)`, output note; after: `print(1)`, output note. No page error in either.
- `before-c83b861.png`, opened: light preview, `+++` above the dark `print(1)` block and the output note. No username or home folder.
- `after-a6d2749.png`, opened: same block and note, no `+++`. No username or home folder. The floating toolbar now lies over
  the block's top right corner, the block being first on the page; the toolbar is as in the before image.

C8 PASS (a6d2749). `requirements-lint`: CI job `static` of run 52451506009 (headSha a6d2749), "check: requirements-lint passed
(119.3 s)". `just requirements-update` in the worktree: exit 0, "0 indexes updated", "0 requirement OKF projections updated",
`git status --short` empty afterwards (`verifier/requirements-update.log`; its lint warnings name files this CR does not touch).
Run here because CI does not run the update.

C9 PASS (a6d2749). `gh pr checks 886`: every job that ran passes (static, static-unit, static-windows, static-windows-unit,
security, embed, viewer-graph, equality 1-4, visual 1-4, visual-scope, checks, report); integration, acceptance, perf, stress and
the release jobs are skipped on a PR. Run 52451506009: completed, success, headSha a6d27496. PR head is a6d27496.
Driver's note: "before first push at a6d2749: just check: pass". Not run again here.
