# CR-530 verification

Head: ca022902a7cbd19c5989b137ee71d9ec84cb9608

PR: https://github.com/gsemet/markdown-okf-schema-studio/pull/571 (draft), base `chantier/batch-11/cr-529-fix-the-hol-scan-findings-and-add-a-secu` (91dfe7dd). The card printed base cr-528 by mistake; the PR base is the reference.
Heavy run: https://github.com/gsemet/markdown-okf-schema-studio/actions/runs/46800303172 (workflow_dispatch heavy=true, attempt 1, head_sha ca022902a7cbd19c5989b137ee71d9ec84cb9608, success). Pre-split reference: run 46719912413 (push, `main` 0e7bcf5f).
Scratch (downloads, logs): `work/scratch/artifacts-46800303172/` (`logs/`, the three artifacts). Copies that prove a claim: `work/verifier/evidence/`.
Nothing was dispatched, re-run or written on the forge; every `gh` call was a GET.

Verdict summary: all claims below hold at ca022902 except claim 6, UNVERIFIED (no GitHub sentence found; no dispatch made, as ordered).

## Claim 1: the new and changed tests pass at ca022902; bad PART and SHARD are refused

Judged at ca022902a7cbd19c5989b137ee71d9ec84cb9608, in the CR-530 worktree (`git rev-parse HEAD` = that SHA, `git status --short` empty; `node_modules` and `.venv` exist there).

```text
$ uv run --no-sync pytest test/build/test_ci_parts.py test/build/test_workflows.py test/build/test_select_e2e_run.py -q
178 passed in 37.23s
$ npm run compile        (tsc -p ., exit 0, no output)
$ node scripts/node-test.mjs unit out/test/build/runnerArgs.test.js out/test/build/stressPlan.test.js out/test/build/hangWatchdog.test.js out/test/build/mergeIntegrationParts.test.js out/test/build/selectAcceptanceAttempts.test.js
(exit 0)  tests 56, pass 52, fail 0, skipped 4
```

Full node output: `work/verifier/evidence/node-unit-tests.txt`. Passing lines from it:

```text
mergeIntegrationParts: both parts passed ... scope all, from the earliest start to the latest end
                       a failed part fails the run and is named with its attempt
                       a missing part fails the run and is named
                       a part keeps its newest attempt, compared as a number
                       attempt 2 of a part without a report beats its attempt 1: the run fails
                       the single-artifact layout reads its part from the manifest
                       under a pinned run id the campaign is aligned on the earliest part
                       parts of two runs or two revisions are not one run
runnerArgs:  --part 1 and --part 2 select one part of the full integration run
             a --part the launcher cannot honour is refused, naming the argument
             the launcher process refuses an unknown part at once
             parts 1 and 2 together are the full integration run, in its order, with no launch twice
stressPlan:  the two stress shards of the default plan together are the unsharded plan, with no scenario twice
             the stress shards of a narrowed plan, on-demand names included, together are the narrowed plan
             the Restricted Mode stress window belongs to shard 2 only
             an invalid STUDIO_STRESS_SHARD fails before any window opens, naming the variable
             each stress shard keeps the default rounds, and its launch deadline is at most the unsharded one
```

The 4 skipped are the hangWatchdog tests, skipped on Windows by the repo's own marker: "the hang watchdog reads the process list with ps, which Windows lacks" (not the CR's; they run in CI `static`, green on the PR run 46800274958 and the heavy run).

Refusals (on Windows the screen check `_require-unlocked-screen` passed first; it is not locked here):

```text
$ just ci-integration 3
usage: just ci-integration [1|2]; got '3'
error: recipe `ci-integration` failed with exit code 2
exit 2
$ just ci-stress 11 3
ci-stress: SHARD must be 1 or 2 (or empty), got 3
error: recipe `ci-stress` failed with exit code 2
exit 2
```

Both texts are those of the specification. The "still stops on a locked screen" case is covered by `test_ci_parts.py` (in the 178 passed), not run by hand.

Result: holds.

## Claim 2: heavy run 46800303172, each leg and gate job green at ca022902

Judged at ca022902a7cbd19c5989b137ee71d9ec84cb9608.

```text
$ gh api repos/gsemet/markdown-okf-schema-studio/actions/runs/46800303172 --jq '{status,conclusion,event,head_sha,run_started_at,updated_at,run_attempt}'
completed success workflow_dispatch ca022902a7cbd19c5989b137ee71d9ec84cb9608 2026-12-02T03:08:09Z -> 2026-12-02T03:25:23Z attempt 1
$ gh api --paginate .../runs/46800303172/jobs --jq '.jobs[]|[.name,.conclusion,.head_sha[0:8],.started_at,.completed_at,.runner_id]|@tsv'
integration (2)             success ca022902 03:09:48 -> 03:18:49  runner 1000021061
stress (1)                  success ca022902 03:09:58 -> 03:16:53  runner 1000021062
acceptance (trust-security) success ca022902 03:10:00 -> 03:11:34  runner 1000021063
stress (2)                  success ca022902 03:10:30 -> 03:19:27  runner 1000021064
integration (1)             success ca022902 03:11:03 -> 03:21:10  runner 1000021065
report                      success ca022902 03:21:12 -> 03:21:58  runner 1000021077
gallery                     success ca022902 03:22:00 -> 03:25:22  runner 1000021080
checks success; pages, tag-release, release, release-check, toc-loop, perf-547 skipped (as for any dispatch)
```

| Job | Start (UTC, 2026-12-02) | End | Duration |
| --- | --- | --- | --- |
| integration (1) | 03:11:03 | 03:21:10 | 10 min 07 s |
| integration (2) | 03:09:48 | 03:18:49 | 9 min 01 s |
| stress (1) | 03:09:58 | 03:16:53 | 6 min 55 s |
| stress (2) | 03:10:30 | 03:19:27 | 8 min 57 s |
| acceptance (trust-security) | 03:10:00 | 03:11:34 | 1 min 34 s |
| report | 03:21:12 | 03:21:58 | 46 s |
| gallery | 03:22:00 | 03:25:22 | 3 min 22 s |
| whole run | 03:08:09 | 03:25:23 | 17 min 14 s (pre-split 19.8 and 20.5 min) |

integration (1) and (2) ran on two different runners (ids 1000021065 and 1000021061) and overlapped: (2) 03:09:48 to 03:18:49 contains the start of (1) at 03:11:03 and ends 03:18:49, before (1) ends at 03:21:10 (overlap about 7.8 min). stress (1) and (2) overlap as well (03:10:30 to 03:16:53). integration (1) at 10.1 min is a little above the specification's "about 10 min or less" and below its "clearly above 11 min" trigger (specification, Settled questions).

Result: holds.

## Claim 3: the logs show the same work as before the split

Judged at ca022902a7cbd19c5989b137ee71d9ec84cb9608. Logs fetched with `gh api --allow-escape-sequences repos/gsemet/markdown-okf-schema-studio/actions/jobs/<id>/logs` into `work/scratch/artifacts-46800303172/logs/` (`int1.log` job 143184726642, `int2.log` 143184726270, `stress1.log` 143184726499, `stress2.log` 143184726726, `report.log` 143190243960, `gallery.log` 143190572581, `old-int.log` = run 46719912413 job `integration` 142902338491, `old-stress.log` = same run job `stress` 142902338441). Only Grep/greps were read.

(a) Integration launches

```text
$ grep -nE "TRUSTED LAUNCH|ci-integration" (line numbers of each log)
old-int (run 46719912413): "just ci-integration" ... TRUSTED LAUNCH: trusted-suite.js part 1/2 ... part 2/2 ... ci-integration: passed
int1: "just ci-integration "1"" ; "run-tests.js --part 1" ; TRUSTED LAUNCH: trusted-suite.js part 1/2 ; ci-integration: passed
int2: "just ci-integration "2"" ; "run-tests.js --part 2" ; TRUSTED LAUNCH: trusted-suite.js part 2/2 ; ci-integration: passed
```

Launches counted by the launcher's own markers:

| Marker | pre-split `integration` | `integration (1)` | `integration (2)` | (1)+(2) |
| --- | --- | --- | --- | --- |
| `Exit code:` lines (VS Code launches) | 5 | 4 | 1 | 5 |
| `Resolving version` (one per launch, 7 with untrusted and reload) | 7 | 6 | 1 | 7 |
| `STEP done:` lines | 61 | 57 | 4 | 61 |

The sorted multiset of `STEP done:` names of the pre-split job equals that of (1) plus (2) (`diff` of the two sorted lists: no difference, "SAME STEP SET"). Part 1 holds scroll-sync-suite, untrusted-suite, the first trusted launch (setup, preview-smoke, ... workspace-disposal), standalone-suite, reverse-migration-suite and the reload launch (last `Resolving version`, no STEP line, as in the pre-split log); part 2 holds only the second trusted launch (setup, preview-smoke, real-input, preview-editing).

(b) Stress: `grep -c "PASS stress"`

```text
old-stress (46719912413): 242      stress1: 121      stress2: 121      (121 + 121 = 242)
```

A python parse of the `PASS stress <k>/<n> <scenario>` lines (script run from the scratchpad, `-I` not needed: it reads logs only):

```text
old scenarios 22  sum 242  rounds each {11}   (21 trusted + untrusted-read-only)
s1  scenarios 11  sum 121  each {11}
s2  scenarios 11  sum 121  each {11}   (10 trusted + untrusted-read-only)
overlap s1 & s2: set()         union == old: True       per-scenario counts equal (s1+s2 == old): True
untrusted-read-only: in s1 False, in s2 True, in old True
trusted scenarios: old 21, new 21        round denominators {11}
old trusted order [0::2] == stress (1) order: True;  old trusted order [1::2] == stress (2) order (without untrusted): True
```

Leg lines: `stress (1)`: env `STUDIO_STRESS_SHARD: 1`, "stress: launch deadline 846000 ms (11 rounds x 11 scenarios, ceiling 1440000 ms)" (not capped), "stress: no scenario of the untrusted window was asked for", `ci-stress: passed (11 rounds, shard 1)`. `stress (2)`: `STUDIO_STRESS_SHARD: 2`, "launch deadline 780000 ms (11 rounds x 10 scenarios, ceiling 1440000 ms)", `ci-stress: passed (11 rounds, shard 2)`. Pre-split: "launch deadline 1440000 ms (11 rounds x 21 scenarios, ceiling 1440000 ms); capped" and `ci-stress: passed (11 rounds)`. That matches the specification (even positions to shard 1, odd to shard 2, untrusted window in shard 2, deadlines uncapped).

(c) The `report` job

```text
$ grep in report.log (step "Download the integration stage reports")
pattern: e2e-integration-*-attempt-*
path: out/ci-artifacts/integration/
Filtering artifacts by pattern 'e2e-integration-*-attempt-*'
- e2e-integration-1-attempt-1 (ID: 15566691410, Size: 4540291 ...)
- e2e-integration-2-attempt-1 (ID: 15565824089, Size: 9655690 ...)
$ just ci-report all  (work/verifier/evidence/report-log-excerpt.txt)
visual part 1: passed, 278 scenarios, 357 s
visual part 2: passed, 256 scenarios, 429 s
visual parts: merged
integration part 1: passed, kept attempt 1 (e2e-integration-1-attempt-1)
integration part 2: passed, kept attempt 1 (e2e-integration-2-attempt-1)
integration parts: passed
... node out/test/integration/review-index.js   (review:finish)
Review index: .../out/reports/e2e/REVIEW.md
ok     visual
ok     integration
ok     acceptance
ok     review-index
ci-report: passed
```

The merge ran before `review:finish` and the review step ran and accepted the merged manifest. `gallery` log: `ci-gallery: passed`.

Result: holds.

## Claim 4: artifacts

Judged at ca022902a7cbd19c5989b137ee71d9ec84cb9608 (the manifests carry `"revision": "ca022902a7cbd19c5989b137ee71d9ec84cb9608"`, `"dirty": false`).

```text
$ gh api repos/gsemet/markdown-okf-schema-studio/actions/runs/46800303172/artifacts --paginate --jq '.artifacts[]|[.name,.size_in_bytes,.expired]|@tsv'
e2e-integration-1-attempt-1 4540291 false      e2e-integration-2-attempt-1 9655690 false
stress-integration-1-attempt-1 12997994 false  stress-integration-2-attempt-1 11424539 false
studio-reports-attempt-1 110212465 false  (also e2e-visual(-2), e2e-acceptance-trust-security, reports-*, studio-site)
$ gh run download 46800303172 -n e2e-integration-1-attempt-1 / e2e-integration-2-attempt-1 / studio-reports-attempt-1   (each into its own folder under scratch)
e2e-integration-1-attempt-1: 79 files   e2e-integration-2-attempt-1: 340 files   studio-reports-attempt-1: 1773 files
$ comm -12 files-part1.txt files-part2.txt          (work/verifier/evidence/files-part1.txt, files-part2.txt)
./e2e/campaign-integration.json
./e2e/hang-dumps/post-step/ps.txt
./e2e/integration-manifest.json
```

Only the manifest, the campaign and the hang-dump `ps.txt` are written by both parts, as the specification allows.

Manifests (`work/verifier/evidence/manifest-part1.json`, `manifest-part2.json`, `manifest-merged.json`, `campaign-merged.json`):

| | status | scope | part | startedAt | completedAt |
| --- | --- | --- | --- | --- | --- |
| part 1 | passed | all | "1" | 03:11:40.680Z | 03:21:06.066Z |
| part 2 | passed | all | "2" | 03:10:24.655Z | 03:18:44.928Z |
| merged (`studio-reports-attempt-1`, `e2e/integration-manifest.json`) | passed | all | none (no `part` key) | 03:10:24.655Z (earliest) | 03:21:06.066Z (latest) |

Merged `campaign-integration.json`: `{"runId": "46800303172", "startedAt": "2026-12-02T03:10:16.463Z" (part 2's campaign start, the earliest), "command": "just ci-integration", "pinnedRunId": true}`. The merged tree holds one `hang-dumps/post-step/ps.txt` and 1413 screenshot files (52 of part 1 plus 336 of part 2 plus the other stages). Names `stress-integration-1-attempt-1` and `stress-integration-2-attempt-1` exist (listing above).

Observation, not a failure (the specification fixes only `scope`, `part`, `status`, the two times and the campaign): the merged manifest's `command` field is the earliest part's, `... run-tests.js --part 2`, so a reader of that file sees a part-2 command on a `scope: all` run.

Result: holds.

## Claim 5: gate expressions unchanged

Judged at ca022902a7cbd19c5989b137ee71d9ec84cb9608, base 91dfe7dd (the CR-529 head).

```text
$ git diff chantier/batch-11/cr-529-fix-the-hol-scan-findings-and-add-a-secu..HEAD -- .github/workflows/ci.yml
@@ -7   the `heavy` input description only
@@ -341  comment + `integration`: strategy.matrix part [1, 2], fail-fast false; outputs.artifact `e2e-integration-*-attempt-*`; step `just ci-integration "${{ matrix.part }}"`; upload name `e2e-integration-${{ matrix.part }}-attempt-${{ github.run_attempt }}`
@@ -446  comment + `stress`: strategy.matrix shard [1, 2], fail-fast false; env STUDIO_STRESS_SHARD ${{ matrix.shard }}; upload name `stress-integration-${{ matrix.shard }}-attempt-...`
@@ -647  `report`: comment; the integration download: `pattern: ${{ needs.integration.outputs.artifact }}`, `path: out/ci-artifacts/integration/`, `merge-multiple` removed
```

No hunk touches `checks`, `gallery`, `tag-release`, `release`, `pages` or `acceptance`. `timeout-minutes` (job 30, step 20) and `continue-on-error` of `stress` are context lines, unchanged. `git diff ... -- .github/workflows/pages.yml` is one comment line ("e2e-integration-1 with e2e-integration-2, and the e2e-acceptance shards"). The existing tests of `tag-release`, `pages`, `gallery`, `checks` pass inside the 178 of claim 1. In the heavy run `gallery` ran and succeeded (claim 2: 03:22:00 to 03:25:22, success), `checks` success, `pages`/`tag-release`/`release` skipped as for a dispatch.

Gate pass cited: `work/gates/preflight-ca02290.log`, first line `head ca022902a7cbd19c5989b137ee71d9ec84cb9608`, last lines `security-scan: passed for commit ca022902a7cbd19c5989b137ee71d9ec84cb9608 ...`, `ci-security: passed`, `preflight: visual, viewer-graph, integration, acceptance, report and gallery stages skipped on Windows; CI runs them`, `exit 0`. PR run 46800274958 (event pull_request, head ca022902): `gh pr checks 571`: checks, report, security, static, static-windows, viewer-graph, visual, visual-2 pass; the heavy jobs skipping.

Result: holds.

## Claim 6: documented GitHub behaviour, a failed matrix leg makes `needs.<job>.result` `failure`: UNVERIFIED

Searched the public docs source (github/docs, raw.githubusercontent.com, `main`):

- `content/actions/reference/workflows-and-actions/contexts.md` (needs context): "`needs.<job_id>.result` | `string` | The result of a job that the current job depends on. Possible values are `success`, `failure`, `cancelled`, or `skipped`." It does not say what the result of a matrix job is.
- `data/reusables/actions/jobs/section-using-jobs-in-a-workflow-needs.md` (`jobs.<job_id>.needs`): "If a job fails or is skipped, all jobs that need it are skipped unless the jobs use a conditional expression that causes the job to continue." It does not mention a matrix.
- `data/reusables/actions/jobs/section-using-a-build-matrix-for-your-jobs-failfast.md`: "`jobs.<job_id>.strategy.fail-fast` applies to the entire matrix. If ... `true`, GitHub will cancel all in-progress and queued jobs in the matrix if any job in the matrix fails." That is about cancellation, not about `needs.<job>.result`.
- `contexts.md`, `strategy.fail-fast`: "When this evaluates to `true`, all in-progress jobs are canceled if any job in a matrix fails."

No sentence found that says a failed leg turns `needs.<job_id>.result` to `failure`. UNVERIFIED. No dispatch was made, as ordered. The specification (Evidence, last paragraph) says that if no sentence exists, one dispatch with a forced red integration leg must show `gallery` skipped. The PR body still says "to be cited from the documentation or shown by a forced-red dispatch", so the obligation is open. This repository's own matrix (`acceptance`) has one leg, so no existing run proves it either.

Result: UNVERIFIED. The ruling on the forced-red dispatch is the steering session's.

## Claim 7: `scripts/select_e2e_run.py` accepts run 46800303172

Judged at ca022902a7cbd19c5989b137ee71d9ec84cb9608. The script only runs `gh api` GETs (`grep` of the script: `["gh", "api", "--paginate", path]` and `["gh", "api", path]`, no `--method`, no field), so it was run for real.

```text
$ uv run --no-sync python scripts/select_e2e_run.py --repo gsemet/markdown-okf-schema-studio --sha ca022902a7cbd19c5989b137ee71d9ec84cb9608 --run-id 46800303172
run_id=46800303172
artifact=studio-reports-attempt-1
exit 0
$ ... --sha ca022902a7cbd19c5989b137ee71d9ec84cb9608            (search mode)
run_id=46800303172
artifact=studio-reports-attempt-1
exit 0
$ ... --reports-artifact-of 46800303172
studio-reports-attempt-1
$ ... --sha 0e7bcf5fd5207d50743015c209518304df32fa0a --run-id 46719912413      (pre-split run, bare integration/stress jobs)
run_id=46719912413
artifact=studio-reports-attempt-1
exit 0
```

The new run is accepted as a green heavy run, and a run made before the split still is.

Result: holds.

## The PR body against the evidence (`gh pr view 571 --json body,headRefOid,baseRefName,isDraft`)

`headRefOid` ca022902a7cbd19c5989b137ee71d9ec84cb9608, `baseRefName` the CR-529 branch, `isDraft` true. Nothing in the body is contradicted by the evidence. Open points, none a contradiction:

- The duration table is still the placeholder comment ("the table of durations of the heavy run on this branch goes here once it has run"). The specification requires a table with the whole run and each job next to runs 45893802335, 45838037906, 46690321245, 46719912413; the measured figures are in claim 2 (the table holds the figures of the handoff note too: 10.1, 9.0, 6.9, 8.9 and 17.2 min).
- "Blast radius" says the matrix-result behaviour is "to be cited from the documentation or shown by a forced-red dispatch": claim 6, still open.
- Test plan "CI green" is unchecked; the PR run and the heavy run are green at this head (claims 2 and 5).
- "each about 10 minutes or less": integration (1) measured 10 min 07 s.

## Verdict

NOT VERIFIED is not warranted: claims 1, 2, 3, 4, 5 and 7 hold at ca022902a7cbd19c5989b137ee71d9ec84cb9608; claim 6 is UNVERIFIED (evidence not capturable without a dispatch, which was forbidden); the two open items of the PR body (duration table, claim 6) are for the hand-back.

VERIFIED
