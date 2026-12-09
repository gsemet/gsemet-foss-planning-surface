# Verification of CR-570 at the pushed head

Head: 458cdc39e263870ea7ceb044d6ff1200037b8716

Worktree `C:\Users\gaeta\Projets\markdown-okf-schema-studio.worktrees\batch-13-CR-570`, `git status --short` empty before and after every probe below. PR #649 head is the same SHA; it contains `origin/main` (`git merge-base --is-ancestor origin/main HEAD`: yes), one commit ahead.

Frame: the CR is tests plus a requirement table. The owner's report does not reproduce on main, so spec evidence 1 (a failing run on main) cannot exist. The PR body says so (Summary: "This PR could not reproduce the report, so it changes no behaviour"; Known gaps: "The report is not reproduced"; Autonomous decisions: "reduced to tests and the requirement because no failing case exists"). Judged honest; not a failure.

## 1. The new Chromium tests and the commentMarkers test pass, 0 skipped (458cdc39)

Command: `npx tsc -p .` (exit 0, no output), then
`STUDIO_REQUIRE_CHROMIUM=1 node scripts/node-test.mjs unit out/test/page/commentHighlightBlocksInChromium.test.js out/test/page/commentInContainerInChromium.test.js out/test/core/render/commentMarkers.test.js`

Output tail: `ℹ tests 53 / ℹ pass 53 / ℹ fail 0 / ℹ cancelled 0 / ℹ skipped 0`. The 9 new tests (heading, D01 heading, bold-lead paragraph, list item, table cell, quote, definition term/note line/link text/heading link, the two reported sources in LF and CRLF, colour on dark/white/cream) and the new commentMarkers test ("a heading after a number and a paragraph that opens with bold text render the same with markers", spec evidence 3, heading ID included) all show a check mark.

## 2. The tests can fail (458cdc39, mutation reverted at once)

Mutation in the CR worktree, no commit: `const PHRASING_PARENTS = new Set<string>();` in `src/core/render/commentMarkers.ts` (the set emptied), `npx tsc -p .`, the same test command on the new Chromium file and commentMarkers.test.js (36 tests).
Result: `ℹ tests 36 / ℹ pass 27 / ℹ fail 9`. Failed: 4 of commentMarkers (inline comment chip, THREAD without message, heading after a number and bold-lead same render, markers become hidden elements) and 5 new Chromium tests (bold-lead paragraph, list item, quote, definition/note/link group, the two reported sources). Log: `verifier/mutation-empty-set.log`.
Then `git checkout -- src/core/render/commentMarkers.ts`, `npx tsc -p .` rebuilt, `git status --short` empty, `git diff --stat` empty.

Second probe, only `"heading"` removed from the set: 1 of 36 fails (the commentMarkers same-render test); the Chromium heading and D01 tests still pass. So the Chromium heading tests do not depend on that set entry (a heading highlight survives through another path), the commentMarkers test is what guards it. Not a failure of the spec, noted. Log: `verifier/mutation-heading-only.log`. Reverted the same way.

PR body mismatch: the Test plan says the emptying makes "7 of the 36 tests" fail; run here at 458cdc39, the literal emptying makes 9 of 36 fail. The claim that they can fail holds; the count is wrong by two. For the Driver to correct in the body.

## 3. Screenshot, spec evidence 4 (458cdc39)

`node --import ./scripts/register-myst-patches.mjs <work>/verifier/shoot.mjs <worktree> <work>/verifier/evidence` (script kept in `verifier/`): `buildPage` plus `page.screenshot`, 800x600, the report's `### D01.` heading and `**Rejected.**` paragraph with both thread blocks (author renamed Ada). Output:
- cream: `[["H3","One daemon per user, thin clients around it","rgba(230, 195, 106, 0.5)"],["P","self-contained CLI","rgba(230, 195, 106, 0.5)"]]`
- dark: `[["H3","One daemon per user, thin clients around it","rgba(234, 92, 0, 0.333)"],["P","self-contained CLI","rgba(234, 92, 0, 0.333)"]]`

Both images opened and looked at: the highlight is visible on exactly those words in the heading and the paragraph, in both modes; no username, home folder or path in the image (toolbar and page text only).
- `verifier/evidence/comment-highlight-heading-and-bold-lead-cream.png`
- `verifier/evidence/comment-highlight-heading-and-bold-lead-dark.png`

Not in the PR: spec evidence 4 asks for the screenshot in the PR. Linking needs the assets branch (`change-requests/<id>-<slug>-assets`, a push), which the Verifier may not do. For the Driver, see below.

## 4. Requirements (458cdc39)

- REVIEW-227 S1 (`requirements/tiers/swrs/review-annotations/SwRS-MDOKFSTUDIO-REVIEW-227.md`): a table with one row per block type (paragraph, heading, heading starting with a number, bold-lead paragraph, list item, table cell, quote, definition term/note line/link text/heading link), outcome "Highlighted: the words; Pressing it: Opens the thread"; verification notes name `commentHighlightBlocksInChromium.test.ts` and `commentMarkers.test.ts`; `tested_in_files` gains both. Matches the spec's section 4. The new tests carry `// @tests_req SwRS-MDOKFSTUDIO-REVIEW-227#S1` (grep of the test file: one per test). No `src/` change, so no `@implements_req` to move.
- `requirements/tiers/log.md`: dated entry `## 2026-12-09` with the CR's reason and the verified-by line, in the format the project guideline asks (dated entry, reason, requirement list).
- `just requirements-lint`: exit 0 ("0 indexes would change", "0 requirement OKF projections would change", "0 files would change", "main paths: 99 StRS checked ... all valid", "use case diagrams: 97 StRS checked, all parse"). Only W2 warnings for broken cross-links ('b.md', 'a.png', '<url>') in REVIEW-226 and PALETTE-264, which the CR did not touch (its diff has no such file).

## 5. PR body (as on GitHub, same text as `work/pr-body.md` apart from one blank line)

Against `.github/PULL_REQUEST_TEMPLATE.md` and `.agents/guidelines/pull-request.guidelines.md`: Summary, Deliverables (table), Changes, Impacts, Blast radius (grade 1, reason), Test plan, plus Known gaps and Autonomous decisions; no CR number or planning path in the body; Claude Code line last; title `test: keep every comment range highlighted in any block of the preview`; draft, base main. Impacts: "No visual change. No behaviour changes in `src/`." is the allowed one line with its reason. Requirements line names REVIEW-227 S1; Changelog "No user-facing change". Local gates line: `just check` at 458cdc39 (matches the facts note "before first push at 458cdc39: just check: pass").
Open points: the "7 of 36" count (section 2); the body states the highlight is "painted exactly on the words" with no image, and the image of section 3 is the evidence for it (to link).

## CI and gate

`gh pr view 649` at 458cdc39: static, static-windows, security, visual-scope, viewer-graph, visual, visual-2, visual-3, visual-4, report, checks: SUCCESS; integration, acceptance, stress, perf, gallery, release jobs: SKIPPED (main-only heavy jobs). `$CHANTIER handoff CR-570`: no long gate is defined for this batch ("none in chantier.yaml"), so no `gate` run was due; the handback decision (`--no-gate` or a gate name) is the steering session's. `just check` and `just preflight` are the Driver's before-first-push checks, not rerun here; I cite the facts note `before first push at 458cdc39: just check: pass`.

## Notes for the Driver

- Correct "7 of the 36" to "9 of the 36" in the PR body's Test plan (or restate the mutation used).
- Spec evidence 4: push the two images of `work/verifier/evidence/` to the assets branch and link them in Impacts (the verified statement "the highlight shows in the heading and the bold-lead paragraph, Cream and Dark"); or keep "No visual change" and drop the claim of painting, as you judge.
- The comment author `az02065` in the new test source also appears on main in `test/integration/commentContrastWindow.ts`; not new here.
- Test power: the Chromium heading tests do not fail when `heading` leaves `PHRASING_PARENTS` (section 2); only the commentMarkers test does.
- Background tasks of mine: none left (the `requirements-lint` run exited 0).

VERIFIED
