# CR-721 description pass (PR 863)
Result: NOT VERIFIED
Head: 3c6f3e21022a9c366e985cf3ab3f97ff92248614
Failed: Impacts says "No visual change." with no reason; the project's PR guideline requires one and says the Verifier fails such a body.

## Claims (judged at 3c6f3e21022a9c366e985cf3ab3f97ff92248614)

- Posted text: `gh pr view 863` (saved in scratch/pr-posted.json) equals pr-body.md and scratch/pr-body.checked-1.md (compared after line-ending normalisation: True True). headRefOid is the judged head; base main; still a draft.
- Render: all template sections present and in order, one table, no fold, no image, no template comment left. No image to look at.
- **Impacts: fails.** `.agents/guidelines/pull-request.guidelines.md`, "PR body for an external reader": "one line "No visual change" with the reason ... the Verifier fails a body whose Impacts has neither." The posted section is only "No visual change."
  Fix: "No visual change: only which match stays current after a late answer differs; the find bar and the highlights look the same."
- Diff: `git diff --stat origin/main...HEAD` shows findBar.ts, two test files, PREVIEW-042 and 043, requirements/tiers/log.md, CHANGELOG.md. The body claims nothing missing and omits nothing delivered.
- Deliverables table: matches verify.md C1 and verifier/evidence/before-after.md (before 1 of 3 and 2 of 3; now 2 of 3 and 3 of 3).
- "The same holds for Shift+Enter, F3 and the arrows": Shift+Enter by verify.md C2; F3 and the arrows by reading findBar.ts at the head: the arrow buttons (lines 611-612) and the window F3 handler (line 781) call the same `move` that drops the pending selection.
- "neither the current match nor the page moves": verify.md C1, C4.
- Changes, second bullet: verify.md "Added dry-run test" (without the line, the request is not sent).
- Requirements box: the diff holds the two SwRS and the markers; gates/check-3c6f3e21.log has requirements-lint passed, whose recipe checks the log form and coverage that `just requirements-update` writes.
- Changelog box: the diff adds the line under Unreleased.
- Local gates box: gates/check-3c6f3e21.log ends `check: passed`.
- Review box: `log CR-721` has "r2 inspector approved at adea5c41 (with wording follow-up), committed as 3c6f3e2...".
- CI box: `gh pr checks 863`: every run check passes (static, static-unit, static-windows, static-windows-unit, security, embed, viewer-graph, equality 1-4, visual 1-4, visual-scope, checks, report); integration, acceptance, perf, stress and others are skipping.
- No `**UNVERIFIED:**` claim or STALE mark; no agent decision to list; no `issue:` line in the intent.

## Wording

Wording: Test plan: "New or changed tests (they fail on the previous code)" -> "New tests: 5 of the 8 fail on the previous code; the other 3 pin behaviour that does not change"
Wording: Deliverables: "The late answer now only writes its note: neither the current match nor the page moves." -> "The late answer now writes its note and moves neither the current match nor the page."
Wording: Changes: "Without this, the count would stay missing until the next search." -> "Without this, the number of matches that cannot be replaced would stay missing until the next search."
