# Description pass CR-655 (PR #770)

Result: VERIFIED. The posted body renders and matches the diff and the proofs.
Head: 1676eb2368dc7b84fb79ab7ddc05e6d1f8204895
open: none
Wording: 1, below.

Judged at 1676eb2 (gh pr view 770 headRefOid = 1676eb2368dc7b84fb79ab7ddc05e6d1f8204895).
- Forge body equals work/pr-body.md (diff: trailing blank line only). Sections, table, fold render; no images.
- Diff (git diff base..HEAD --stat): 12 files; each Deliverables/Changes item is in it: fastMystToHtml.ts `escapeCommentValue` (regex ^>, ^->, <!--, -->, --!>, <!-$), security test, 2 Chromium tests, fastMystToHtml.test.ts document, PREVIEW-012 S8, TRUST-022 marker, package.json test:breakout, test_workflows.py, CHANGELOG line, log.md. Nothing unmentioned.
- Unfixed-result table: matches `work/scratch/unfixed-security.log` (28 tests, pass 6 fail 22; trailing opener, inner opener, plain sentinel pass; script, textarea, plaintext, sentinel+div take the whole-page fallback; others have a chunked page).
- Chromium claim (textarea, img in the page; paragraphs after textarea and plaintext not shown; no dialog, no page error): `work/scratch/unfixed-chromium.log`, `work/coder/r1.md`; test asserts dialogs and errors (test/page/commentEscapeCases.ts:73). With the fix: CI `visual` job passes both tests (verify.md section 3).
- 28 cases pass at the head: `node scripts/node-test.mjs security out/test/security/mystCommentEscape.test.js` -> `ℹ tests 28 / ℹ pass 28 / ℹ fail 0` (out/ holds escapeCommentValue).
- Requirements/markers, changelog line, requirements-lint: verify.md sections 4, 5.
- Review box: `chantier log CR-655`: "r1 approved at ac904d2, committed as 906aae23", "r2 approved at 906aae2, committed as 1676eb23": matches the box. Verified box: verdict VERIFIED at 1676eb2 in the log. CI box: `gh pr checks 770`: all non-skipped pass.
- Known gaps: matches coder/r1.md finding and the test's diagnostic (test/security/mystCommentEscape.test.ts:203-207). No UNVERIFIED claim, no STALE mark, no issue: line, no decision invented.

Wording: Test plan: "the PR CI is the pre-push gate" -> "the pull request's CI runs the rest"
