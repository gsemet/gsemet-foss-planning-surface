# CR-704 verification (PR #845, full pass)
Result: NOT VERIFIED (C1 to C14 hold; C15 fails in one case)
Head: 0bf3978fae274365429f811d33dbc16b60eb3e96
Failed: C15 (heading "C15"): a walk file listed first in `test:breakout` leaves the workflow tests green.
Not checkable before merge (not a failure): the published site (C2). PR description text: not judged by this pass.

Base: 1b846272f3541fd998c7fa98ca5a767a62d4823f (merge base with origin/main). `git rev-parse HEAD`, `git ls-remote` of the branch: the head above, `git status --porcelain` empty.
CI at the head: PR run 52195244761 (`gh pr checks 845`: every run job pass), heavy run 52195295282 (`gh run view`: headSha = head, success).
Logs: `gh api --allow-escape-sequences repos/gsemet/markdown-okf-schema-studio/actions/jobs/<id>/logs`, kept in work/scratch/verifier-logs/.

## C1
C1: VERIFIED at 0bf3978f. `python -I work/verifier/counts.py <worktree> 1b846272 0bf3978f`:
`base diagrams paths 18 tested 0 accepted 0`; `head diagrams paths 18 tested 18 accepted 18`.
All scopes (184 paths): gap tested 137 to 119, gap accepted 124 to 106: each 18 smaller.

## C2
C2: VERIFIED at 0bf3978f on the built site (artifact studio-site of run 52195295282). `python -I work/verifier/site_paths.py <artifact>`:
`paths 18 tested 18 accepted 18` (Accepted by: diagrams.acceptance.ts, but 005 S1 realInput/liveChart.ts, 006 S3 and 008 S3 diagrams.vsix.acceptance.ts); links point at blob/0bf3978fae27.
UNVERIFIED part: the published site (job `pages` skipped before merge).

## C3
C3: VERIFIED at 0bf3978f. Job visual-3 log of both runs: the 18 walks of diagrams.test.ts listed with a check mark, suite totals `tests 48, pass 48, fail 0, skipped 0`.
Walk times (heavy run, ms): 001 S1 3527, S2 377; 002 S1 1802, S2 1713; 003 S1 3747; 004 S1 521, S2 520; 005 S1 2157, S2 1747; 006 S1 1918, S2 1710, S3 524; 007 S1 969, S2 738, S3 1249; 008 S1 1935, S2 321, S3 514.
The Windows local skip of the JAR walk: `t.skip(found.missing)` in the walk; conflict-resolver note: `npm run test:walks: 47 pass, 0 fail, 1 skip (no JAR)`.

## C4
C4: VERIFIED at 0bf3978f, on the recorded break runs the brief names, plus one case run here.
Recorded: work/coder/r1.md (14 walks) and r2.md (002 S1, 006 S1, 006 S2, 008 S1): 18 of 18 walks, each with its break in src/ and what failed. Not re-run by me except the case below.
The walks changed since (`git diff c2c8cfd9 HEAD -- test/walks`): the JAR walk got stricter, the chart walk still requires dark text; no assertion removed.
One case, `bash work/verifier/probe_c4.sh <worktree> <backup>` (004 S1, watch of included files removed from the built session, then restored):
broken `fail 1`, `Timed out after 30000 ms waiting for 1 .myst-plantuml-diagram drawn ... "text of the included file..."`; restored `pass 1`; `restored: identical`.
Breaks not committed: `git diff 1b846272 HEAD -- src` holds only the two fixes of C13.

## C5
C5: VERIFIED at 0bf3978f (run part). Run 52195295282: acceptance (diagrams) success 138 s; integration (1) 534 s, (2) 525 s, (3) 254 s success; integration (2) log `passed: real-input/live-chart`.
acceptance (diagrams) log: `STEP done` for 15 paths diag-001-s1 to diag-008-s2 (no `PATH FAILED`), `installed-diag-006-s3`, `installed-diag-008-s3`, `ACCEPTANCE passed` for both files; with live-chart, the 18 walks.
Limits in ci.yml: job 12, step 7 minutes, set from run 52141737466 (ci.yml comment). The description's link and times: not judged.

## C6
C6: VERIFIED at 0bf3978f, both columns. visual-3 and acceptance (diagrams) logs:
`diag-003-s1: java /usr/lib/jvm/temurin-25-jdk-amd64/bin/java, JAR /usr/share/plantuml/plantuml.jar, version PlantUML version 1.2020.02`; `diag-003-s1: 3 starts, at once: 1, 2, 2`.
Both walks assert 3 headless starts of that JAR, at most 2 at once, each picture's own text and a source other than the built-in engine's (read in the two files); both passed.

## C7
C7: VERIFIED at 0bf3978f. acceptance (diagrams) log: `deleted /tmp/studio-678ba3ea-x-EjN0wo/gaetansemet.markdown-okf-schema-studio-1.18.0/out/bundle/excalidrawPreview.js`, and the same folder's drawioPreview.js; both steps passed.
diagrams.vsix.acceptance.ts `removeEngine` asserts the file is outside the checkout before its only `rmSync` of an engine, on the installed folder: the checkout's out/bundle/ is not written.

## C8
C8: VERIFIED at 0bf3978f, both columns. Walks 006 S1 and 008 S1 (diagrams.test.ts) and `drawsExcalidrawScenes`, `drawsDrawioDiagrams` (diagrams.acceptance.ts) assert no worker, no violation, no outside request, then make a refused image, an outside request and a worker on purpose and require each recorder to see them (`proveRecorders` / `prove()`, read). All four passed in the logs of C3 and C5.

## C9
C9: VERIFIED at 0bf3978f (markers). `counts.py`: base `SwRS 48 scenarios 208 unmarked 31` (the spec's 31), head `48 scenarios 208 unmarked 0`: no scenario removed.
check-markers passed in work/conflict-resolver-check.log. Table of the 31 and of markers corrected: work/coder/r1.md. The description's table: not judged.

## C10
C10: VERIFIED at 0bf3978f. `git diff 1b846272 HEAD -- test/integration/realInput/liveChart.ts`: additions only around the former body (renamed, unchanged), SwRS markers kept. integration (2) `passed: real-input/live-chart`; its artifact holds diagrams/r01-live-chart-hover.png.
Look, opened once: VS Code development window of a CI runner with the live chart; no username, no home folder. Copy: work/verifier/evidence/r01-live-chart-hover.png.

## C11
C11: VERIFIED at 0bf3978f. work/conflict-resolver-check.log, first line `check: format passed (4.3 s)`, ends `check: passed` (check-markers and requirements-lint passed); handoff note `before push at 0bf3978: just check, requirements-ids-check, check-no-merge-commits: pass`.
CI static and static-unit pass at the head. `git diff --name-only 1b846272 HEAD`: no baseline or allowlist file.

## C12
C12: VERIFIED at 0bf3978f. `gh pr checks 845`: visual 8m29s, visual-2 5m8s, visual-3 5m18s, visual-4 5m39s, all pass; heavy run: 492, 320, 290, 369 s. All under 9 minutes.
visual-3 before: 275 s (`gh run view 51828128037`, main ac9561e8). Walk times: C3. The description's figures: not judged.

## C13
C13: VERIFIED at 0bf3978f as amended. `git diff 1b846272 HEAD -- src`: src/page/modules (theme button and fast switch, one shared `watchPreviewTheme`) and plantUmlRenderer.ts (`-Djava.awt.headless=true`): the two approved fixes, nothing else. Both have a CHANGELOG line and unit tests; rows DIAG-003 S5, DIAG-044 S5, DIAG-016 S1 say what the code does.
`counts.py`: `exemptions []`; `git diff --stat` of requirements/tiers/strs: empty.

## C14
C14: VERIFIED at 0bf3978f. acceptance (diagrams) log: `Run just dev-ci plantuml`, `dev-ci: Ubuntu package plantuml 1:1.2020.2+ds-6build1`, `/usr/share/plantuml/plantuml.jar` (the JAR of C6), no `playwright install`. acceptance (trust-security) log: `just dev-ci` only, no PlantUML install.
`bash work/verifier/probe_c15.sh <worktree> 0bf3978f... <new folder>`: control `2 passed`; set-up removed from diagrams `1 failed`; set-up given to every group `2 failed`.
`git diff 1b846272 HEAD -- .github justfile`: no added download address; the constitution is not in the diff.

## C15
C15: FAILED at 0bf3978f, in one of its three cases. Same probe, `pytest test/build/test_workflows.py -k table_breakout` on copies:
control `5 passed`; `test:walks` removed from ci-visual `2 failed`; walk file appended to `test:breakout` `5 failed`;
walk file inserted first in `test:breakout` (after `node-test.mjs breakout `): `5 passed`.
Cause: the only guard is `scripts["test:breakout"].endswith(...)` (test_workflows.py:387); visualScope.test.ts takes breakout files as bundle entries only and covers walk files already (read), so it cannot fail either.
The head itself is right (`test:breakout` names no file of test/walks/); the guard is the base's, not changed by the CR. One assertion closes it, e.g. `"out/test/walks" not in scripts["test:breakout"]`.
Holding: missing scope path fails (`assert.deepEqual(uncovered, [])` over every walk entry, read; static-unit pass); `git diff 1b846272 HEAD -- .github/workflows/ci.yml`: same jobs and triggers, only the acceptance job's matrix, limits and set-up steps and two comments or descriptions.

## Look
Images opened: the one of C10. No image published by this pass besides that copy.
