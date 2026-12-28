# CR-704 verification (PR #845, delta pass after the move onto ef8600c1)
Result: VERIFIED (C1 to C15 hold; C1, C3, C9, C11 to C15 re-judged at the head, the others carried)
Head: 6d50673c56678b91e0bd8fa54651cbe58eb30a76
open: none
Not checkable before merge (not a failure): the published site (C2). PR description text: not judged by this pass.
CI: PR run 52282757099 at this head, completed, success. No heavy run at this head; C5 to C7 and C14's log rest on 0bf3978.

Base: ef8600c118830ab5d3b579e543a60769c082f733 (main). `git ls-remote origin` gives the head and base above; `git status --porcelain` empty.
Move: `git range-diff 1b846272..ddf21772 ef8600c1..6d50673c`: 8 commits in 8. The CR's added and removed lines, old against new (`diff` of the `+`/`-` lines of both diffs), differ only in the three lists of acceptance groups that gained `code-blocks` and `gfm` from the base: ci.yml matrix, docs/how-we-test.md, project.guidelines.md. No src, walk, acceptance or test line of the CR changed.
What the base gained: three commits (GFM walks, embedded Studio editing keys, embed walk); none under the diagrams scope.

## C1
C1: VERIFIED at 6d50673. `python -I work/verifier/counts.py <worktree> ef8600c1 6d50673c`:
`base diagrams paths 18 tested 0 accepted 0`; `head diagrams paths 18 tested 18 accepted 18`.
All scopes (184 paths): gap tested 129 to 111, gap accepted 119 to 101: each 18 smaller.

## C2
C2: VERIFIED, carried from 0bf3978: the move changes no diagram requirement, marker or walk. On the built site (artifact studio-site of run 52195295282), `python -I work/verifier/site_paths.py <artifact>`:
`paths 18 tested 18 accepted 18` (Accepted by: diagrams.acceptance.ts, but 005 S1 realInput/liveChart.ts, 006 S3 and 008 S3 diagrams.vsix.acceptance.ts).
UNVERIFIED part: the published site (job `pages` skipped before merge).

## C3
C3: VERIFIED at 6d50673 (CI). Job visual-3 of run 52282757099 (`gh api .../actions/jobs/161687436653/logs`, kept in work/scratch/verifier-logs/visual-3-6d50673.log): the 18 walks of test/walks/diagrams.test.ts each listed with a check mark; suite totals `tests 52, pass 52, fail 0, skipped 0`.
The Windows local skip of the JAR walk, carried from 0bf3978 (walk unchanged): `t.skip(found.missing)`; conflict-resolver note `npm run test:walks: 47 pass, 0 fail, 1 skip (no JAR)`.

## C4
C4: VERIFIED, carried from 0bf3978: no walk and no src line of the CR changed. Recorded break runs: work/coder/r1.md (14 walks) and r2.md (002 S1, 006 S1, 006 S2, 008 S1): 18 of 18 walks, each with its break and what failed; not re-run by me except one.
`bash work/verifier/probe_c4.sh <worktree> <backup>` (004 S1, watch of included files removed): broken `fail 1`, `Timed out after 30000 ms waiting for 1 .myst-plantuml-diagram drawn ...`; restored `pass 1`; `restored: identical`.
Breaks not committed: the CR's src changes are only the two fixes of C13.

## C5
C5: VERIFIED, carried from 0bf3978: the CR's acceptance files, integration scenario and job limits are unchanged; the move adds only other groups' shards to the matrix. Run 52195295282: acceptance (diagrams) success 138 s; integration (1) 534 s, (2) 525 s, (3) 254 s success; integration (2) log `passed: real-input/live-chart`.
acceptance (diagrams) log: `STEP done` for 15 paths diag-001-s1 to diag-008-s2, `installed-diag-006-s3`, `installed-diag-008-s3`, `ACCEPTANCE passed` for both files; with live-chart, the 18 walks.
Later heavy run 52208611802 at ddf21772: success (`gh run list`; logs not read). The description's link and times: not judged.

## C6
C6: VERIFIED, carried from 0bf3978: no walk, acceptance or renderer change. visual-3 and acceptance (diagrams) logs:
`diag-003-s1: java /usr/lib/jvm/temurin-25-jdk-amd64/bin/java, JAR /usr/share/plantuml/plantuml.jar, version PlantUML version 1.2020.02`; `diag-003-s1: 3 starts, at once: 1, 2, 2`.
The bench column shows the same two lines at 6d50673 (visual-3 log of C3).

## C7
C7: VERIFIED, carried from 0bf3978: no acceptance change. acceptance (diagrams) log: `deleted /tmp/studio-678ba3ea-x-EjN0wo/gaetansemet.markdown-okf-schema-studio-1.18.0/out/bundle/excalidrawPreview.js`, and drawioPreview.js in the same folder; both steps passed.
diagrams.vsix.acceptance.ts `removeEngine` asserts the file is outside the checkout before its only `rmSync` of an engine: the checkout's out/bundle/ is not written.

## C8
C8: VERIFIED, carried from 0bf3978: no walk or acceptance change. Walks 006 S1 and 008 S1 (diagrams.test.ts) and `drawsExcalidrawScenes`, `drawsDrawioDiagrams` (diagrams.acceptance.ts) assert no worker, no violation, no outside request, then make each on purpose and require the recorders to see them (`proveRecorders` / `prove()`, read). All passed in the logs of C3 and C5.

## C9
C9: VERIFIED (markers) at 6d50673. `counts.py` of C1: base `diagram SwRS 48 scenarios 208 unmarked 31`, head `48 scenarios 208 unmarked 0`.
check-markers passed in CI static (C11). Table of the 31 and of markers corrected: work/coder/r1.md. The description's table: not judged.

## C10
C10: VERIFIED, carried from 0bf3978: liveChart.ts unchanged. Its diff with the base adds only lines around the former body (renamed, unchanged), SwRS markers kept. integration (2) `passed: real-input/live-chart`; its artifact holds diagrams/r01-live-chart-hover.png.
Look, opened once at 0bf3978 (not reopened): VS Code development window of a CI runner with the live chart; no username, no home folder. Copy: work/verifier/evidence/r01-live-chart-hover.png.

## C11
C11: VERIFIED at 6d50673 (CI). `gh run view 52282757099`: static, static-unit, static-windows, static-windows-unit success (static runs check-markers, requirements-lint and requirements-ids-check). The move adds no baseline or allowlist line to the CR (same `+`/`-` lines, see Move).

## C12
C12: VERIFIED at 6d50673. `gh run view 52282757099`: `status completed, conclusion success`, no job other than success or skipped. Job times: visual 6m51s, visual-2 5m18s, visual-3 5m46s, visual-4 6m11s: all under 9 minutes.
visual-3 before: 275 s (`gh run view 51828128037`, main ac9561e8). Walk times: visual-3 log of C3. The description's figures: not judged.

## C13
C13: VERIFIED as amended at 6d50673. The CR's src changes are line for line those of ddf21772 (see Move): the two approved fixes (theme button and fast switch in src/page/modules; `-Djava.awt.headless=true` in plantUmlRenderer.ts), nothing else (`git diff --stat ef8600c1 6d50673c`: six files under src/).
`counts.py`: `exemptions []`.

## C14
C14: VERIFIED at 6d50673 (workflow tests, matrix moved). `bash work/verifier/probe_c15.sh <worktree> 6d50673c... work/scratch/vprobe-6d50673`, on copies of the head: control `2 passed`; set-up removed from diagrams `1 failed, 1 passed`; set-up given to every group `2 failed`.
Log part carried from 0bf3978 (diagrams set-up steps unchanged): acceptance (diagrams) `Run just dev-ci plantuml`, `plantuml 1:1.2020.2+ds-6build1`, `/usr/share/plantuml/plantuml.jar`; acceptance (trust-security) `just dev-ci` only.
`git diff ef8600c1 6d50673c -- .github`: no added download address; the constitution is not in the diff.

## C15
C15: VERIFIED at 6d50673. Same probe, `pytest test/build/test_workflows.py -k table_breakout`: control `5 passed`; walk file last in `test:breakout` `5 failed`; walk file first `5 failed`, each at test_workflows.py:389 `assert 'out/test/walks' not in ...`; `test:walks` removed from ci-visual `2 failed, 3 passed`.
Carried from 0bf3978 (files unchanged): a missing scope path fails (`assert.deepEqual(uncovered, [])` in visualScope.test.ts over every walk entry, read).
`git diff ef8600c1 6d50673c -- .github/workflows/ci.yml`: same jobs and triggers; only the acceptance job's matrix, limits and set-up steps, a comment and an input description.

## Look
No new or changed image in the move; none opened or captured by this pass.
