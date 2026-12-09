# CR-580 verification

Head: 3315252748f41e5514c1bf62cb0fdf461dbd1200

Judged at 3315252 unless noted. Base = 61ad844b (merge-base with origin/main = origin/main).

1. Targeted tests at head (3315252): `npm run compile` then `node scripts/node-test.mjs unit out/test/page/runtimeScroll.test.js out/test/page/runtimeFrontmatterFields.test.js out/test/page/runtimeLineMarkerPlacement.test.js out/test/core/protocol/pageToHost.test.js out/test/host/lifeReq.requirements.test.js`
   Output: tests 224, pass 224, fail 0 (verifier/head-tests.log).
2. Same files on a detached base worktree (61ad844b) with the 6 changed test files (incl. runtimeHarness.ts) copied in: tests 224, pass 212, fail 12 (verifier/base-tests.log).
   Fail on base: 5 host tests (Description both directions, narrow page stores nothing, frontmatter both directions, no-frontmatter/reload/auto-expansion, replaced session/new panel), 2 in runtimeFrontmatterFields, 1 in runtimeLineMarkerPlacement, 4 in runtimeScroll.
   One new test passes on base: pageToHost.test.ts "the frontmatter state and the press marker ... are reported fields the host checks itself". Cause: the fields are type-only additions the validator does not check (src diff is an interface change), so this test cannot fail on old code. Spec section 8 said "each fails on the current code"; minor deviation, not a behaviour gap: the wrong-type-ignored behaviour is checked in lifeReq (frontmatterCollapsed: "yes", descriptionsCollapsed: 3, viewToggle: "other" in the host tests, which fail on base).
3. Host flow (lifeReq.requirements.test.ts, 5 new tests, pass at head, fail on base): A collapse both -> B boot context carries both; back to A collapsed; expand/return; independence; Q1 (stored choice of B unchanged on arrival, written on a press only; narrow previewReady writes nothing); no-frontmatter in between; replaced session keeps both; new panel starts with nothing. Titles in head-tests.log.
4. Before/after (page harness, wide window, boot context as the host would give it): verifier/evidence/before-base-61ad844.txt vs after-head-3315252.txt. Before: B opened with both carried collapsed shows Description shown and properties expanded; back on A (carried expanded) Description collapsed from A's older state. After: B both collapsed, back on A both expanded. Text render of the page state, not images (no username or home folder in them). A real-window screenshot was not captured: UNVERIFIED (look in a real window).
5. Requirements: `just requirements-lint`: exit 0, "1271 requirements, 0 errors, 41 warnings"; the cross-link warnings are in log.md for placeholder names 'a.png', 'a.md', 'path'; the CR's own log entry diff contains none (grep count 0); UNVERIFIED whether those 41 warnings equal the base count (not run on base). Tests carry `@tests_req` for FMSCHEMA-092 #S1 #S2 #S3, FMSCHEMA-014 #S3 #S4, FMSCHEMA-090 #S3, LIFE-125 #S4; 092 Verification notes name the test files. CHANGELOG line present under Unreleased, ends "PR #662".
6. CI: `gh pr checks 662` at head 3315252 (run 48382147377): static, static-windows, security, visual x4, viewer-graph, report pass; integration/acceptance/perf/stress skipped on pull_request. Heavy dispatch run 48382173595 at 3315252: all jobs success now (static rerun green; integration 1-3, acceptance, perf, stress 1-2). The real-window test test/integration/previewEditing.test.ts is therefore proved by CI, not run by me.
7. PR body: matches the proved behaviour. "Before/after captures from the Verifier will be added here": not yet in the body, it is the Driver's to add; the evidence is in verifier/evidence/. Test plan checkboxes are still unchecked in the body (Driver's).

Note for the Driver: by mistake I wrote a stray log `C:/Users/gaeta/Projets/scratch_580_head.log` (outside my writes, cannot remove); delete it. My detached base worktree was removed; no background task started.

VERIFIED


Description pass at 3315252748f41e5514c1bf62cb0fdf461dbd1200 (gh pr view 662): NOT VERIFIED. Test plan Review line names agent roles and rounds ("inspector approved the rounds, the Verifier's pass"), banned in body text by pull-request.guidelines.md; no Claude Code attribution line closes the body after Internal references. Other points (Impacts real, names carriedView/viewToggle/previewState/ViewStateController exist in src, no CR id outside Internal references) pass.

Description re-pass at 3315252748f41e5514c1bf62cb0fdf461dbd1200 (gh pr view 662, isDraft true): Review line now has no agent roles; body ends with the Claude Code line after Internal references; all template sections filled, Deliverables has a flowchart and sketch, Impacts has a before/after table, Grade 1, Autonomous decisions listed, no CR id outside Internal references; '12 of the 13 new tests fail on main' matches the failure counts above (5+2+1+4=12, one type-only test passes); CHANGELOG line names PR #662; out/reports/check holds 15 step logs.

VERIFIED
