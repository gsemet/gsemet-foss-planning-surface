# CR-721 verification
Result: VERIFIED
Head: 3c6f3e21022a9c366e985cf3ab3f97ff92248614
open: C6 CI half UNVERIFIED (checks pending at 3c6f3e2; the Driver's, not this pass's)

## Claims (all judged at 3c6f3e21022a9c366e985cf3ab3f97ff92248614)

Head run: `node --test out/test/page/modules/findBar.test.js out/test/page/ownScroll.test.js`: exit 0, tests 93, pass 93, fail 0. The out/ used was built from the clean head at 17:40 (commit 17:39:52), and contains the change (`overtaken` in out/src/page/modules/findBar.js).
Base run: detached worktree at adea5c41 (= origin/main = merge-base) with the head's two test files, `tsc -p` on those two files, same command: exit 1, tests 93, pass 88, fail 5. Figures in verifier/evidence/before-after.md. The base ownScroll bundle is built at run time from the base src (test/page/runtimeHarness.ts, repositoryRoot of the base tree).

C1: met. "first match replaced" and "second match replaced: a move between the new content and the answer keeps the reader's match" fail on base (1 of 3 for 2 of 3; 2 of 3 for 3 of 3) and pass at head.
C2: met. "second match, Shift+Enter", "last match, Enter" and "first match by a text that still matches, Enter" pass on base and at head.
C3: met. "a move before the new content and another one after it" fails on base (2 of 3 for 3 of 3) and passes at head.
C4: met. "an answer that follows the new content and a move of the reader leaves the page where it is" fails on base (scrollY 980 for 435) and passes at head.
C5: met. `git diff origin/main...HEAD -- test` holds additions only (105 lines, two files), so no existing assertion changed; "a replacement rendered before its answer shows the next match when the answer comes" passes on base and head; all 93 pass at head.
C6: just check half met, by the note `before first push at 3c6f3e2: just check: pass` and work/gates/check-3c6f3e21.log (first line `check: format passed (0.5 s)`, last `check: passed`). CI half UNVERIFIED: `gh pr checks 863` showed 3 pass, 13 pending, 6 skipping.

## Added dry-run test
Met. "an answer later than the dry run of the new content, after a move, still asks the skipped count" passes at head. With only the line `else if (asked.overtaken) scheduleDryRun();` removed from a throwaway copy of findBar.ts, findBar.test.js gives 45 of 46 and that test alone fails (1 request, 2 expected). On base it also fails (1 of 3 for 2 of 3).

## Requirements
Met. PREVIEW-042 S9 new row (the last move wins, the answer moves neither match nor page, note "Replaced 1 match") matches `move` in src/page/modules/findBar.ts (drops `asking` when the revision is later) and the C1, C3, C4 tests. PREVIEW-043 S7 (an accepted answer after such a move asks again; a refused or timed-out one does not) matches `runReplace`: `scheduleDryRun` for `overtaken` sits inside `answer.ok === true` only. The refused half is proven by reading the code, not by a test. The tests carry `@tests_req`; requirements/tiers/log.md has the dated entry; CHANGELOG.md has the `fix:` line under Unreleased; docs/user/find.md is unchanged, as the specification asks.

Handoff: `handoff CR-721` shows the head 3c6f3e2, PR 863, rounds 2 of 3. Remote branch is at the same SHA (`git ls-remote`). Worktree clean after the pass.
