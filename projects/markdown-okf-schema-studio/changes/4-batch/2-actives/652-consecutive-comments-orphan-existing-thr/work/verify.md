# Verify CR-652 (PR 761)
Result: VERIFIED. Real window (item 9) played at the head, passes; fails on the pre-change core.
Head: 4679902703231f13c690eac05a8f8f40760dbe45
Delta pass at 4679902 (carried from 600d3bf): VERIFIED. `git diff 600d3bf 4679902` = CHANGELOG.md only, one line, `, PR #761` added in `(CR-652 orphan-thread, PR #761)`, the form of pull-request.guidelines.md (`(CR-463 change-bar-tooltip, PR #476)`). PR checks green at 4679902 (run 50869515304, all non-skipped pass). Heavy run 50869522807: all jobs success except `report` still in_progress. Other claims: carried from 600d3bf.
Items 1-8: carried by CI at this head (unit, session, integration 1-3), plus unit file run here, before and after.
Item 10: CI static, static-windows, security, visual 1-4 green at head; local preflight limited on Windows.
PR body: renders, matches the diff; faults left to wording (below).
open: none
Wording: 5, in this file (below).

## Claims (all judged at 600d3bf880ffeecfc8bb925e7932eb19ef555dbe)

### Item 9, real window, blocking: PASS at 600d3bf8
Window kind: a real trusted VS Code 1.151.1 window on Windows 11 (`@vscode/test-electron`, Studio preview, extension bundle rebuilt at the head with `npm run bundle`, `npm run compile` first), unlocked desktop. No picture taken (none to look at).
Command: `STUDIO_REAL_INPUT_SCENARIO=consecutive-comments node out/test/integration/run-tests.js` in the worktree at 600d3bf8.
Output: `STEP start: consecutive-comments` / `STEP done: consecutive-comments (3625 ms)`, exit 0 (evidence/after-window.log). The test (test/integration/consecutiveComments.test.ts) plays comment, edit, reply, comment next block, comment third block, reply, resolve, delete on the first thread, then a damaged document opened and its first thread answered, LF and CRLF.
A first run with a bundle from 17:49 (older than the head) was discarded; the log kept is the run after the rebuild.

### Item 9, before: FAILS on the pre-change core
Same command in a detached worktree of 600d3bf8 with `src/core/comments` checked out from 66d7ea18 (and inFileSameThreads.ts removed), recompiled and re-bundled there.
Output: `STEP failed: consecutive-comments (1074 ms): LF step 2: no marker shares its line with a thread block`, exit 1 (evidence/before-window.log). Worktree removed afterwards.

### Items 1-7, unit level: PASS at 600d3bf8, fails before
Command: `node scripts/node-test.mjs unit out/test/core/comments/consecutiveThreads.test.js`.
After (head): `tests 14, pass 14, fail 0`. Before (pre-change comments code, 66d7ea18, evidence/before-unit.log): `tests 14, pass 2, fail 12`, e.g. `AssertionError ... + 'the thread block is not valid' - undefined`. The 2 that pass there are the guards that must not change (shapes stay refused; reading a damaged document changes nothing).
Tests cover: reproduction with edit and reply (item 1), placement (2), preservation for create, text move and comments-file move (3), resolve/reply before the second comment (4), recovery of one and two shared lines (5), refusals (6), every deletion order and the blank-line case (7). Every placement path goes through `planNewThread`, where `sameOtherThreads` is called (grep: inFileMove.ts, inFileTextMove.ts, session comments.ts, imageComments.ts).

### Item 8, session level: carried from CI at 600d3bf8
Tests in test/session/documentComments.requirements.test.ts and commentRepairOnSave.test.ts are in the diff; CI at the head: PR checks static, static-windows, security, visual-scope, viewer-graph, embed, visual 1-4, checks all SUCCESS; heavy run 50863272786 at headSha 600d3bf8: integration (1) (2) (3), acceptance, perf, stress (1) (2), static, security all success (`gh run view`); only `gallery` was still running.

### Item 10, preflight: carried
Windows runs only static and security stages locally; both green in CI at the head. The release-tests failures (test_copilot_plugin_publish.py, "Cannot open shim file") are a local scoop issue also on main, not this CR. Driver note: `before first push at 600d3bf8: just check: pass except release-tests`.

### Documentation, skill, requirements, CHANGELOG
Diff read: docs/user/review-comments.md adds "after a comment thread"; CFM 0.1 gets one clarifying sentence, no version bump (spec question 2 recommendation, listed in the PR under Autonomous decisions); skill SKILL.md and references/examples.md carry the rule and a two-thread example; SwRS REVIEW-045, -046, -048 and tiers/log.md updated; CHANGELOG has one `fix:` line under Unreleased with `(CR-652 orphan-thread)`.
Known gap on purpose: that line has no `PR #761` item yet (round limit); the guideline requires it before the PR turns ready.
Not done on purpose: the Copilot canvas window was not opened (spec: added only if the machine can).

### PR description (`gh pr view 761`, draft, head 600d3bf8): no NOT VERIFIED cause
Renders (sections, mermaid fence, checklist). Matches the diff: files, requirements, tests all as stated. Impacts says "No visual change" with the reason; no image. No unproved fact: real-window and unit proofs above. Autonomous decisions and Known gaps present; Review box unchecked. Faults left to the verdict:
Wording: Changes: "- Tests: unit and session tests in LF and CRLF, and a real VS Code window test that plays the reproduction." -> add a bullet after it: "- `CHANGELOG.md`: one user-facing line under Unreleased."
Wording: Known gaps: "- The Copilot canvas was not opened in a real window; both hosts share this code and the real-window check ran in a VS Code window." -> add a second bullet: "- The CHANGELOG line does not name this pull request yet; it is added before the pull request is marked ready."
Wording: Test plan: "- [ ] New or changed tests (they fail on the previous code)" -> "- [x] ..." (proof above: 12 of 14 fail before, window test fails before)
Wording: Test plan: "- [ ] CI green" -> "- [x] CI green" (green at 600d3bf8, apart from the still running gallery job)
Wording: end of body: (missing attribution line) -> add "🤖 Generated with [Claude Code](https://claude.com/claude-code)" after Internal references.
