# CR-518 verification

Head: e0349df33035c778ab5921c0b019b04a5c7191a8

Second verification. The first judged 3fedaa5 and gave NOT VERIFIED for one finding (F1). `git rev-parse HEAD` is
e0349df; `git status --porcelain` empty before and after; the pushed branch and PR 612 `headRefOid` are the same SHA;
base = origin CR-552 branch at 0f18d935; PR draft, MERGEABLE, CLEAN.
`<S>` = work/scratch of this CR.

## The move 3fedaa5..e0349df (e0349df)
`git range-diff 3fedaa5~2..3fedaa5 0f18d935..HEAD`

    1:  e0ada329 = 1:  1193bad2 ci: measure selection and comment creation times in a heavy job
    2:  3fedaa5d = 2:  5f833a94 ci: set the performance maximums from three CI runs
    -:  -------- > 3:  e0349df3 docs: state the exit code of a refused performance launch argument

`git patch-id --stable` is equal for each pair (1d2c696b..., 87a9c160...). e0349df changes one line of CORE-076.
`git diff --stat 7b5f1c8b 0f18d935` (base move): requirements/tiers/log.md, LIFE-173, TRUST-005, src/session
(blockEditState.ts, blockEdits.ts, editWaits.ts, previewSession.ts), test/session/saveCommand.test.ts. No ci.yml,
justfile or perf file. `git diff --stat 3fedaa5 HEAD -- .github justfile test/shared test/integration test/build`: empty.

## F1 fixed (e0349df)
`grep -n "exit 1\|exit 2" .../SwRS-MDOKFSTUDIO-CORE-076.md`: line 242 (`--perf-only` / `--launch` refusals) says "exit 1".
After `npm run compile`, `node out/test/integration/run-tests.js <args>; echo $?`:

    --perf-only --launch 9          => 1
    --perf-only --launch 1 --part 1 => 1
    --launch 1                      => 1

`ls out/reports` afterwards: no `e2e`, no `perf`.
Not the CR's: line 206 says "exit 2" for `--part` refusals of `ci-integration`/the launcher; the same text is on the base
(`git show 0f18d935:...CORE-076.md`, line 201). Not judged, not changed here.

## Requirements, tests, coherence on the new base (e0349df)
`just requirements-lint`: exit 0; "0 indexes would change", "0 requirement OKF projections would change",
"0 files would change", "99 StRS checked, 658 SwRS citations, all valid", "97 StRS checked, all parse".
`just check-markers`: "13 companion file(s), 485 in-force SwRS marked, 12 files on the marker baseline".
`node --test out/test/build/{runnerArgs,perfLaunch,perfKpi,reportPaths}.test.js`: 31 pass, 0 fail.
`uv run --no-sync python -m pytest test/build/test_perf_workflows.py test/build/test_workflows.py -q`: 142 passed.
justfile 653-678 (`ci-perf`) and 722-752 (`preflight`: Windows skip line, `just ci-perf compare` off Windows);
ci.yml: `perf` job at 736, `tag-release` needs and tests `perf` (963-1014). test_workflows.py:634-663 checks with a
stubbed `just` that preflight calls `ci-perf compare`.

## Heavy dispatch at the head (e0349df)
`gh run view 47699635701 --json headSha,event,conclusion,jobs`: workflow_dispatch, headSha e0349df33035...91a8, attempt 1,
success; perf, integration (1), integration (2), acceptance (trust-security), stress (1), stress (2), visual x4, report,
gallery, checks: success; tag-release, release, pages, release-check, toc-loop skipped.
`find <S>/artifacts-47699635701`: perf/kpi.json, perf/kpi.md, perf/runs/run-1..3.json, launch-1..3, probe/perf-547.json;
`find ... -name integration-manifest.json -o -name 'campaign-*.json'`: no output.
evidence/kpi-47699635701.md is identical (`diff`) to the artifact's kpi.md: commit e0349df, comment-selection
17.5 / 40 ms, ratio 0.44, 42 samples, met; comment-create 461.7 / 1170 ms, ratio 0.39, 27 samples, met.

## PR checks (e0349df)
`gh pr checks 612`: static, static-windows, security, viewer-graph, visual, visual-2, visual-3, visual-4, visual-scope,
report, checks: pass; perf and the other heavy jobs: skipping.

## Local gate (e0349df)
work/gates/preflight-e0349df.log (first line `rm -rf out .artifacts`, so not a `chantier gate` log):
"check: passed", "ci-static: passed", "security-scan: passed for commit e0349df33035c778ab5921c0b019b04a5c7191a8
(blocking findings 0, failures 0)", "ci-security: passed", "preflight: visual, viewer-graph, integration, acceptance,
perf, report and gallery stages skipped on Windows; CI runs them". `chantier handoff CR-518` still shows
"[ ] long gate passed" (no gate named in chantier.yaml): for the Driver, not a claim of the CR.

## Carried
- carried from 3fedaa5: calibration and maximums 40 / 1170 ms (perfKpi.ts, REVIEW-231, calibrate output): patch
  unchanged, the base move touched no file of the proof. Run durations read again at e0349df: `gh run view` of
  47680158592, 47680166332, 47680174332, perf job 5.18, 6.08, 4.95 min on cfd1871e ("5 to 6 minutes").
- carried from 3fedaa5: campaign verdicts through the exported `run` (under 0; over with --enforce 1; over without 0;
  missing run report 1): perfKpiCampaign.ts and perfKpi.ts unchanged.
- carried from 3fedaa5: `just ci-perf bogus` exit 2, locked screen exit 3: justfile unchanged.
- carried from 3fedaa5: REVIEW-231 `proposed`, StRS authored text unchanged, `perf-547` job removed, `perf_calibrate`
  absent from ci.yml: patch unchanged.

## PR description (e0349df)
`diff <(tr -d '\r' < work/pr-body.md) <(gh pr view 612 --json body -q .body | tr -d '\r')`: one trailing blank line only.
Template sections in order plus "Autonomous decisions" and "Known gaps"; grade 3 explained; Deliverables has a
flowchart; no image; title a Conventional Commit; no `issue:` line in the intent, so no `Fixes`.
- Changelog "No user-facing change": `git diff 0f18d935..HEAD -- src CHANGELOG.md` adds three comment lines
  (`@implements_req REVIEW-231`) and nothing else.
- Tests "fail on the previous code": `git cat-file -e 0f18d935:<f>` says perfKpi.ts, perfKpiCampaign.ts, perfLaunch.ts
  are absent on the base (their tests cannot build there). Shown by absence; the tests were not run on the base.
- Review box: `chantier log CR-518`: "r4 approved at 5f833a94..., committed as e0349df3"; earlier "move
  b2020b7..3fedaa5 (conflict) inspector approved at 3fedaa5".
- Local gates, CI green, heavy run and ratios: the sections above.
Notes, not failures:
- Known gaps says "`just preflight` cannot run on the Windows development machine"; it does run there, static and
  security stages only (as the Test plan line says). Better: "the real-window stages of `just preflight`".
- Impacts says "No change for users of the extension", not the guideline's words "No visual change".

## Not shown from this Windows machine
`ci-perf` in a real window (CI run only), the Linux/macOS preflight comparison (stubbed test only), a real exceeded
maximum (prepared reports and stubs only).

No background task was started by this pass.

VERIFIED
