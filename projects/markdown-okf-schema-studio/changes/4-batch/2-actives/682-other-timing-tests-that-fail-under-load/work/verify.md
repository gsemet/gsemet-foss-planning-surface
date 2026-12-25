# CR-682 verify: VERIFIED

Head: a94586b1c76fc4526b4b4b7b58b362dc134cadd2
Base of the before runs: ac9561e8. Draft PR 807, CI green at this head.
open: C7: the idle-machine time of the asset build is UNVERIFIED (load stayed at 100 %; no one has the figure)
Note: C9 row 11 passed 19 of 20 (5 needed): one 120 s timeout in a slow run, details under C9.
Note: `origin/main` moved during the pass (ac9561e8 to c1884361, dependency bumps, no file shared with the CR);
PR 807 is now BEHIND. A rebase moves the head: these claims are for a94586b1.

## Claims

All at a94586b1. `probe <check>` means `node work/scratch/probes/run-probes.cjs work/verifier/evidence <check>`, run
in the worktree: it injects a fault in memory (no file edited) on the base and on the head. Logs are
`work/verifier/evidence/<check>-<tree>.log`, the pairs are listed in `before-after.md` there.

C1: PASS (a94586b1). `probe c1-wait`, a pause with no processor time, longer than the limit, inside the measure of rows 1-4.
base: tests 5, fail 5 (`<script> took 5069 ms`, `took 1725 ms`, `took 3865 ms`, `50k removals took 2915 ms`); head: tests 5, pass 5.

C2: PASS (a94586b1). `probe c2-scan@head`, the product call reads its input again and again for 1.5 times the limit: fail 5 of 5
(`<script> took 4813 ms of processor time (10900 ms elapsed), the limit is 3000 ms of processor time`, `50k removals took 3125 ms ...`).
`probe c2-burn`: base fail 5, head fail 5. `probe c2-helper@head` on the 12 files of section 1: tests 213, pass 176, fail 37,
all 37 "of processor time", at least one in each file. The rescan sits at the entry of the product call, in memory, not in `src/`.

C3: PASS (a94586b1). `probe c3-slow` (the code slower than the old limit): base fail 4 of 4, head pass 4 of 4. `probe c3-long`
(the code waits for the longer timeout): head fail 4 of 4 (`it does not wait for the whole timeout`,
`timed out waiting for the results, with no wait on the 30 s process timeout`); base fail 4 of 4.

C4: PASS (a94586b1). `probe c4-delay` (JAR file data 300 ms late): base fails (`the third diagram waits while 2 processes run`,
actual `[]`), head passes. `probe c4-three` (three render slots): head fails, actual `['a','b','c']`; base fails too.

C5: PASS (a94586b1). `probe c5-turns` (the renders held for 2000 turns of the loop): base fails (0 content patches, 1 expected),
head passes. `probe c5-none`: head fails (`timed out waiting for: the deferred render arrives once the editor closed`).
`probe c5-two`: head fails (actual 2, expected 1). The base fails both. A 600 ms real delay (`c5-delay600ms-*.log`) did not
fail the old test on this loaded machine (base and head pass): the PR's row 6 figure is r1's observation and depends on the machine.

C6: PASS (a94586b1). `probe c6-late` (the thread message reaches the frame 3 s late): base fails
(`example 1: the thread t_1a2b3c4d has no highlight on the page`), head passes (104 s), its negative `assert.match` cases included.

C7: PASS for the move of the build and the loaded figure, idle figure UNVERIFIED (a94586b1). `test/page/standaloneFrameHarness.ts`
users call `before(() => { builtAssets(); })`. `probe c7-time@head`: `asset build took 81771 ms` at 100 % load, the test
itself 25 383 ms, passed. r1 measured 124 to 455 s for the build alone. Idle: a 20 s sample at the end of the pass gave
`load 100 % over 20 s, logical processors 16`, so no idle time could be taken; `pr-body.md` says none was.

C8: PASS (a94586b1). Rows 9-10, `probe c8-blocked@head` (page scripts lose their nonce, the page's policy blocks them):
fail 6 of 6 after 30 or 60 s with `The page held: {"readyState":"complete",...,"widthAttribute":null,"figures":[],"heard":[...
violates the following Content Security Policy...]}`. Row 11, `probe row11-time`, back to back under load: base 66.1 s,
head 27.7 s. Rows 9, 10, 12, 13 are listed in `pr-body.md` as not reproduced, with runs, load and leads. The step report of
the new `testSteps` showed on the real timeout of C9: `Steps of "a selection that ends ...", the last one unfinished: ...`.

C9: PASS (a94586b1). `node work/scratch/verify-series.cjs work/scratch/series-results.jsonl <minutes> <group>...`, summed by
`node work/scratch/series-summary.cjs work/scratch/series-results.jsonl`. `STUDIO_REQUIRE_CHROMIUM=1`, 16 logical processors,
machine already at about 100 % from other work, plus 8 busy processes (own end deadline, stopped by handle;
`busy processes started 64, still alive 0`). One series at a time. Load during the runs: 99-100 %.

| Row | Test (file) | Passed / runs | Seconds per test | Files at once |
| --- | --- | --- | --- | --- |
| 1 | disallowedHtml, "100 000 characters of unclosed tags" | 20 / 20 | 3-11 | 4 |
| 2 | linearScans, "240,000 tag starts" | 20 / 20 | 0-1 | 4 |
| 2 | linearScans, "a comment thread beside 25,000 <details>" | 20 / 20 | 2-7 | 4 |
| 3 | plantUmlJarIncludes, "a long hostile line" | 20 / 20 | 0-6 | 4 |
| 4 | security/html-policy, "tens of thousands of siblings" | 20 / 20 | 0-1 | 4 |
| 5 | diagReq.jar, "at most 2 at once" | 20 / 20 | 0-1 | 4 |
| 6 | host/previewTiming, "renders wait while the page has an inline editor" | 20 / 20 | 2-22 | 4 |
| 7 | site/cfmSpec.browser, "displayed in the Cream theme" | 20 / 20 | 95-138 | 1 |
| fixed | renderReq.coreRows, "body source lines stay absolute" | 20 / 20 | 2-9 | 4 |
| fixed | renderReq.codeBlocks, "the leading word of the fence label" | 20 / 20 | 2-6 | 4 |
| fixed | editLineEndings, "a final save with a real change in a CR LF file" | 20 / 20 | 1-17 | 4 |
| fixed | tableBreakout, "Auto measures a table again" | 20 / 20 | 29-160 | 3 |
| fixed | host-web/commentThenEditInChromium, 5 "CR-632:" tests | 20 / 20 each | 7-133 | 3 |
| fixed | host-web/editEqualityInChromium, "math" cases (11; 1 existing todo) | 20 / 20 each | 6-31 | 1 |
| 8 | standalone Engines, Frame, Theme InChromium (13 tests) | 5 / 5 | 1-41 | 3 |
| 11 | commentInContainerInChromium, "inside an autolink or a bare URL" | 19 / 20 | 18-121 | 3 |

Row 11: runs 1 to 13 passed; run 14 ended with `test timed out after 120000ms` (other tests of that run up to 160 s); its steps
show two page openings of 42.7 s and 41.5 s: slow under this load, no wait that never ends. The criterion (5 of 5) is met.
Rows 9, 10, 12, 13: not run by me; C9 allows "or are listed under C8", and `pr-body.md` lists them.
The case "change the frontmatter" of the "math" equality runs is a todo on the base too and fails as one.
Run 1 of rows 1-6 ran the nine whole files (141 tests, all passed); runs 2 to 20 the named tests only.

C10: PASS (a94586b1). `node work/verifier/c10-names.cjs work/scratch/ci-base work/scratch/ci-head` (CI junit files):
equality 1-4 (24, 100, 98, 113), static-unit 8277, static-windows-unit 8277, viewer-graph 57: in each, same names and states,
`only in base 0; only in head 0`. The literal test titles of the 43 changed test files (398 at head, page, site, host-web and
security included) are the same as on the base. No limit raised: each removed timeout line comes back with the same value;
new bounds are on new waits only; no skip or retry added. `justfile`, `package.json` and lock files unchanged.

C11: PASS (a94586b1). Local: `work/just-check-a94586b1.log`, first line `check: format passed (0.4 s)`, ends `check: total wall
time 1420.6 s`, `check: passed`, `exit 0`; handoff note `before first push at a94586b: just check: pass`. CI: `gh pr checks 807`:
checks, embed, equality (1-4), report, security, static, static-unit, static-windows, static-windows-unit, viewer-graph,
visual, visual-2, visual-3, visual-4, visual-scope: pass; integration, acceptance, perf, stress and release jobs: skipping.
"Rebased" held when the pass started; see the head note on `origin/main`. No long gate is configured.

C12: PASS (a94586b1). The thirteen rows of `work/pr-body.md`, read against `work/coder/r1.md` and `r2.md`: each row states what
those notes prove (row 8 124-455 s; rows 9-10 run counts and load; row 11 43.2 s before, 6.7 s after; row 12 once per file,
slowest 8.6 s; row 13 38 to 56 s). Row 6's "600 ms delay fails the old test only" is r1's run, not repeatable here (C5).

C13: PASS (a94586b1). `GFM-013` S7 and `REVIEW-021` S7 now say "of processor time", values unchanged; dated entry in
`requirements/tiers/log.md`. `just requirements-lint` (run because the CR changes requirements), exit 0:
`0 files would change`, `108 StRS checked, 743 SwRS citations, all valid`, `740 requirements checked, 2 warnings` (both
title lengths of EDIT-139 and EDIT-140, not of this CR).
