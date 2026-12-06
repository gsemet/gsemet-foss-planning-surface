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

(Verdict of the code pass at e0349df: VERIFIED. Superseded by the description pass below.)

## Description pass on the posted body (e0349df, the closing)
Body read with `gh pr view 612 --json body,title,headRefOid` (headRefOid e0349df33035c778ab5921c0b019b04a5c7191a8, draft).
Description only; no code evidence re-run. It reads the body again, more strictly than "PR description (e0349df)" above.

Failed claims (body edits only, no code change):

- D1, Deliverables: "Each score, as printed and written to `out/reports/perf/kpi.md`:" followed by one-line scores.
  `test/integration/perfKpiCampaign.ts`: `describe()` prints those lines; `writeScores()` writes `kpi.md` from
  `markdownTable()`. `cat evidence/kpi-47699635701.md`: a heading, a commit/run/CPU line and a table
  `| KPI | Path | Median (ms) | Maximum (ms) | Ratio | Result | Samples |`. The lines shown are not in `kpi.md`.
  Fix: "as printed in the job log; `kpi.md` holds the same figures as a table".
- D2, Changes: "The perf launches write under `out/reports/perf/` only".
  `test/reportPaths.ts`: `PERF547_REPORT = <reports>/probe/perf-547.json`; `test/integration/perf547.ts:143` writes it;
  justfile `ci-perf` removes it, launches, copies it to `perf/runs/run-$launch.json`;
  `cat evidence/perf-artifact-listing-47699635701.txt` lists `probe/perf-547.json`. "only" is false.
  Fix: "The perf launches leave the integration, acceptance and visual reports alone: their files go under
  `out/reports/perf/`, and the measure's own report stays in `out/reports/probe/perf-547.json`".
- D3, Known gaps: "Real-window `ci-perf` and `just preflight` cannot run on the Windows development machine".
  `just preflight` ran and passed there at e0349df (work/gates/preflight-e0349df.log; the body's own Test plan says so);
  only its real-window stages are skipped. "CI prove them" does not hold for the Linux/macOS preflight comparison:
  stubbed test only (test_workflows.py), `grep -n "just preflight" .github/workflows/ci.yml` gives nothing, so no CI job runs it.
  The earlier pass noted the first half as "not a failure"; as a stated fact it is false.
  Fix: "The real-window stages (`ci-perf`, and `preflight`'s comparison on Linux and macOS) cannot run on the Windows
  development machine: CI runs `ci-perf`; the preflight comparison is proved by stub-based tests only. No real run has
  gone over a maximum: that verdict is proved on prepared reports."

Held:
- Sections of `.github/PULL_REQUEST_TEMPLATE.md` all present and in order, Deliverables with a flowchart, grade 3
  explained, Autonomous decisions present (no continue-on-error: coder/r1.md; timeouts: ci.yml 745, 771), Claude Code
  line last, no image, title a Conventional Commit.
- Internal ids: none. "issue #547" is a public GitHub issue (`gh api repos/gsemet/markdown-okf-schema-studio/issues/547`:
  closed, not a PR); run ids are forge run ids; no role name as doer.
- Impacts: "No change for users of the extension" with the maintainer impact.
- Calibration table and CPU models: `cat <S>/artifacts-<run>/perf/kpi.md` for 47680158592, 47680166332, 47680174332 match the body;
  maximums 40 / 1170 and ratios in perfKpi.ts; durations carried from the sections above.
- Heavy run 47699635701: `gh run view` headSha e0349df, success, perf, integration (1)(2), acceptance, stress (1)(2)
  success; kpi.md 17.5/40 ratio 0.44, 461.7/1170 ratio 0.39. `gh pr checks 612`: the listed checks pass.
- Local gates and Review box: preflight-e0349df.log; `chantier log CR-518` "r4 approved at 5f833a94..., committed as
  e0349df3" and the conflict moves approved.
- `tag-release` needs `perf` (ci.yml 963); `checks` needs (ci.yml 934) does not.

No background task was started by this pass.

NOT VERIFIED

## Second description pass on the reposted body (e0349df, supersedes the one above)
`gh pr view 612 --json body,title,headRefOid`: headRefOid e0349df33035c778ab5921c0b019b04a5c7191a8, equal to
`git rev-parse HEAD` and `git ls-remote origin <branch>`; `git status --porcelain` empty.
`diff` of work/pr-body.md and the posted body: one trailing blank line only. Description only; no code evidence re-run.

- D1 fixed (e0349df). Body: lines "as printed in the job log", `kpi.md` "the same figures as a table".
  `gh run view 47699635701 --log | grep "comment-...: median"`: "comment-selection: median 17.5 ms, maximum 40 ms,
  ratio 0.44 (met) [42 samples]", "comment-create: median 461.7 ms, maximum 1170 ms, ratio 0.39 (met) [27 samples]".
  `cat evidence/kpi-47699635701.md`: a table with the same medians, maximums, ratios, results and sample counts.
- D2 fixed (e0349df). Body: reports under `out/reports/perf/`, the scenario's raw report under `out/reports/probe/`.
  test/reportPaths.ts: launch root `perf/runs/launch-<k>`, PERF547_REPORT `probe/perf-547.json`;
  `cat evidence/perf-artifact-listing-47699635701.txt`: only `perf/...` and `probe/perf-547.json`.
- D3 fixed (e0349df). CONTRIBUTING.md 29-31 and justfile `preflight`: real VS Code stages run on Linux and macOS only,
  skipped on Windows. CI runs `ci-perf` (run 47699635701). Preflight comparison by stubbed test: carried from the pass
  above. "unit tests prove that failure path": test/build/perfKpi.test.ts "--enforce fails on each KPI over its
  maximum" asserts exit 1 and the OVER lines.
- "No real run has exceeded a maximum" (e0349df): `gh run view` of the branch's dispatch runs: perf success at
  d41d125, 7e4189d, b2020b7, 3fedaa5, e0349df; 8b1ae4c cancelled; the three failures at cfd1871 are the calibration
  runs, whose log says "FAILED, comment-selection has no maximum, comment-create has no maximum", none over a maximum.
- `gh pr checks 612` (e0349df): static, static-windows, security, viewer-graph, visual, visual-2, visual-3, visual-4,
  visual-scope, report, checks pass; heavy jobs skipping.
- The other statements of the body: carried from e0349df: judged "Held" in the pass above; no new unsupported claim
  found on reading the whole body. No STALE or UNVERIFIED mark, no image, no role name as doer.

No background task was started by this pass.

VERIFIED
