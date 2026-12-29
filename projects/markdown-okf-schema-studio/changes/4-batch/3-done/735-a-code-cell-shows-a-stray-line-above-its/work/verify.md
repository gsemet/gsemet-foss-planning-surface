# CR-735 verification (delta after the stack restack)

Result: VERIFIED (C1 to C9)
Head: 2308f5665efcbdb64e4117350c09df312901f03a
Base: a006c7077b2d9db637727128ce61da7e117031d2 (CR-715 branch; also its `git ls-remote` head at this pass)
open: none

## Interdiff (judged a6d2749 on c83b861, now 2308f56 on a006c70)

`git range-diff c83b861..a6d2749 a006c70..2308f56`: one commit to one commit. Differences: context in `CHANGELOG.md`
(the CR's line stays first under `## Unreleased`, the base's entries follow) and `requirements/tiers/log.md` (the
CR's entry now sits under the base's `## 2026-12-29` heading, with no second heading).
`git diff <base> <head> -- src test requirements/tiers/swrs | git patch-id --stable` gives
`e2b4fa148c47f8fcd1926ce7078858c05fcc0c5b` for both pairs: code, tests and SwRS change are the same.
`git diff --check a006c70 2308f56`: exit 0. `git grep` for conflict markers in CHANGELOG, requirements, src, test: none.
The base did change `mystRenderer.ts` and `mystContextTags.ts`, which call the changed rule, so C1 to C6 were run again.
It did not change `mystNestedBlockBreaks.ts`.

## Claims

All judged at 2308f56 unless a line says carried.
Own targeted run on `out/` of the worktree (compiled 06:35, after the head commit of 06:32, tree clean):
`node scripts/node-test.mjs unit out/test/core/render/{blockBreakInContainer,mystScenarios,mystFeatures}.test.js`
gives exit 0, tests 86, pass 86, fail 0, skipped 0 (`verifier/head-tests-2308f56.log`).
Own probe `verifier/probe.cjs` run with the head renderer on both sides (`verifier/probe-2308f56.txt`; its "base"
column is therefore the head, only the head figures count).

C1 PASS (2308f56). "a code cell at the root shows its code and its output note, with no +++ paragraph" passes. Probe,
root: 0 `+++` paragraph, 1 code block, 1 output note.
Fails on base: carried from a6d2749: `mystNestedBlockBreaks.ts` is the same at c83b861 and a006c70, where the test
failed (`verifier/base-tests.log`: exit 1, pass 28, fail 11); not run again on a006c70.

C2 PASS (2308f56). The tests for note, quote, list item, GitHub alert, context tags (with and without blank lines) and
after a root `+++` pass. Probe: those, plus card, grid card, tab, dropdown, footnote, definition and two cells in a
note: 0 `+++` paragraph, one code block and one output note per cell.

C3 PASS (2308f56). The two tests pass ("only +++ paragraph", "names the kind of a code cell"). Probe: written line
after a cell in a note: 1; `+++ {"kind": "notebook-code"}`: shown as text.

C4 PASS (2308f56). Probe, `+++` in the code of a cell: 0 paragraph, one code block, one output note; its test is in
the passing run.

C5 PASS (2308f56). "a code cell of an included document shows its code and output note, with no +++ paragraph" passes.
Probe, included cell and included cell in a note: 0 paragraph, one code block, one output note.

C6 PASS (2308f56). The same 86-test run holds the three files, "MyST code-cell directives render numbered input without
claiming execution" included. The test diff of the CR has the same patch id as at a6d2749, where no assertion changed.

C7 PASS, carried from a6d2749: the CR's source diff is the same and the probe at 2308f56 gives the same head figures.
Images `verifier/evidence/before-c83b861.png` and `after-a6d2749.png`, opened and checked at that pass, unchanged; not
opened again, not captured again on the new base.

C8 PASS (2308f56). CI job `static` of run 52457649029 (headSha 2308f56), log: "check: requirements-lint passed
(133.8 s)". `just requirements-update` in the worktree: exit 0, "0 files updated", "0 indexes updated", "0 requirement
OKF projections updated", `git status --porcelain` empty afterwards (`verifier/requirements-update-2308f56.log`).

C9 PASS (2308f56). `gh run view 52457649029`: completed, success, headSha 2308f566. `gh pr checks 886`: every job that
ran passes (static, static-unit, static-windows, static-windows-unit, security, embed, viewer-graph, equality 1-4,
visual 1-4, visual-scope, checks, report); integration, acceptance, perf, stress, pages and release jobs are skipped.
Job `static-unit` log: "check: unit passed (430.9 s)". PR head is 2308f566.
`just check` was not run locally at this head (`conflict-resolver/conflicts.md`: low memory); the specification's C9
rests here on the CI at the same commit.
