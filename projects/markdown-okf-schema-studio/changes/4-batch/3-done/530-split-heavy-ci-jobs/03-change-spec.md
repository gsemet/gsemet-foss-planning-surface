# The heavy CI finishes faster: integration and stress run in two parts

## Goal

A heavy run (every push to `main`, or `gh workflow run ci.yml --ref <branch> -f heavy=true`) takes
about 20 min because two jobs run their real VS Code windows one after the other: `integration`
and `stress`. Measured:

| Run (event, head) | Whole run | `integration` | `stress` |
| --- | --- | --- | --- |
| 45893802335, 45838037906 (`request.md`) | about 20 min | 18.2 to 18.8 min | 16.1 to 16.3 min |
| 46690321245 (push, `main` 860e9424) | 19.8 min | 17.9 min | 16.1 min |
| 46719912413 (push, `main` 0e7bcf5f) | 20.5 min | 19.0 min | 14.4 min |

The next longest jobs of those two runs of `main`: `visual-2` 8.7 and 7.7 min, `visual` 8.1 and
8.2 min, `static-windows` 6.6 and 8.8 min, `acceptance (trust-security)` 1.1 and 1.5 min.

Each of `integration` and `stress` becomes two parts that run side by side, each about 10 min or
less. The same tests run the same number of times, the same gates hold, and `just ci-integration`,
`just ci-stress` and `just preflight` still run everything on one machine.

Written against `main` 0e7bcf5f (2026-12-01); every path, line and job below was read there, and
the line numbers are those of `main` 0e7bcf5f. The base is CR-529's head (its branch
`chantier/batch-11/cr-529-fix-the-hol-scan-findings-and-add-a-secu` at 3aa38348 or later), where
those lines have moved (in `ci.yml` the `security` job comes before `integration`, about +26 lines;
the `justfile` gains about 70 lines before `ci-integration`; `AGENTS.md`, `CONTRIBUTING.md` and
`docs/how-we-test.md` shift too). So the Coder finds each place by its job, recipe, function or
heading name; a line number is only a hint.

Place: batch-11 (stack mode), above CR-529 `security-scan-ci-job` (02-answers.md item 8).
Independent of the other batch-11 CRs (CR-527, CR-528), which touch neither the workflow nor the
`ci-*` targets. The only overlap is CR-529, named in "Overlap with CR-529" below; the edits stay in
separate jobs and separate lines, and this CR writes on CR-529's wording where they meet. At most 3
rounds (batch-11 `max_rounds`, item 8).

## Design in one line

Both jobs keep their names and become a two-leg `strategy.matrix` with `fail-fast: false`, like
`acceptance`. GitHub reports `needs.integration.result` and `needs.stress.result` as `failure` when
one leg fails, so `report`, `gallery`, `tag-release` and `pages` read the same names and keep their
expressions unchanged. The jobs show as `integration (1)`, `integration (2)`, `stress (1)` and
`stress (2)`.

## What changes

### The split of `integration` (`test/integration/run-tests.ts`, `test/shared/runnerArgs.ts`)

Measured inside `integration` of run 46719912413 (test step 18:53:42 to 19:12:19, 18.6 min; job
setup about 22 s before it): compile and bundle about 18 s, `scroll-sync-suite` 125 s,
`untrusted-suite` about 10 s, trusted launch part 1/2 7.1 min, trusted launch part 2/2 8.3 min,
`standalone-suite`, `reverse-migration-suite` and the reload campaign about 32 s together. Run
45893802335 gave the same shape (124 s, about 7 min, about 8.2 min).

- New launcher argument `--part <1|2>`, integration mode only, parsed by `parseRunnerArgs`
  (`test/shared/runnerArgs.ts`) before any manifest is written or any VS Code starts (`run-tests.ts`
  line 268).
  - Part 1: `scroll-sync-suite`, `untrusted-suite`, trusted launch 1, `standalone-suite`,
    `reverse-migration-suite`, reload campaign. That is today's order of `main` in `run-tests.ts`
    (lines 229 to 235) without trusted launch 2. Estimate: about 10.2 min of test step, about
    10.6 min of job.
  - Part 2: trusted launch 2 only (`real-input`, `preview-editing`). Estimate: about 8.6 min of test
    step, about 9 min of job.
  - Without `--part`, the run is unchanged (all launches in today's order).
  - Refused with an error that names the argument, as `--group` is today: a `--part` value other than
    1 or 2, `--part` given twice, `--part=<n>`, and `--part` together with any scope flag
    (`--trusted-only`, `--untrusted-only`, `--scroll-only`, `--reload-only`,
    `--reverse-migration-only`) or with `--acceptance-only`.
- The launch list of a run comes from one pure function, for example `integrationLaunches(suites, part)`
  beside `trustedLaunches` in `test/shared/trustedParts.ts` (line 83). `main` follows that list, so
  a unit test can show that parts 1 and 2 together are exactly the full run. `TRUSTED_PART_STEPS`
  does not change.
- `integration-manifest.json` gains `part: "1" | "2"` when a part runs. Its name and place do not
  change; its `scope` stays `all`.

### `justfile`

- `ci-integration PART=""` (today line 373, no parameter) works like `ci-visual PART` (line 328).
  It accepts `""`, `1` or `2`, and anything else fails with
  `usage: just ci-integration [1|2]; got '<value>'` and exit 2. It still checks the screen first
  (`_require-unlocked-screen`) and begins the `integration` campaign. With a part it runs
  `npm run test:integration -- --part <PART>`. Its comment names the CI jobs `integration (1)` and
  `integration (2)`.
- `ci-stress REPEAT=env("STUDIO_STRESS_REPEAT", "11") SHARD=env("STUDIO_STRESS_SHARD", "")` (today
  line 436, `REPEAT` only, checked as an integer from 1 to 100). It accepts `""`, `1` or `2`, and
  anything else fails with `ci-stress: SHARD must be 1 or 2 (or empty), got <value>` and exit 2. It
  exports `STUDIO_STRESS_SHARD`. The `passed` line names the shard when one is set. Its comment
  (lines 426 to 435) names the shards and their durations.
- `ci-report` (line 494): the integration parts are merged first, beside
  `test/visual/merge_parts.py` (line 503) and before `review:finish` (line 505), which reads
  `integration-manifest.json` (new script, below). Its comment (lines 488 to 493) says so.
- `preflight` (line 528) does not change: it calls `just ci-integration` with no part (line 544).

### The stress shards (`test/shared/stressPlan.ts`)

Share the scenarios between the shards, not the rounds (answers, item 2). Every scenario keeps all
its rounds in one VS Code window.

- `hostStressPlan` (line 116) reads `STUDIO_STRESS_SHARD` (`""`, `1` or `2`; any other value throws,
  naming the variable); its `environment` type gains that key. With a shard set, the trusted plan
  (the default or the one `STUDIO_STRESS_SCENARIOS` narrows, on-demand names included) keeps the
  scenarios at positions 0, 2, 4 and so on for shard 1, and 1, 3, 5 and so on for shard 2, in plan
  order. The untrusted window (`untrusted-read-only`) belongs to shard 2. A shard with nothing left
  for a window returns `undefined`, as a narrowed plan does today. The window then logs
  `stress: no scenario of the ... window was asked for` (`test/integration/realInput/run.ts` line
  128, `test/integration/untrusted-suite.ts` line 52).
- The launch deadline (`stressDeadlinePlan`, `launchDeadlineMs` and `stressDeadlineLine` in
  `test/shared/hangWatchdog.ts`, lines 89 to 121) already comes from `hostStressPlan`. It therefore
  follows the shard with no change of its own. Today the default plan's deadline is capped
  (run 46719912413: "launch deadline 1440000 ms (11 rounds x 21 scenarios, ceiling 1440000 ms);
  capped"); a shard's is not (2 min plus 121 runs at 6 s, about 14 min).
- The default plan has 21 trusted scenarios (`STRESS_SCENARIOS_BY_HOST.trusted`) at 11 rounds. The
  trusted window took 13.3 min in run 46719912413 (231 runs). Shard 1 gets 11 of them, about 7 min
  of window. Shard 2 gets 10 of them plus the untrusted window (about 22 s), about 7 min.
  `DEFAULT_STRESS_REPEAT` stays 11.
- In a shard, the scenarios of a round have different neighbours than before. A failure caused by
  that is a flake to fix at its cause (CI rule 12). It is never a reason to change the sharding.

### New script `scripts/merge-integration-parts.mjs`

This script plays the role of `scripts/select-acceptance-attempts.mjs` for the integration parts
(same layouts, same "newest attempt wins" rule), and adds the manifest merge.

- It reads every `e2e-integration-<part>-attempt-<n>` folder under `out/ci-artifacts/integration/`.
  It also reads the layout where a single artifact was extracted straight into that folder; there
  the part comes from the `part` field of its `e2e/integration-manifest.json`.
- Per part, it keeps the newest attempt even when that attempt holds no report. An older attempt
  never stands in for it.
- It copies each kept part's tree into `out/reports/`, except its `e2e/integration-manifest.json`
  and `e2e/campaign-integration.json`.
- It writes `out/reports/e2e/integration-manifest.json` as a full run would:
  - `scope` `all`, no `part`;
  - `status` `passed` only when both parts are present and `passed`; otherwise `failed`, with an
    `error` naming each missing or failed part and its attempt;
  - `startedAt` from the earliest part and `completedAt` from the latest;
  - its campaign fields and `campaign-integration.json` aligned on the earliest part, under the run
    id pinned by `STUDIO_E2E_RUN_ID`. That is what `_align_campaign` (line 48 of
    `test/visual/merge_parts.py`) does for the visual parts, so `scripts/e2e-campaign.mjs report`
    and `test/integration/review-index.ts` (line 43) accept the result as one campaign.
- With no download (a local `ci-report` after `just ci-integration`), it changes nothing.
- Only `ps.txt` under `e2e/hang-dumps/post-step/` (written by `just ci-hang-dump`) is written by both
  parts. The merged tree keeps one copy (diagnostics only), and each part's own artifact keeps its
  own. The evidence checks that no other file is written by both parts.
- It carries `// @implements_req SwRS-MDOKFSTUDIO-CORE-076` at the merge function.

### `.github/workflows/ci.yml`

Only the jobs `integration` (lines 314 to 362), `stress` (lines 420 to 465) and `report` (lines 591
to 662), and the `heavy` input (line 10), change.

- `integration`:
  - `strategy: { fail-fast: false, matrix: { part: [1, 2] } }`;
  - test step (line 349) `xvfb-run --auto-servernum -s "-screen 0 2600x1440x24" just ci-integration "${{ matrix.part }}"`;
  - upload name (line 360) `e2e-integration-${{ matrix.part }}-attempt-${{ github.run_attempt }}`;
  - output (line 326) `artifact: e2e-integration-*-attempt-*` (a pattern, as `acceptance` does,
    line 384);
  - its comment explains the split.

  Timeouts stay as they are: job 30 (line 324), step 20 (line 350). Rule 11's text names those
  values, and a part of about 10 min stays below them.
- `stress`:
  - `strategy: { fail-fast: false, matrix: { shard: [1, 2] } }`;
  - `STUDIO_STRESS_SHARD: ${{ matrix.shard }}` in the env of the step "Run the stress rounds"
    (line 453), which stays `just ci-stress`;
  - upload name (line 463) `stress-integration-${{ matrix.shard }}-attempt-${{ github.run_attempt }}`.

  `continue-on-error` (line 433) and the job timeout of 30 (line 432) stay as they are; its comment
  (lines 420 to 425) names the shards.
- `report`: the step "Download the integration stage reports" (lines 639 to 645) uses
  `pattern: ${{ needs.integration.outputs.artifact }}` and `path: out/ci-artifacts/integration/`,
  with no `merge-multiple`. The comment above the downloads (lines 619 to 624) says that the
  integration parts are downloaded one folder per artifact and merged by `ci-report`.
- `heavy` input description (line 10): the new durations (about 10 min for each integration part,
  2 min for each acceptance shard, about 8 min for each stress shard). Today it says "about 10, 2
  and 16 minutes": its 10 for `integration` is already wrong (17.9 to 19 min measured).
- Not touched: `checks`, `gallery`, `tag-release`, `release`, `pages`, `release-check`, `static`,
  `static-windows`, `visual`, `visual-2`, `viewer-graph`, `acceptance`, `toc-loop`, `perf-547`, and
  every job another CR adds.

### `.github/workflows/pages.yml`

Comments only: line 91 names the heavy jobs (unchanged names, no edit needed) and lines 131 to 132
name `e2e-integration` among the stages of the merged reports artifact: they name the two parts
(`e2e-integration-1` and `e2e-integration-2`). No step changes.

### `scripts/select_e2e_run.py` (the green heavy run that a later Pages build reuses)

- `REQUIRED_JOBS` (line 52) is today `("integration", "stress")`, compared to job names. A green
  heavy run needs `integration (1)`, `integration (2)`, `stress (1)` and `stress (2)` to succeed. A
  run made before this change still qualifies with its bare `integration` and `stress` jobs. The
  docstring (lines 3 to 8) and the `jobs_problem` message say so.
- `STAGE_ARTIFACTS` (line 47): the integration stage artifacts become `e2e-integration-1` and
  `e2e-integration-2`, or the bare `e2e-integration` of a run made before this change. They are
  checked in the "older than `studio-reports`" test (`reports_artifact`) as they are today.

### Requirements, guidelines, docs

- `SwRS-MDOKFSTUDIO-CORE-076` (`req_lifecycle: proposed`, so its text may change; its derived
  `status` is `stable`, which needs no approval):
  - S2 names the artifacts `e2e-integration-1-attempt-<n>` and `e2e-integration-2-attempt-<n>`
    (re-running the failed part only);
  - S3's table (line 88) says `integration` outputs a pattern;
  - S6's table (lines 120, 121 and 125) names the parts;
  - S12 (line 172, "Parts of the visual stage") is retitled "Parts of the visual, integration and
    stress jobs" and gains their lines;
  - the verification notes (line 192) name the new tests.

  It gets no new scenario ID. Then `just requirements-update`, and a dated entry in
  `requirements/tiers/log.md`.
- `.agents/guidelines/ci.guidelines.md`:
  - rule 11 (line 40): the step of 20 holds for each integration part;
  - rule 12 (line 59): `stress` runs in two shards that share the scenarios;
  - rule 13 (line 79): the leg names, and that a red part fails `report`;
  - the recovery section (line 149), item 4: "Re-run failed jobs" re-runs the failed part only, and
    `report` keeps the newest attempt of each part (`scripts/merge-integration-parts.mjs`).

  Rule 14 (line 123) does not change.
- `AGENTS.md`, "Main targets", the CI jobs bullet (lines 87 to 93 on `main`; lines 90 to 98 on
  CR-529's head, which reworded it): `just ci-integration [PART]` (jobs `integration (1)` and
  `integration (2)`) and `just ci-stress [REPEAT] [SHARD]`, written on CR-529's wording (it keeps
  "`just ci-security` (job `security`, which runs `just security-scan`)" and "A pull request runs
  only the simulated jobs and `security`;").
- `CONTRIBUTING.md` changes wherever it describes the two jobs or their targets (lines 294, 316, 341,
  562 and 756 at least).
- `docs/how-we-test.md` (rule 16) changes wherever it describes how the two jobs run: the table rows
  (line 54, Real VS Code integration; line 56, Stress, `just ci-stress [REPEAT] [SHARD]`), the
  integration section (lines 143 and 144) and the stress section (line 175). The job names stay, so
  `test/site/howWeTest.test.ts` keeps passing.
- The commands that read a heavy run by job name must list the legs `integration (1)`,
  `integration (2)`, `stress (1)` and `stress (2)`: `.agents/guidelines/release-process.guidelines.md`
  (step 4, lines 66 to 79, its `--jq` at line 73, and the stack variant at line 167, which uses
  "the `gh run view ... --jq` commands of step 4") and `CONTRIBUTING.md` line 670. As written today
  (`select(.name == "integration" or .name == "stress" ...)`) they would list no red leg.

## Overlap with CR-529 (`security-scan-ci-job`, batch-11, 2-actives)

CR-529 adds a `security` job and a `ci-security` target. Its specification (section 4.4 and 4.8)
touches some of the same files. This CR sits above it (item 8), so it is written on CR-529's
wording wherever both touch the same text:

| File | CR-529 | This CR | Rebase |
| --- | --- | --- | --- |
| `.github/workflows/ci.yml` | a new job `security`; `checks.needs` gains `security` | `integration`, `stress`, `report`, the `heavy` input | separate jobs: trivial. This CR never touches `checks` |
| `justfile` | `ci-security`, `dev-ci security`, `release-tests` list, `preflight` runs `just ci-security` after `ci-static` | `ci-integration`, `ci-stress`, `ci-report` | separate recipes: trivial. This CR never touches `preflight` |
| `test/build/test_workflows.py` | a new test of the `security` job, a test of the uv groups, an update of the preflight-on-Windows test | new tests of the matrices, the downloads and the two targets | separate tests; both append: trivial |
| `AGENTS.md` | the CI jobs bullet of "Main targets" names `just ci-security`, the `security` job and `just security-scan` | the same bullet names `[PART]` and `[REPEAT] [SHARD]` | same bullet: this CR edits CR-529's wording and keeps it |
| `CONTRIBUTING.md` | `just ci-security` and the `security` job, among others in the paragraph that lists the CI targets (a line just above the one naming `just ci-integration`, 311 and 314 on CR-529's head), the nested environments | the integration and stress passages, the target list paragraph, the `--jq` command (line 670 on `main`) | same paragraph, adjacent lines: this CR edits on CR-529's wording; the other passages are separate |
| `docs/how-we-test.md` | the Security row (line 50) and the jobs it draws | the Real VS Code integration and Stress rows (54, 56) and their sections | separate rows |

Stack order: this CR goes above CR-529 (item 8). Its branch starts from CR-529's head.

## Decisions (`02-answers.md`)

1. A CR of its own (item 1). It left batch-09 for the backlog P1 (items 6 and 7); its place is read
   again against `main` when taken: it now enters batch-11, above CR-529 (item 8). The
   invariants are the same tests, the same repetitions, the same gates and the same local targets.
   This specification chooses how the work is shared.
2. Keep the change small: split what the two jobs already do, and reuse the targets and the report
   merge (`ci-visual PART`, `select-acceptance-attempts.mjs`, `merge_parts.py`). Share the stress
   scenarios between the shards, never their rounds. The heavy run that proves the change runs on
   this CR's own branch (item 2).
3. At most 3 rounds (batch-11 `max_rounds`, item 8).

## Out of scope

The pull-request jobs, `visual` and `visual-2`, `acceptance`, `toc-loop`, `perf-547`, the `security`
job of CR-529, any change to a test step, a scenario, a timeout budget or the product, and any
change to the trusted parts (`TRUSTED_PART_STEPS`).

## Evidence

Environment: the parts run on `ubuntu-latest` under `xvfb-run`, from a fresh checkout. There is no
local VS Code and no warm npm or uv cache beyond the setup actions. On the owner's Windows machine
the real-window stages do not run (`preflight` runs only `ci-static`), so the split itself is proved
by CI.

Before the push, on the head under test (`just check`):

- `test/build/runnerArgs.test.ts` covers:
  - `--part 1` and `--part 2` are parsed;
  - every refusal listed above is refused;
  - parts 1 and 2 together give the full run's launch list in its order, and do not overlap.
- `test/build/stressPlan.test.ts` covers:
  - shards 1 and 2 of the default plan, and of a narrowed plan, together give the unsharded plan
    with the same `repeat`, and do not overlap;
  - `untrusted-read-only` is only in shard 2;
  - an invalid `STUDIO_STRESS_SHARD` throws;
  - the computed deadline of each shard is at most the unsharded one (`test/build/hangWatchdog.test.ts`
    keeps its margin guard).
- A new test of `scripts/merge-integration-parts.mjs` (beside `test/build/selectAcceptanceAttempts.test.ts`)
  covers these cases:
  - both parts passed: the result is `passed`, with scope `all` and the earliest start;
  - one part failed: the result is `failed`, naming the part;
  - one part missing: the result is `failed`, naming the part;
  - attempt 2 of a part without a report beats its attempt 1: the result is `failed`;
  - the single-artifact layout reads the part from the manifest;
  - the campaign is aligned under a pinned run id;
  - with no download, nothing changes.
- `test/build/test_workflows.py`, reading `.github/workflows/ci.yml` and the `justfile` at the head:
  - both matrices, with `fail-fast: false`;
  - the step commands and envs, the artifact names and the pattern;
  - the `report` download;
  - `ci-integration` and `ci-stress` reject a bad PART or SHARD with exit 2, and still stop on a
    locked screen.

  The existing tests of `tag-release`, `pages`, `gallery` and `checks` pass unchanged (for example
  `test_gallery_runs_on_a_heavy_dispatch_when_integration_and_report_passed`,
  `test_tag_step_requires_checks_and_both_heavy_jobs_on_a_version_change`,
  `test_pages_reuses_the_reports_of_the_release_run_when_its_heavy_jobs_are_green`): that is the
  proof that the gate expressions did not change. `test/build/test_select_e2e_run.py` covers the
  part jobs and artifacts, and a run made before this change.

  Three existing tests change by design, with the same intent: the integration download moves to
  the per-artifact-folder form that the acceptance assertions already use, and each part keeps its
  newest attempt. Their edits are not a weakening:
  - `test_a_consumed_artifact_is_announced_by_its_job` (`test/build/test_workflows.py`, line 1163 on
    `main`): for a matrix job it reads the matrix key of that job (`matrix.part` for `integration`,
    not only `matrix.group`), and it checks the part artifacts `e2e-integration-1` and
    `e2e-integration-2` where it checked `"e2e-integration" in REQUIRED_ARTIFACTS`;
  - `test_report_merges_each_stage_from_the_attempt_that_produced_it` (same file, line 1212 on
    `main`): the integration download is asserted in the acceptance form (a pattern with `*`, path
    `out/ci-artifacts/integration/`, no `merge-multiple`), and its re-run cases become per part
    (`e2e-integration-<part>-attempt-<n>`, the newest attempt of each part kept);
  - the fixtures `GOOD_JOBS` (line 20) and `ATTEMPT_1` (line 252) of
    `test/build/test_select_e2e_run.py`: they gain the leg jobs and the part artifacts, and the
    cases with the bare `integration`, `stress` and `e2e-integration` names stay, as the run made
    before this change.
- `just requirements-lint`, and `just preflight` (on Windows, its static stage).

After the push: one heavy dispatch on this CR's branch,
`gh workflow run ci.yml --ref <branch> -f heavy=true`.

- It is green: `integration (1)`, `integration (2)`, `stress (1)`, `stress (2)`, `acceptance`,
  `report` and `gallery`.
- The PR body holds a table with the whole run's duration and each job's duration, next to the runs
  of the table in "Goal" (45893802335, 45838037906, 46690321245, 46719912413).
- The logs show the same work as before:
  - the launches of `integration (1)` plus `integration (2)` are the launches of the run before the
    split (`TRUSTED LAUNCH: trusted-suite.js part 1/2` in part 1, `part 2/2` in part 2);
  - the `PASS stress` lines of both stress legs, together, give 21 trusted scenarios plus
    `untrusted-read-only`, 11 rounds each: 242 lines, as in run 46719912413;
  - the `report` log accepts the merged integration manifest.
- A listing of the two `e2e-integration-*` artifacts shows that no file other than the manifest,
  the campaign and the hang-dump `ps.txt` is written by both parts.

Only the first CI run can prove the durations, the pattern download layout, the matrix job names
returned by the API, and that both parts start on separate runners. No host or default matrix
applies: no product behaviour changes.

That one red leg turns `needs.<job>.result` to `failure` is expected GitHub behaviour that this
repository does not prove (its only matrix, `acceptance`, has one leg: `trust-security`). It matters
most for `stress` on a version change, whose only gate at `tag-release` is `needs.stress.result`
(lines 759 and 788). The Coder cites the GitHub documentation sentence in the PR; if none says it,
one dispatch with a forced red integration leg (reverted afterwards) must show `gallery` skipped.

## Later CRs in the backlog that meet this change

CR-518 `perf-kpi-real-window-tests` and CR-519 `perf-kpi-pages` are in the backlog P1, not in
batch-11, and were written with the bare job names. Whichever of them is specified or rebased after
this CR lands meets these points; this CR does not wait for them.

- CR-518:
  - `test/shared/runnerArgs.ts` and `main` in `test/integration/run-tests.ts`: its
    `--perf-only --launch <k>` goes beside `--part`; `--perf-only` is also refused together with
    `--part`; its launch path stays outside `integrationLaunches`.
  - Its `perf` job, "built like `integration`", copies the setup steps and the `if`, not the
    `strategy` matrix. It stays one job, with its own `timeout-minutes`.
  - `SwRS-MDOKFSTUDIO-CORE-076`: its new `S13` stays free, since this CR adds no scenario ID. S5 and
    S6 gain `perf` in the wording this CR leaves there (part names in S6).
  - `.agents/guidelines/ci.guidelines.md`: its rule 11 and 13 edits rebase on the wording above;
    rule 14's "three heavy jobs" is unchanged here.
  - The `heavy` input description: it adds the perf job to the new durations.
- CR-519:
  - `REQUIRED_JOBS` and its S6 rows in the leg form (`integration (1)`/`(2)`, `stress (1)`/`(2)`),
    never putting the bare names back;
  - its `perf` download step beside the integration pattern download in `report`;
  - its rule 13 sentence on the report downloads, added to the wording this CR leaves.

## Settled questions (`02-answers.md`, items 4, 5 and 8)

- The visual jobs stay out of this CR; a heavy run of about 13 to 14 min is accepted. With the split,
  the longest jobs of the runs of `main` above would be `visual`, `visual-2` and `static-windows`
  (6.6 to 8.8 min) and `integration (1)` (about 10.6 min).
- If a part measures clearly above 11 min, it is the Coder's call from the measured run (move a suite
  to the other part, or add a third part), with the same tests, repetitions, gates and local targets,
  and the choice written in the PR.
- Rounds: batch-11's own limit applies, at most 3 rounds (`max_rounds` 3). The 6-round limit of
  item 3 was the batch-09 night instruction and does not carry over (item 8).
- Stack order: this CR goes above CR-529 (`security-scan-ci-job`), starts from CR-529's head and
  writes the `AGENTS.md` CI-jobs bullet on CR-529's wording (item 8).
