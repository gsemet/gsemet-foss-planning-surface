# CR-518 verification

Head: 3fedaa5dcf7495ff81a2780eac008cb960c46c4c

First verification. Every claim below was judged at 3fedaa5 (`git rev-parse HEAD`; `git status --short` empty).
`<S>` = work/scratch of this CR. Commands ran from the worktree after `npm run compile`.

## Failed

### F1. CORE-076 S14 states an exit code the launcher does not give (3fedaa5)
`requirements/tiers/swrs/rendering-core/SwRS-MDOKFSTUDIO-CORE-076.md` line 242, row "`--perf-only` with a scope flag,
`--part`, ... `--launch` ... with a value other than 1, 2 or 3": outcome "a usage error that names the argument, and
**exit 2**; nothing runs".

Command: `node out/test/integration/run-tests.js <args>; echo $?`

    --perf-only --launch 9                 => exit 1
    --perf-only --launch 1 --part 1        => exit 1
    --perf-only --launch 1 --trusted-only  => exit 1
    --launch 1                             => exit 1
    --perf-only --launch 1 --launch 2      => exit 1

The error is an uncaught `Error: --launch needs 1, 2 or 3, got "9".` from `parseRunnerArgs`. The test marked
`@tests_req SwRS-MDOKFSTUDIO-CORE-076#S14` (test/build/runnerArgs.test.ts:226-232) asserts `result.status === 1`, so the
requirement and its own test contradict each other. 03-change-spec.md (lines 205-208) asks for a refusal with a line
naming the reason, before any manifest, and names no exit code: the behaviour matches the specification, the SwRS text is
wrong. Fix: the S14 row says exit 1 (or the launcher exits 2 and the test follows). The refusal itself and "nothing
runs" hold (after the five commands `ls out/reports` has no `e2e` and no `perf`).

## Held

### 1. Calibration and maximums (3fedaa5)
`node out/test/integration/perfKpiCampaign.js calibrate <S>/artifacts-47680158592/perf/kpi.json <S>/artifacts-47680166332/perf/kpi.json <S>/artifacts-47680174332/perf/kpi.json` (exit 0)

    run 47680158592 EPYC 9V74; 47680166332 EPYC 7763; 47680174332 EPYC 9V45
    comment-selection: run medians 17.9, 17.25, 17.75 ms, pooled median 17.65 ms, proposed maximum 40 ms, margin 2.27, headroom 2.23
    comment-create: run medians 549.6, 868.7, 448.1 ms, pooled median 584.5 ms, proposed maximum 1170 ms, margin 2, headroom 1.35

Same numbers in test/shared/perfKpi.ts (lines 39-42; `maximumMs: 40` line 50, `maximumMs: 1170` line 57),
SwRS-MDOKFSTUDIO-REVIEW-231 lines 58-59 and the PR body table. The commit of the three runs (cfd1871e) was not re-read from the forge.

### 2. Heavy dispatch at the head (3fedaa5)
`gh run view 47694425299 --json headSha,event,conclusion,jobs`: workflow_dispatch, headSha 3fedaa5dcf74...c46c4c, success;
`perf`, `integration (1)`, `integration (2)`, `acceptance (trust-security)`, `stress (1)`, `stress (2)`, `checks`: success.
`find <S>/artifacts-47694425299`: perf/kpi.json, perf/kpi.md, perf/runs/run-1..3.json, perf/runs/launch-1..3/;
`find -name integration-manifest.json -o -name 'campaign-*.json'`: no output.
evidence/kpi-47694425299.md: commit 3fedaa5, 17.5/40 ms ratio 0.44 (42 samples), 809.9/1170 ms ratio 0.69 (27 samples), both met.
Only one acceptance shard exists in the job list (`acceptance (trust-security)`).

### 3. Campaign verdicts (3fedaa5)
`node -e` calling `run(args, io)` of out/test/integration/perfKpiCampaign.js with `PERF_KPIS` and a `perfRoot` in the
session scratchpad holding prepared run reports (the CLI has no folder argument, so this is the exported entry, not the
`node ... .js` command line):

    under, --enforce:  perf KPI: all 2 KPIs within their maximums                      exit 0
    over,  --enforce:  comment-create: median 2000 ms, maximum 1170 ms, ratio 1.71 (OVER)
                       perf KPI: FAILED, comment-create 2000 ms > 1170 ms              exit 1; kpi.json, kpi.md written
    over,  no flag:    ratio 1.71 (OVER (CI maximum))                                  exit 0; kpi.json, kpi.md written
    run-2 missing:     perf KPI: perf launch 2: the run report ...\runs\run-2.json is missing   exit 1; no kpi file

### 4. Refusals (3fedaa5)
`just ci-perf bogus`: `ci-perf: MODE must be enforce or compare, got "bogus"`, exit 2.
`STUDIO_SCREEN_LOCKED=1 just ci-perf`: "screen locked ... prove the branch in CI at once: gh workflow run ci.yml --ref <branch> -f heavy=true", exit 3.
`run-tests.js --perf-only --launch 9`: refused, no `out/reports/e2e` or `perf` afterwards (exit code: see F1).
`node --test out/test/build/runnerArgs.test.js out/test/build/perfLaunch.test.js`: 18 pass, 0 fail.

### 5. ci.yml (3fedaa5)
Lines 736-785: `perf: needs: release-check`, `if` identical to `stress` (`!cancelled() && ((dispatch && inputs.heavy) ||
release-check success)`), job timeout 13, step timeout 11, `just ci-perf`, upload `e2e-perf-attempt-<n>`.
Lines 963-1014: `tag-release` needs `perf` and tests `needs.perf.result == 'success'`. Line 934: `checks` needs no `perf`.
`grep -rn perf_calibrate`: only CONTRIBUTING.md:566 (the recalibration procedure) and test/build/test_perf_workflows.py; none in ci.yml.
`grep -rn 'perf-547\|ci-perf-547' .github/workflows`: no output; justfile mentions only the scenario and its report file.

### 6. Requirements (3fedaa5)
`just requirements-lint`: finished, exit 0 (99 StRS, 658 SwRS citations valid; 97 diagrams parse).
`just check-markers`: "13 companion file(s), 485 in-force SwRS marked, 12 files on the marker baseline", exit 0.
CORE-076 S14 (line 233) covers the perf job (one wrong row, F1). REVIEW-231: `req_lifecycle: proposed` (`status: stable`
is the generated projection, as on its siblings). `git diff <base>..HEAD -- requirements/tiers/strs`: only the
`derived_by` entry and the generated link line for REVIEW-231; authored text unchanged.

### 7. PR CI (3fedaa5)
`gh pr checks 612` (headRefOid 3fedaa5...): static, static-windows, security, viewer-graph, visual, visual-2, visual-3,
visual-4, visual-scope, report, checks: pass; perf and other heavy jobs skipping.

### PR description (3fedaa5)
`diff <(tr -d '\r' < work/pr-body.md) <(gh pr view 612 --json body -q .body | tr -d '\r')`: only one trailing blank line;
the forge matches. Template sections present and in order (plus "Known gaps"), grade 3 explained, Deliverables has a
flowchart, Impacts states no change for users, no CHANGELOG diff and the box says so, title is a Conventional Commit,
PR is a draft, boxes unchecked. Notes, not failures: no CR number in the body; it names the removed `perf-547` job (a CI
job name); Impacts says "No change for users" rather than the guideline's words "No visual change".

## Gate
No long gate pass at this head: the last log is work/gates/preflight-b2020b7.log (older head), and `$CHANTIER handoff CR-518`
shows "[ ] long gate passed". Not run here: the verdict is already NOT VERIFIED and the head moves with the fix and the
coming restack (handoff note: stacked on CR-556). `just check` at 3fedaa5 is a resolver note only, not proof.

## Not shown from this Windows machine
`ci-perf` in a real window, the preflight comparison on Linux/macOS, a real exceeded maximum in CI.

## Incident of this verification
While probing, `node out/test/integration/run-tests.js --bogus` was run: the launcher ignores unknown flags (the parser's
fallback is the full integration run), so it started an integration run. Stopped with TaskStop (task b4dd74lhz); a process
listing for this worktree / run-tests.js then returned nothing. It had written the gitignored out/reports/e2e/
(integration-manifest.json, screenshots), which I removed; `git status --short` stayed empty. No claim rests on it.

NOT VERIFIED
