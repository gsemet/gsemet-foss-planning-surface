Head: 753271c6659f2dc43c7d05010dbecddbac4598e7

Judged at 753271c (worktree HEAD = PR 652 head, restacked on CR-573 174f093; origin/main 0269b5f), built with `npm run compile` + `npm run bundle` (both ok).
`git range-diff f8cb664...753271c`: only CHANGELOG.md and requirements/tiers/log.md context differ from the round-5 head; src/ and test/ of the CR are unchanged.

1. Placement, repair and session units at 753271c: `node scripts/node-test.mjs unit out/test/core/comments/inFilePlacement.test.js out/test/core/comments/inFileRepair.test.js out/test/session/commentRepairOnSave.test.js` -> exit 0, 38 tests, 38 pass, 0 fail.
   Log: work/verifier/evidence/unit-753271c.log. Covers the issue case, no blank line, line 1, quote/list/note, first word only, selection from the paragraph, repair (backslash, spaces, note, CRLF, no-edit rows), save applies repair as one change, no edit without comment/misplaced marker, showComments off = no edit and no message, untrusted workspace repairs.
2. Real comment in Chromium at 753271c: `node scripts/node-test.mjs unit out/test/page/commentInContainerInChromium.test.js` -> exit 0, 18/18 pass, incl. "a comment on a whole heading is written after its # marks and highlights the heading text". Log: work/verifier/evidence/chromium-753271c.log.
3. Real VS Code save (integration `comment-write`): carried from f8cb664: the CR's test/integration/commentWrite.test.ts is byte for byte unchanged by the restack (range-diff), step printed `STEP done: comment-write` with no failure; the run's unrelated part-2 failure (frontmatter-value-minimal-patch, window closed) is not the CR's. Log: work/verifier/evidence/integration-trusted.log. Not re-run at 753271c (heavy real-window job, CI skips it).
4. REVIEW-232 fold: `git rev-list origin/main..HEAD` = 4 commits (3 of CR-573 + CR-571's 753271c); `git grep -c REVIEW-232 HEAD` = no match; no commit of the range adds a line with REVIEW-232 (0 0 0 0). `just requirements-ids-check` -> "check-requirement-ids: passed (1 ids added, 21 refs compared)".
5. FAIL, requirements lint at 753271c: `just requirements-lint` -> exit 1:
   `requirements-log: line 20: a heading needs exactly one blank line before it; run just requirements-update`
   `requirements-log: FAILED` / `error: recipe requirements-lint failed on line 247 with exit code 1`.
   Cause: in requirements/tiers/log.md the CR-571 heading (line 20) follows CR-573's last bullet (line 19, "- Verified: `just requirements-update`, ...") with no blank line. `git show 174f093:requirements/tiers/log.md` (CR-573's head) has the blank line and no CR-571 entry; CR-571's own commit 753271c dropped the trailing blank line of its entry when restacked (range-diff shows the `-` blank line removed after its "Verified:" bullet and none added before its heading). Not red on the default branch (origin/main log.md has no such pair). `just check` / static CI (which runs requirements lint) will fail on this at the head.
   CI at 753271c (gh pr checks 652, run 48314104987): static, static-windows, security, viewer-graph, visual 1-4 still pending when read; only visual-scope pass.
   Fix is one line: a blank line before `### CR-571:` in requirements/tiers/log.md (then `just requirements-lint`).
6. PR body claims (carried from f8cb664: code unchanged, 18 files, same diff): placement after # marks, repair on save only, no write with showComments off, runs untrusted, REVIEW-226 updated + new REVIEW-235, CHANGELOG line.

NOT VERIFIED
