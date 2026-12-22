# Verify CR-655 (PR #770), repeat pass after the restack

Result: VERIFIED. Restack 1676eb2 -> ac5b8bd (conflicts in CHANGELOG.md and PREVIEW-012) resolved without loss; the fix and tests are unchanged.
Head: ac5b8bdb6c756286e5a1c343f75a067253d4dae4
open: none (CI at the new head was still pending when judged, see "CI")
Wording: 1, carried below (PR body, unfixed-result table).

## 0. The delta (judged at ac5b8bd)
Command: `git range-diff ac904d2..1676eb2 90b7ca9..ac5b8bd`: commit 1 ("fix(render)...") `!` with only context hunks changed (CHANGELOG neighbour line, PREVIEW-012 table rows from the new base); commit 2 ("docs: name the pull request...") `!` with the same kind of context change. No `<<<<<<<`/`>>>>>>>`/`=======` marker left in CHANGELOG.md and PREVIEW-012 (grep, empty).
Command: `git diff 90b7ca9..HEAD --stat`: 12 files, 427 insertions, 4 deletions: the same files as before (writer, 5 test files, package.json, test_workflows.py, TRUST-022, PREVIEW-012, log.md, CHANGELOG). The writer diff is still the one `escapeCommentValue` function and its call.
Command: `git diff 90b7ca9..HEAD -- CHANGELOG.md PREVIEW-012`: CHANGELOG adds one line only (the CR-656 line above it stays); PREVIEW-012 adds S8, the three file entries and the method line, and keeps the base's two new table rows of the previous CR.

## 1-2. Real flow nothing gets out; the attack was real on the old writer
carried from 1676eb2: the source of the writer and of the probe/tests is unchanged by the restack (range-diff above); evidence `verifier/evidence/probe-head.log` (cases 14 bad 0), `probe-unfixed.log` (cases 14 bad 7), `fast-unfixed.log`, `fast-fixed.log`.

## 3. Chromium tests
carried from 1676eb2: tests unchanged; job log `✔ ... in the web host` and `... in the webview page`.

## 4. Requirements
Judged at ac5b8bd: PREVIEW-012 has S8 in `scenarios:`, the writer and 3 test files in the lists, the S8 section and table, the Method line naming the 4 test files; the TRUST-022 and log.md changes are unchanged (diff stat, 1 and 9 lines). `just requirements-lint` is owed to CI (job `static`), not run here.

## 5. CHANGELOG
Judged at ac5b8bd: the added line says "This is a security fix" and names PR #770 and CR-655.

## 6. PR body
carried from 1676eb2 (full pass does not judge it): not re-posted by the restack; Wording below stands.

Wording: Summary/unfixed table: "| script, event handler, iframe, `javascript:` link, forged `data-okf-comment-end`, `--!>`, `->`, `>` | fails | fails | same |" -> "| event handler, `javascript:` link, forged `data-okf-comment-end`, `--!>`, `->`, `>` | fails | fails | same |" and add script, iframe to the "textarea, plaintext" row (the unfixed log shows chunk path gave no chunked page for script, textarea, plaintext and the sentinel+div case: whole-page fallback, TRUST-022 S3; the iframe, event handler, link, attribute cases had a chunked page).

## CI
`gh pr checks 770` at ac5b8bd: visual-scope pass; embed, security, static, static-windows, viewer-graph, visual, visual-2, visual-3, visual-4 pending; heavy jobs skipping. Not a failure; the Driver owns the wait. The patch is the same as the one green at 1676eb2 (context-only range-diff), so no claim rests on a job that did not run at the head. Background tasks: none started.
