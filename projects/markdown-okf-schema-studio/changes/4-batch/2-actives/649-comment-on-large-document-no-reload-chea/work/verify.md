# CR-649 verify: VERIFIED
Result: VERIFIED
Head: fa058a1cb73d7d0edfdff0d529109edb8029f2ce
open: none
Wording: 1, in this file (below)

## 1. The three new tests fail on the old source, pass at the head (judged fa058a1)
Command: `node --import ./scripts/register-myst-patches.mjs --test --test-name-pattern=... out/test/{session/threadChangeSession,page/modules/commentThreadsUpdate,core/mapping/rawCopyTreeCost}.test.js` after `tsc -p .` (script: verifier/evidence/run.sh; the `--import` patch is what scripts/node-test.mjs uses).
Way out used: the CR adds these tests, so I ran them; each of the three touched sources was reverted to `git show origin/main:<file>` in the worktree, compiled, run, then restored with `git checkout HEAD --` (cmp against a copy: identical; `git status` clean after).
- At head (verifier/evidence/after-head.txt): 4 tests, 4 pass (numbering probe count, plan query count, S6 30 s, S13).
- On origin/main sources (verifier/evidence/before-main.txt): 4 tests, 0 pass: numbering "shallow 3078 calls, deep 6093 calls"; plan "7 !== 5" whole-document queries; S6 "the page may still answer 1 !== 0"; S13 "the page is still applying: no render 1 !== 0".
Note: without the `--import` patch the session tests fail on a markdown-it ESM resolution error in this worktree (environment, same on any file test of that suite), not the CR.

## 2. Requirements (judged fa058a1)
- `just requirements-lint`: completes; only warning shown is the existing EDIT-140 title length (not touched by the CR); "735 requirements checked, 2 warnings, 0 exceptions"; use case diagrams parse.
- Diff of REVIEW-076: description says "within 30 seconds of the post"; S6 says 30 seconds after the update was posted; S13 added in scenarios list and body; criteria count S13; requirements/tiers/log.md has the dated 2026-12-19 entry; EDIT-059 lists the new test file.

## 3. Campaign figures (judged 0abd7b3; `git diff --stat 0abd7b3b fa058a1c` = CHANGELOG.md only)
- 20261219-114614-0abd7b3b/summary.md (2 MB): Save median 1670.7 / p95 2517.4; compose box 215.3 / 259.4; full page assignments 0,0,0; fallbacks 0,0,0.
- 20261219-115157-0abd7b3b/summary.md (500 kB): Save 303.3 / 784.6; compose box 56.9 / 68; assignments 0,0,0; fallbacks 0,0,0.
- Match the CHANGELOG line and PR body (1671, 2517, 215, 259, 303, 785, 57, 68). Before figures 2950/487/369/113 match docs/performance/2026-12-19-performance-analysis.md lines 37, 39, 118-119, 136-137.

## 4. Diff review and PR body (gh pr view 755, head fa058a1)
- Renders (sections, table, fold). Claims match the diff: 30 s wait armed at decision and re-armed after the post (threadChanges.ts); plan reads blocks and spans once (commentPlanMemory.ts, reset in begin/end); `number(node,next,inChrome)` (rawCopyTree.ts); `threadChangeFallbacks` probe in testHooks/perfComplex/perfCampaign/perfCampaignReport; S6 assertion changed on purpose; CHANGELOG `perf:` line present.
- CI at head: 12 SUCCESS, 10 SKIPPED, mergeStateStatus CLEAN; notes record heavy run 50484444231 success.
- Review box unchecked; no image in the PR.
Wording: Test plan: "New or changed tests (they fail on the previous code) ... UNVERIFIED at the pushed head." -> drop "UNVERIFIED at the pushed head" and check the box (proof in section 1); also check "Requirements", "Changelog" and "CI green" boxes whose proof is recorded.
