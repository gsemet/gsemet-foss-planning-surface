# The CI of a pull request ends in 10 minutes

## Goal

The owner wants a normal change request to go from its start to a green CI in 40 minutes, 10 of them for the CI. Today a pull request that runs the visual stage waits 12.5 to 18.2 minutes for its CI (the five runs of the first table below).

After this change:

- over 5 pull request runs with the visual stage, in which no job waited more than one minute for a free runner, the median is 10 minutes at most, and no run is above 12;
- every test, scan and check that runs today still runs, with the same assertions;
- the pull request shows the times before and after, job by job.

A normal change request is any change request except a release, a study, a campaign (performance or pruning), a wide refactor, or a change that needs the heavy run (`heavy=true`).

Only the CI of markdown-okf-schema-studio changes. The product does not change.

## Where the time goes

Sources: `evidence/measures.md`, and the job logs and reports read for this specification at `ea6babe6`. Step figures come from one run, 51065182605, unless said otherwise.

**The slowest job decides.** Whole runs, in minutes, from the creation of the first job to the end of the last:

| Run (2026-12-23) | Total | `visual-4` | `visual-3` | `visual-2` | `static-windows` | `static` | Longest wait for a runner |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 51333141492 | 17.3 | 15.2 | 9.0 | 11.5 | 11.3 | 9.9 | 0.1 |
| 51317811642 | 12.5 | 11.2 | 9.6 | 10.5 | 11.8 | 7.0 | 0.2 |
| 51311825651 | 18.2 | 15.3 | 11.6 | 10.2 | 11.6 | 6.5 | 1.8 |
| 51303672839 | 15.1 | 13.3 | 11.7 | 10.0 | 11.2 | 6.3 | 0.3 |
| 51298351816 | 16.3 | 14.7 | 12.0 | 11.9 | 8.6 | 7.3 | 0.1 |

**The visual jobs do two unrelated things.** Parts 2 to 4 capture screenshots, then run a third of the edit equality tests:

| Job | Whole `ci-visual` step | Of which equality tests |
| --- | --- | --- |
| `visual` (part 1) | 311 s | none (it runs `test:breakout`, 107 s) |
| `visual-2` | 605 s | 340 s |
| `visual-3` | 502 s | 307 s |
| `visual-4` | 846 s | 545 s |

`report` waits for all of that, although it reads only the screenshots.

**The `diagrams` equality document is an anomaly.** In the Studio test (`test/host-web/editEqualityInChromium.test.ts`) it takes 349 s. Eleven of its twelve edits take between 27.5 and 27.9 s each, whatever the edit; the frontmatter edit takes 43 s. The page test (`test/page/editEqualityInChromium.test.ts`) runs the same twelve edits in 35 s. A cost that is almost constant suggests a wait that runs to its limit. The cause is not known.

**In the static jobs, `unit` decides and competes with the other steps.** `just check` runs its steps side by side on one runner:

| Step | `static` | `static-windows`, fast runner | `static-windows`, slow runner (51317811642) |
| --- | --- | --- | --- |
| `unit` | 265 s | 318 s | 566 s |
| `release-tests` | 69 s | 189 s | 336 s |
| `security` | 80 s | 90 s | 183 s |
| `requirements-lint` | 139 s | not run | not run |
| Whole `check` | 278 s | 338 s | 599 s |

## What changes

The layout below is sized on these measures. Which document or group sits in which shard may change if the first CI runs show a better balance. The time target and the rule that no test is lost do not change.

### 1. The equality tests get their own jobs

- **New target `just ci-equality [SHARD]`**, SHARD being 1 to 4. It compiles, builds the bundle and the web host bundle, then runs `npm run test:equality` with `STUDIO_EQUALITY_SHARD` and `STUDIO_REQUIRE_CHROMIUM=1`. It does not render the visual fixtures. Without a shard it runs the whole corpus. It ends with `ci-equality: passed` or `ci-equality: FAILED`. Another value prints `usage: just ci-equality [1|2|3|4]; got '<value>'`, exits 2 and runs nothing.
- **New job `equality`** in `.github/workflows/ci.yml`: a matrix of four shards, `fail-fast: false`, on `ubuntu-latest`. Its set-up is that of `visual-2` (`just dev-ci visual`; it restores the package archives and never saves them). It runs in the same cases as the visual jobs: `needs: visual-scope`, with the same `if`. It uploads `reports-equality-<shard>-attempt-<n>`.
- **`checks` needs `equality`; `report` does not.** A pull request outside the visual scope now skips six jobs instead of five, and `checks` accepts exactly those six.
- **`just ci-visual`** keeps its four parts, its screenshots and `test:breakout`, and no longer runs the equality tests.
- **`just preflight`** runs `just ci-equality` right after `just ci-visual`.

`EQUALITY_SHARDS` in `test/page/editEqualityCorpus.ts` goes from three to four shards:

| Shard | Documents | Studio test, measured |
| --- | --- | --- |
| 1 | `diagrams` | 349 s |
| 2 | `blocks` | 280 s |
| 3 | `math`, `comments`, `diagnostics` | 257 s |
| 4 | the seven `references: …` documents, `included files`, the two shipped documents | 303 s |

The page test runs beside the Studio test and is shorter in every shard. The comments above `EQUALITY_SHARDS` and `VISUAL_PARTS` (`test/visual/capture.py`), which still give older figures, take the new ones and name their run.

### 2. The cost of `diagrams` is measured and explained, not fixed

The pull request says what the 27.5 s of each edit are spent on, with a measure that proves it.

Nothing is fixed here, whether the cause is in the test, in its helpers or in the product. The finding is handed back with its measure, to be filed as a change request of its own. This change therefore only moves the equality tests, and their list can be compared before and after.

The layout meets the target without this gain: shard 1 is sized for 349 s.

### 3. The static jobs are split in two

`ci-static` gets four scopes for the CI. `just ci-static` and `just ci-static windows` keep running everything they run today, so `just preflight` and local use do not change.

| Job | Runner | Command | Runs |
| --- | --- | --- | --- |
| `static` | `ubuntu-latest` | `just ci-static checks` | everything `just ci-static` runs, except `unit` |
| `static-unit` (new) | `ubuntu-latest` | `just ci-static unit` | `unit`, with the steps it needs (`format`, `compile`) |
| `static-windows` | `windows-latest` | `just ci-static windows-checks` | everything `just ci-static windows` runs, except `unit` |
| `static-windows-unit` (new) | `windows-latest` | `just ci-static windows-unit` | `unit`, with the steps it needs |

- The list of steps stays in the `check` recipe only. The `checks` scopes leave out `unit` with `STUDIO_STEPS_SKIP`. The `unit` scopes use a new variable of `scripts/run-steps.sh`, `STUDIO_STEPS_ONLY`: it keeps the named steps and their prerequisites. An unknown name is refused, so that a renamed step cannot leave a green job that runs nothing.
- A step added to `check` later therefore runs in the `checks` scopes without any other change.
- The new jobs have the set-up of the job they come from, upload `reports-static-unit-attempt-<n>` and `reports-static-windows-unit-attempt-<n>`, and are needed by `checks`.
- The message for an unknown scope lists the accepted ones.

**If `static-windows-unit` is still too long on a slow runner**, `unit` is shared between two Windows jobs with Node's own `--test-shard`, passed through `scripts/node-test.mjs`. The time limit per test file that `local-check-ends-on-windows` adds to that script is kept. No test is moved to Linux only.

### 4. Time limits, documents and requirements

- **Limits** (rule 11): each new or lightened job gets a `timeout-minutes` of about twice its measured healthy duration. No limit is raised.
- **Rules**: `.agents/guidelines/ci.guidelines.md`, rules 7, 11 and 13, names the new jobs and targets.
- **Descriptions**: `AGENTS.md` ("Main targets"), `CONTRIBUTING.md` (the `ci-*` targets), and `docs/how-we-test.md` with its diagram `images/how-we-test/test-levels.svg` (rule 16). `docs/how-we-test.md` is also a document of the equality corpus: it must keep at least one plain prose paragraph that the test can edit. In `.agents/glossary/common.md`, the entry "Simulated VS Code host" lists the jobs of that level: it gets `equality`.
- **Comments** of `ci.yml`, the `justfile` and `scripts/visual-scope-paths.txt` that list the jobs.
- **Requirements**:
  - `SwRS-MDOKFSTUDIO-DELIV-035` speaks only of the "heavy" jobs today. Its title, its statement (and `description`) and the title of S5 change to cover the static and equality jobs too. S5 gets the equality shards, the visual jobs without them, the split static jobs and the six skipped jobs.
  - The tests of the static scopes and of the static jobs in `test/build/test_check_runner.py`, which carry no marker today, get `@tests_req SwRS-MDOKFSTUDIO-DELIV-035#S5`.
  - `SwRS-MDOKFSTUDIO-DELIV-024` gets `STUDIO_STEPS_ONLY`.
  - Then `just requirements-update` and a dated entry in `requirements/tiers/log.md`.
- **Changelog**: no line; the pull request says "No user-facing change".

The required status of the branch stays `checks`, so no repository setting changes.

## Decisions

From `02-answers.md`:

1. **Two change requests** (cycle-40-Q1, A): this one for the CI of a pull request; `local-check-ends-on-windows` for the local check and the pushes for a single line.
2. **Meaning of 10 minutes** (cycle-40-Q2, A): a median of 10 minutes at most over 5 pull request runs with the visual stage, none above 12. No test is removed; the work is spread better, with a few more jobs.
3. **Local gate** (cycle-40-Q3, A): the repaired `just check` once before the push, and the green pull request CI at the same commit counts as `just preflight`. The other change request does this work.
4. **Agent cycle** (cycle-40-Q4, B): nothing moves to chantier. A Verifier running beside the CI and a short path for documentation changes are not covered, so the two change requests do not guarantee the 40 minutes in total.
5. **Target of the work** (owner, 2026-12-23): "the CI to optimize is Studio's", with measured times before and after.
6. **Scope** (cycle-40-Q5, A): spread the visual and equality tests better, explain the cost of `diagrams`, relieve `static` and `static-windows`; no check removed; proof by times before and after, job by job.
7. **Destination**: the running batch, batch-16.
8. **Spec critic**: yes. Every pull request goes through this CI, and a lost test would pass unseen.
9. **Wait for a free runner** (cycle-40-Q6, A): it does not count. The target is judged on runs where no job waited more than one minute; the waits are shown beside them. The reason: on 2026-12-23 at 06:56 UTC, five pull requests were pushed within three minutes, the longest wait was 7 to 17 minutes in each run, and the runs took 29 to 36 minutes. No layout fixes that, and this one asks for more runners at once: about 16 jobs per run instead of 10.
10. **Cause of the `diagrams` cost** (cycle-40-Q7, A): its fix is a change request of its own. This one measures and explains only.
11. **The two gaps of the equality tests** (cycle-40-Q8, A): a separate change request, filed in the inbox by the Griller. This one does not touch them; "Out of scope" describes them.

Decided by the Griller, technical (the owner is told and may change it):

12. **Re-runs count**: an attempt of `gh run rerun` counts as one of the 5 runs of evidence 7.

## Out of scope

- The local check and the completion gate (`local-check-ends-on-windows`). Both change requests edit `ci.guidelines.md`, `CONTRIBUTING.md`, `AGENTS.md`, the `justfile` and `requirements/tiers/log.md`, and `scripts/node-test.mjs` if the Windows fallback of section 3 is used. No order is imposed: the second to ship rebases on the first.
- The chantier roles, and the performance of the product.
- The long gate on `main`: the heavy jobs keep their content and their limits. The new jobs also run there, as the visual and static jobs do.
- The paths that trigger the visual stage: the scope is not narrowed to save time.
- The fix of the `diagrams` cost, wherever its cause is (section 2).
- Two gaps in what the equality tests cover. Both exist today, and this change neither fixes nor worsens them:
  - **A document that tests nothing.** `docs/user/review-comments.md` has no paragraph the test can edit any more. Its nine page cases compare a page with itself, or remove nothing, and its Studio test runs no case at all.
  - **A document whose change does not run its test.** The visual scope list is proved for the screenshots and the breakout tests, not for the equality tests, and `test/build/visualScope.test.ts:245-250` expects `docs/how-we-test.md` to be outside it. A pull request that changes only a shipped document of the equality corpus therefore never runs the test that reads it.

## Evidence

### Before the push

1. **No step is lost in the static split.** `test/build/test_check_runner.py`, on the real recipes with stubbed steps: together, `checks` and `unit` run exactly what `just ci-static` runs, and `windows-checks` and `windows-unit` exactly what `just ci-static windows` runs. Only the prerequisites of `unit` run twice. An unknown name in `STUDIO_STEPS_ONLY` fails.
2. **No equality document is lost.** `test/page/editEqualitySharding.test.ts` passes unmodified on the four shards. A test reads `ci.yml` and checks that the matrix of `equality` has exactly the shards of `EQUALITY_SHARDS`.
3. **The gate cannot pass without the new jobs.** The tests of `checks` in `test/build/test_visual_scope.py` cover a red, cancelled or skipped `equality`, `static-unit` and `static-windows-unit`, and the six accepted skips. `test/build/test_workflows.py` covers `ci-equality`, its place in `preflight`, and `ci-visual` without the equality tests.
4. Existing assertions that name the old jobs change only for the new layout; the pull request explains each one.
5. **The new targets run locally**: one shard of `just ci-equality` and the two `unit` scopes' command, with their last line shown. On Windows, until `local-check-ends-on-windows` ships, `unit` never ends when Chromium is installed and `out/embed/host/` is missing. The local `unit` runs are therefore made with the web host bundle built (`npm run bundle`, then `npm run bundle:web-host`).

### On the CI, at the pushed head

6. **The same tests ran.** From the reports of a run on the base commit and a run of the pull request, compare the test names with their result (passed, skipped, to-do) for `unit`, `contracts`, `security`, `clip-kit`, `release-tests`, `breakout`, `equality` and the visual scenarios. The only differences are the tests this change adds or renames, listed by name. A test that was run and is now skipped is a failure of this change. The comparison matters because `unit` no longer runs beside the other steps of `check`.
7. **The time target.** Five runs of the pull request with the visual stage, all after the last change to the layout, the `justfile` and the shards. `gh run rerun <id>` may be used to get five: each attempt counts as a run, and is named by its run id and attempt number. A run in which a job waited more than one minute for a free runner is not one of the five; it is still listed, with its duration and its longest wait. That is the only reason to leave a run out: every other run counts, green or not, however slow. The duration goes from the creation of the first job to the end of `checks`. Median 10.0 minutes at most, none above 12.0.
8. **The table before and after**, in the pull request: for each job, the median and the longest duration over those five runs, against the five runs of the table above, with the run ids and the longest wait for a runner of each run. One run of the table above (51311825651) waited 1.8 minutes: it stays in the table, with its wait shown.
9. **The explanation of `diagrams`**, with its measure.

Only the CI can prove points 6 to 8. The runners start without `out/`, Chromium, or `.venv/security`; their package archives come from a cache; and the speed of the Windows runner varies: `unit` took 318 to 566 s in the runs read.

**If the target is not met** after the layout above and the Windows fallback, the change is handed back with its measures. No test is removed, skipped or shortened to reach it.

### Expected result (an estimate, not a measure)

| Path | Estimate on the run 51065182605 |
| --- | --- |
| Slowest screenshot job, then `report` and `checks` | about 8 min |
| Slowest equality shard (`diagrams`), then `checks` | about 8 min |
| `static-windows-unit` on a slow runner | the least certain; at most about 11 min, as `unit` alone took 566 s there with the other steps beside it |
