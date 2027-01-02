# CR-714 description pass (PR 852)

Result: NOT VERIFIED (two statements of "Internal references" differ from the diff)
Head: fbb2a7e26438e01c18af4755956d9286a991c6a0
Posted body = work/scratch/pr-body.checked-1.md (trailing blank line aside)
Failed: D1 html-policy marker removal is attributed to the wrong test
Failed: D2 radioSelect marker move is stated wrongly

## Failed, judged at fbb2a7e

D1: FAIL. Posted: "`html-policy.test.ts`: 004 S2 and S3 added; 005 S1 removed from the navigation test."
    `git diff origin/main...HEAD -- test/security/html-policy.test.ts`: the removed `MDEXT-005#S1` line was on "a mapped block that already carries a tabindex keeps it, ..." (`git show origin/main:test/security/html-policy.test.ts`: the marker precedes that test).
    The navigation test, "keeps deferred relative navigation inert and host-routable", is only the hunk's context line and carries no MDEXT marker.
    Replace with: "`html-policy.test.ts`: 004 S2 and S3 added; 005 S1 removed from the test of a mapped block that keeps its `tabindex`."

D2: FAIL. Posted: "`radioSelect.test.ts`: 006 S2 and S1 moved to S2."
    `git diff origin/main...HEAD -- test/core/edits/radioSelect.test.ts`: the test that moves the `x` loses `006#S2` and keeps S1; the two-selected-options test loses `006#S1` and keeps S2. Nothing moves S2 to S2.
    Replace with: "`radioSelect.test.ts`: the test that moves the `x` now marks 006 S1 only, and the test with two selected options 006 S2 only."

## Checked and holding, at fbb2a7e

- Rendering: `gh api .../pulls/852` body_html: headings, tables, task list, fold all render; no image in the body, so no image look. Text holds no user name or home folder; no STALE mark.
- Head: `gh pr view 852`: head fbb2a7e, base main, draft. Check runs at the head: every one success or skipped (PR run 52267001206, heavy run 52267279861).
- Diff: 28 files, none under src/, no CHANGELOG.md; five SwRS (MDEXT-002 to 006) notes; two fixtures; bench.ts +3; radioChoice.test.ts +2 comment lines.
- Approved text: the "After" block is in StRS-MDOKFSTUDIO-MDEXT-001.md word for word (757 characters); before was empty; agreement in 02-answers.md, walks-markdown-extensions-Q1, 2026-12-26. No issue: line in 01-intent.md.
- Break table and grep: trees of 6e39056 and 3902dd0 are equal (b36d1ff5). Assertions match verify.md C4. The posted grep, run on the three files at 3902dd0 and fbb2a7e: one hit, `__dirname`.
- Real VS Code, walk times, site: verify.md C2, C3, C8, C9, C16. Job limit: ci.yml `acceptance` timeout-minutes 5.
- Local gates: trees of 4d591a0 and fbb2a7e are equal (4f231126). work/check-4d591a0.log: only `unit` FAILED, one page.fill timeout; work/unit-4d591a0.log: pass 9001, fail 0; work/ci-viewer-graph-r3.log: "ci-viewer-graph: passed".
- `just integration` claim: worktree out/reports/integration.log: line 257 "STEP done: checkbox-toggle (24791 ms)", line 264 "STEP done: radio-choice (36879 ms)", line 423 "LAUNCH TIMEOUT: trusted-suite.js part 1/2 exceeded its 900000 ms deadline". Run before the round 2 and 3 edits; round 2 touched requirement files only, so the code is that of 3902dd0.
- Requirements box: verify.md C11, C14; out/reports/requirements-update.log.
- Review box: CR log "r3 inspector approved at 6e39056" and "r3 approved at 6e39056, committed as 4d591a0"; same tree as fbb2a7e.
- Known gap: matches verify.md C6. No UNVERIFIED claim, no before/after pair.

## Wording

Wording: Changes: "The walk bench gives a reading of the changes the host made to the document." -> "The test setup the walks run on (the Studio's host over files in memory) now lets a test read the changes the host made to the document."
Wording: Impacts: "tests, requirement files and one test-bench reading only." -> "only tests, requirement files and one addition to the test setup."
Wording: Test plan: "[heavy run]" -> "[run with the real VS Code jobs]"
Wording: Test plan: "`visual-3` took 293 s on `main` and 329 s here" -> "`visual-3`, the CI job that runs the walks, took 293 s on `main` (f341e19) and 329 s here"
Wording: Test plan: "Requirements: markers added and moved" -> "Requirements, at fbb2a7e: markers added and moved"
Wording: Test plan: "on the content committed as 3902dd0 (carried from 6e39056)" -> "on the content committed as 3902dd0 (carried from 6e39056: same files)"
Wording: Test plan: "at 3902dd0 (carried from 6e39056), `grep" -> "at 3902dd0 (carried from 6e39056: same files), `grep"
Wording: Test plan: "Local gates: at fbb2a7e (carried from 4d591a0)" -> "Local gates: at fbb2a7e (carried from 4d591a0: same files)"
Wording: Test plan: "committed as fbb2a7e (carried from 4d591a0)" -> "committed as fbb2a7e (carried from 4d591a0: same files)"
