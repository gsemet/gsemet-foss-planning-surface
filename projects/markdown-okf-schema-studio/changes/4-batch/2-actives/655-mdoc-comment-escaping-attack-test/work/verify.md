# Verify CR-655 (PR #770)

Result: VERIFIED. All six claims of the evidence plan hold at the head; one wording fix in the PR body.
Head: 1676eb2368dc7b84fb79ab7ddc05e6d1f8204895
open: none
Wording: 1, below (PR body, unfixed-result table).

## 1. Real flow at the head: nothing gets out (judged at 1676eb2)
Command: `node --import ./scripts/register-myst-patches.mjs verifier/probe.mjs <worktree>` (renderMyst, then sanitizeBothWays full page; out/ built after the source, `escapeCommentValue` present in out/).
Output: `verifier/evidence/probe-head.log`: 14 hostile `%` lines, `cases 14 bad 0`; each page holds no textarea/plaintext/iframe/script/img/a/b/div/span, no on* attribute, no `data-okf-comment-end`, no "alert"/"evil", and "After." is text of a p element.

## 2. The attack was real on the old writer (judged at 1676eb2 against a scratch copy of out/ with the escape removed, scratch deleted after)
- Same probe on the unfixed writer: `verifier/evidence/probe-unfixed.log`: `cases 14 bad 7` (img, javascript link, forged data-okf attribute, textarea, plaintext, `--!>`, sentinel+div leak; textarea and plaintext swallow "After.").
- `fastMystToHtml.test.js` on the unfixed writer: FAILS on "comments that could close themselves" (`verifier/evidence/fast-unfixed.log`); at the head: `ℹ pass 1 / ℹ fail 0` (`verifier/evidence/fast-fixed.log`).
- Coder's own unfixed logs agree: `scratch/unfixed-security.log` (pass 6, fail 22), `scratch/unfixed-chromium.log` (both Chromium tests fail).

## 3. Chromium tests (judged at 1676eb2)
- `test/page/commentEscapeInChromium.test.ts` asserts the page's CSP meta equals `createContentSecurityPolicy("file:", nonce)`; `test/host-web/commentEscapeInChromium.test.ts` drives the web host Studio frame. Both in `test:breakout` (package.json diff) and in test_workflows.py.
- `gh pr checks 770`: visual, visual-2, visual-3, visual-4 pass; job 157561568917 log: `✔ a MyST comment that closes itself shows nothing of its text in the web host` and `... in the webview page` (not skipped).

## 4. Requirements (judged at 1676eb2)
PREVIEW-012 S8 in `scenarios:` (own scenario, not a row of S7), writer and 3 test files in implemented/tested lists; `// @implements_req SwRS-MDOKFSTUDIO-PREVIEW-012` on `escapeCommentValue`; `@tests_req ...PREVIEW-012#S8` on the 4 test files; `@tests_req ...TRUST-022#S1` on the chunked test; TRUST-022 tested_in_files adds the security test; log.md has a 2026-12-22 entry (escape found and fixed, WORK-015 checked). `just requirements-lint` exit 0 (`verifier/evidence/req-lint.log`).

## 5. CHANGELOG
Line under `## Unreleased` says "This is a security fix", names PR #770 (and CR-655, as other lines do).

## 6. PR body (full pass does not judge it; checked as a fact base)
Forge text equals `work/pr-body.md` apart from a trailing blank line. Claims backed by the logs above; "Review" and "CI green" boxes left unchecked.

Wording: Summary/unfixed table: "| script, event handler, iframe, `javascript:` link, forged `data-okf-comment-end`, `--!>`, `->`, `>` | fails | fails | same |" -> "| event handler, `javascript:` link, forged `data-okf-comment-end`, `--!>`, `->`, `>` | fails | fails | same |" and add script, iframe to the "textarea, plaintext" row (the unfixed log shows chunk path gave no chunked page for script, textarea, plaintext and the sentinel+div case: whole-page fallback, TRUST-022 S3; the iframe, event handler, link, attribute cases had a chunked page).

CI: all non-skipped jobs pass at the head; skipped jobs are the heavy ones. Background tasks: none started.
