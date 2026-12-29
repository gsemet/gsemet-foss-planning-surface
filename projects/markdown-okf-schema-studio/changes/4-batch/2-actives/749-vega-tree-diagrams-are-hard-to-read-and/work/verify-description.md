# CR-749 description pass

Result: NOT VERIFIED
Head: ed5058ef11872112c1cb3961bea1c80fd2d1d601
Base: 515fa1c0037a5f049f0d107667cb4830bf7dfa3e
PR: https://github.com/gsemet/markdown-okf-schema-studio/pull/905 (posted body = work/pr-body.md)
Failed: D1 (Impacts holds neither the before/after pictures nor "No visual change")
Wording: 6, listed below

## Failed

D1: FAIL at ed5058e. `.agents/guidelines/pull-request.guidelines.md`, lines 37 to 39: "Impacts holds the evidence of the change: the before/after the Verifier produced (screenshots ...), or one line "No visual change" with the reason. Impacts never stays at the template's comment; the Verifier fails a body whose Impacts has neither." `.github/PULL_REQUEST_TEMPLATE.md`, Impacts: "For a visible change: before/after screenshots". `gh pr view 905 --json body`: `## Impacts` holds two paragraphs of text, no picture and no "No visual change" line; the four pictures are under `## Deliverables`.

Fix: move the sentence that starts "The treemap and tree examples, before and after" and the picture table from Deliverables to Impacts. The Deliverables table and the YAML sketch stay.

## Checked, no fault

- Head and base: `gh pr view`: `headRefOid` ed5058e..., `baseRefOid` 515fa1c... . `gh pr view 900`: open, head 515fa1c..., so "Stacked on #900" holds.
- Renders: `body_html` of the pull request has the eight headings, both tables, the code block and four images. Each picture URL answers 200 `image/png`, with the byte size of its file in `evidence/`.
- Images look: carried from a896079: same URLs at a fixed commit (0815a73), looked at in `verify.md` (no username, no home folder).
- Diff: `git diff 515fa1c ed5058e` (11 files). Summary, Deliverables, Changes and the YAML sketch match it; one function changes in `src/`; no delivered change is left out.
- Carried proofs: `git rev-parse a896079^{tree} ed5058e^{tree}`: both 5602738f050e2d1856c1ae24c91c4068d28d85c1. So every proof of `verify.md` (C1 to C8) holds at ed5058e, and "the last rebase left the chart code and the examples unchanged" is true.
- Contrast 1.27:1: `verify.md` C3. Links and labels before and after: C4, C5.
- Local gates (box unchecked): `work/gates/just-check.log`: 1 failed, 1083 passed in `release-tests` (a 4 s bound, took 4.45 s), every other step passed. "Passed alone": the note before first push at a896079; CI `static` job 162579497539 at ed5058e: `release-tests passed`.
- Review box: log: inspector approved at a896079, verdict carried to ed5058e.
- CI green: `gh pr checks 905`: every job that ran passes; run 52542318386, attempt 2, `success`, `headSha` ed5058e... . Attempt 1 (`work/ci-52542318386.log`): `fail 1`, `integrationRunEnd.test.js` ended by SIGKILL; the diff does not touch it. The other mark in that log is a `todo`, not a failure.
- Requirements box: `work/gates/requirements-update-r2.log`; Changelog box: one line in the diff under `## Unreleased`.
- Decisions: `02-answers.md`: the owner decided question 1 (Human decisions), the Chief of Staff questions 2 and 3 (Autonomous decisions). No `issue:` line. No `STALE` mark, no internal reference.

## Wording

- Wording: Summary: "The \"Vega tree\" example of the writing skill also drew links" -> "The \"Vega tree\" example of the writing skill (the guide that teaches coding agents to write Markdown for Studio) also drew links"
- Wording: Deliverables: "before and after, at ed5058e (the pictures were taken before the last rebase, which left the chart code and the examples unchanged)" -> "before and after the change, at ed5058e (carried from a896079: the last rebase left every file unchanged)"
- Wording: Test plan: "unit and visual checks, at ed5058e (carried from a896079)" -> "unit and visual checks, at ed5058e (carried from a896079: the rebase left every file unchanged)"
- Wording: Test plan: "`just check` once, at ed5058e (carried from a896079):" -> "`just check` once, at ed5058e (carried from a896079: the rebase left every file unchanged):"
- Wording: Test plan: "Review: at ed5058e (carried from a896079)" -> "Review: at ed5058e (carried from a896079: the rebase left every file unchanged)"
- Wording: Test plan: "(one job re-run: the runner had killed a test file this change does not touch)" -> "(one job re-run: a test file this change does not touch was ended by SIGKILL)"
