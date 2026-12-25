# CR-682 verify: VERIFIED (delta pass)

Head: 0a076aa77e3a522374d22c4dfd48b3b1a6be79e0
Base: c1884361 (= origin/main). Full pass at a94586b1, then a clean rebase: same commit (range-diff `=`).
CI green at this head; test names and states equal to those of a94586b1's base run.
open: C7: the idle-machine time of the asset build is UNVERIFIED (carried; no one has the figure)
Note: the rebase brought Chromium 160 to 161 (playwright 1.66.1) and shiki 4.6.1 to 4.8.1. The load series
(C9) and the Chromium probes (C6, C8) were run on the old ones and were not repeated; CI passes on the new.

## Move a94586b1 to 0a076aa7

`git range-diff ac9561e8..a94586b1 origin/main..HEAD`: `1:  a94586b1 = 1:  0a076aa7`. `git merge-base origin/main HEAD`:
`c1884361...`; `rev-list --count origin/main..HEAD`: 1; `git status --porcelain` empty; the remote branch is at 0a076aa7.
`git diff --stat ac9561e8 origin/main`: dependabot.yml, pages.yml, release.yml, CONTRIBUTING.md, package and lock files,
pyproject.toml, uv.lock. Nothing under `src/`, `test/`, `scripts/`, `requirements/`; `.nvmrc`, justfile and ci.yml unchanged;
the test runner (Node 24) and esbuild unchanged.
Bumps that reach the claims: playwright-core and playwright 1.66.0 to 1.66.1 (`browsers.json`: Chromium 1259
160.0.8195.19 to 1260 161.0.8219.4), shiki 4.6.1 to 4.8.1, vega 6.4.0 to 6.4.3, typescript 7.0.2 to 7.1.2.
The worktree's `node_modules` still holds the old versions; nothing was run in it.
Colours under load: `src/core/render/highlight.ts` passes `tokenizeTimeLimit: 0`, and `@shikijs/primitive` 4.8.1
(`dist/index.mjs` 659-709, packed into scratch) still reads it as `tokenizeTimeLimit = 500` by default and gives the value
to `tokenizeLine2`, so 0 still replaces the clock limit.

## Claims

Where a claim is carried: `probe <check>` means `node work/scratch/probes/run-probes.cjs work/verifier/evidence <check>`, run
in the worktree at a94586b1: it injects a fault in memory (no file edited) on the base (ac9561e8) and on the head. Logs are
`work/verifier/evidence/<check>-<tree>.log`, the pairs are listed in `before-after.md` there.

C1: PASS, carried from a94586b: no source, test or Node change. `probe c1-wait`, a pause with no processor time, longer than
the limit, inside the measure of rows 1-4. base: tests 5, fail 5 (`<script> took 5069 ms`, `took 1725 ms`, `took 3865 ms`,
`50k removals took 2915 ms`); head: tests 5, pass 5.

C2: PASS, carried from a94586b: no source, test or Node change. `probe c2-scan@head`, the product call reads its input again
and again for 1.5 times the limit: fail 5 of 5 (`<script> took 4813 ms of processor time (10900 ms elapsed), the limit is
3000 ms of processor time`, `50k removals took 3125 ms ...`). `probe c2-burn`: base fail 5, head fail 5.
`probe c2-helper@head` on the 12 files of section 1: tests 213, pass 176, fail 37, all 37 "of processor time", at least one
in each file. The rescan sits at the entry of the product call, in memory, not in `src/`.

C3: PASS, carried from a94586b: no source, test or Node change. `probe c3-slow` (the code slower than the old limit): base
fail 4 of 4, head pass 4 of 4. `probe c3-long` (the code waits for the longer timeout): head fail 4 of 4 (`it does not wait
for the whole timeout`, `timed out waiting for the results, with no wait on the 30 s process timeout`); base fail 4 of 4.

C4: PASS, carried from a94586b: no source, test or Node change. `probe c4-delay` (JAR file data 300 ms late): base fails
(`the third diagram waits while 2 processes run`, actual `[]`), head passes. `probe c4-three` (three render slots): head
fails, actual `['a','b','c']`; base fails too.

C5: PASS, carried from a94586b: no source, test or Node change. `probe c5-turns` (the renders held for 2000 turns of the
loop): base fails (0 content patches, 1 expected), head passes. `probe c5-none`: head fails (`timed out waiting for: the
deferred render arrives once the editor closed`). `probe c5-two`: head fails (actual 2, expected 1). The base fails both.
A 600 ms real delay (`c5-delay600ms-*.log`) did not fail the old test on this loaded machine (base and head pass): the PR's
row 6 figure is r1's observation and depends on the machine.

C6: PASS, carried from a94586b: the test and the page code are unchanged; probe run on Chromium 160, not repeated on 161
(the test itself passes on the new one in CI `viewer-graph` at 0a076aa). `probe c6-late` (the thread message reaches the
frame 3 s late): base fails (`example 1: the thread t_1a2b3c4d has no highlight on the page`), head passes (104 s), its
negative `assert.match` cases included.

C7: PASS for the move of the build and the loaded figure, idle figure UNVERIFIED, carried from a94586b: the harness is
unchanged; the figure was taken before the shiki and vega bumps. `test/page/standaloneFrameHarness.ts` users call
`before(() => { builtAssets(); })`. `probe c7-time@head`: `asset build took 81771 ms` at 100 % load, the test itself
25 383 ms, passed. r1 measured 124 to 455 s for the build alone. Idle: a 20 s sample at the end of that pass gave
`load 100 % over 20 s, logical processors 16`, so no idle time could be taken; `pr-body.md` says none was.

C8: PASS, carried from a94586b: the waits are unchanged; a page policy blocking a script without its nonce is standard
browser behaviour, not re-run on Chromium 161. Rows 9-10, `probe c8-blocked@head` (page scripts lose their nonce, the
page's policy blocks them): fail 6 of 6 after 30 or 60 s with `The page held: {"readyState":"complete",...,
"widthAttribute":null,"figures":[],"heard":[... violates the following Content Security Policy...]}`. Row 11,
`probe row11-time`, back to back under load: base 66.1 s, head 27.7 s. Rows 9, 10, 12, 13 are listed in `pr-body.md` as
not reproduced, with runs, load and leads. The step report of the new `testSteps` showed on the real timeout of C9:
`Steps of "a selection that ends ...", the last one unfinished: ...`.

C9: PASS, carried from a94586b: load series not repeated (this pass's brief); measured on Chromium 160 and shiki 4.6.1, not
measured under load on 161 and 4.8.1. `node work/scratch/verify-series.cjs work/scratch/series-results.jsonl <minutes>
<group>...`, summed by `node work/scratch/series-summary.cjs work/scratch/series-results.jsonl`.
`STUDIO_REQUIRE_CHROMIUM=1`, 16 logical processors, machine already at about 100 % from other work, plus 8 busy processes
(own end deadline, stopped by handle; `busy processes started 64, still alive 0`). One series at a time. Load 99-100 %.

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

Row 11: runs 1 to 13 passed; run 14 ended with `test timed out after 120000ms` (other tests of that run up to 160 s); its
steps show two page openings of 42.7 s and 41.5 s: slow under this load, no wait that never ends. The criterion (5 of 5) is
met. Rows 9, 10, 12, 13: not run by me; C9 allows "or are listed under C8", and `pr-body.md` lists them. The case "change
the frontmatter" of the "math" equality runs is a todo on the base too and fails as one. Run 1 of rows 1-6 ran the nine
whole files (141 tests, all passed); runs 2 to 20 the named tests only.

C10: PASS (0a076aa). `gh run download 51861017048` (headSha 0a076aa7, success) into `work/scratch/ci-head-0a076aa`, then
`node work/verifier/c10-names.cjs work/scratch/ci-base work/scratch/ci-head-0a076aa`: equality 1-4 (24, 100, 98, 113),
static-unit 8277, static-windows-unit 8277, viewer-graph 57: in each, same states, `only in base 0; only in head 0`.
No limit raised, no skip or retry added (carried from a94586b: the CR's commit is unchanged).

C11: PASS (0a076aa). `gh pr checks 807`: checks, embed, equality (1-4), report, security, static, static-unit,
static-windows, static-windows-unit, viewer-graph, visual, visual-2, visual-3, visual-4, visual-scope: pass; integration,
acceptance, perf, stress and release jobs: skipping. PR `CLEAN`, `MERGEABLE`, base c1884361. Job `static` runs the steps of
`just check` less `check-secrets` (`check: passed`; `security` runs detect-secrets). Local `just check` was run at a94586b1
(`work/just-check-a94586b1.log`, `exit 0`), not again at 0a076aa. No long gate is configured.

C12: PASS, carried from a94586b: the rebase changes no row. The thirteen rows of `work/pr-body.md`, read against
`work/coder/r1.md` and `r2.md`: each row states what those notes prove (row 8 124-455 s; rows 9-10 run counts and load;
row 11 43.2 s before, 6.7 s after; row 12 once per file, slowest 8.6 s; row 13 38 to 56 s). Row 6's "600 ms delay fails the
old test only" is r1's run, not repeatable here (C5).

C13: PASS (0a076aa). `GFM-013` S7 and `REVIEW-021` S7 say "of processor time", values unchanged; dated entry in
`requirements/tiers/log.md` (carried from a94586b: files unchanged). `requirements-lint` at this head, CI job `static`:
`check: requirements-lint passed (150.3 s)`; its log: `0 files would change`, `108 StRS checked, 743 SwRS citations, all
valid`, `740 requirements checked, 2 warnings` (title lengths of EDIT-139 and EDIT-140, not of this CR).
