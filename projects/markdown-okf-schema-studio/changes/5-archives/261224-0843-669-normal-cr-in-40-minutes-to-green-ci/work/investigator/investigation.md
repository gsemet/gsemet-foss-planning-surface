# CR-669 investigation (base ea6babe6)
Smallest change: `justfile` (new `ci-equality`, four `ci-static` scopes, `ci-visual` without equality, preflight), `STUDIO_STEPS_ONLY` in `scripts/run-steps.sh`, `ci.yml` (jobs `equality` x4, `static-unit`, `static-windows-unit`, `checks`), four shards in `test/page/editEqualityCorpus.ts`, then their tests, docs and SwRS DELIV-035/024. No `src/` change.
Questions for the user: none.
- R1 Thin margin on the 10/12 min target: the slow Windows runner's unit job, and one shard floored by `diagrams`.
- R2 About 15 jobs at once per PR run (9 today): queueing can void timing runs.
- R3 "Five skipped jobs" becomes six, written in several places.
- R4 Existing tests pin the recipe and job shapes and must change.
- R5 Comments and timeouts derived from three shards and the old durations.
- R6 `STUDIO_STEPS_ONLY`/`SKIP` are inherited by nested runs.
- R7 pytest logs carry no test names; `test_embed_workflow.py` is run by no recipe (already today).
- R8 Shared files with CR local-check-ends-on-windows.

## 1. Files and entry points

| Area | Where |
|---|---|
| Recipes | `justfile`: `ci-static SCOPE` (~548; unknown-scope text ~554), `ci-visual PART` (~603-646, equality at ~635), `preflight` (~908-953), `check` (~229-255, the only step list), `unit` (186) |
| Step filter | `scripts/run-steps.sh`: header 1-24, `STUDIO_STEPS_SKIP` filter in the `for spec` loop (~72). `ONLY` must add prerequisites (`unit:compile`, `compile:format`) before the order check, and refuse an unknown name |
| Workflow | `.github/workflows/ci.yml`: `static` ~65, `static-windows` ~103, `visual`..`visual-4` ~198-428, `checks` ~1018-1045 (needs, env `VISUAL_RESULTS`, script, echo), comments 45-51, 98-102, 174-179, 261-264, 315-318, 369-372, 1011-1017 |
| New `equality` job | copy of `visual-2` (needs and `if` on `visual-scope`, apt cache restore only, `just dev-ci visual`); artifact name ends `-attempt-<n>`. Not in `report.needs` |
| `ci-equality` | needs `npm run compile` and `npm run bundle` before `npm run test:equality` (which builds only the web host). No e2e campaign and no visual fixtures |
| Shards | `test/page/editEqualityCorpus.ts` `EQUALITY_SHARDS`, `inShard` |
| Docs | `AGENTS.md` ~103-115, `CONTRIBUTING.md` ~488-566, `docs/how-we-test.md` (~37-65, 96, 162-171, 376-396) and `images/how-we-test/test-levels.svg` (3, 83-84), `.agents/glossary/common.md` 119, `.agents/guidelines/ci.guidelines.md` rules 7, 11, 13, `scripts/visual-scope-paths.txt` and `scripts/visual-scope.sh` comments |
| Requirements | `requirements/tiers/swrs/delivery/SwRS-MDOKFSTUDIO-DELIV-035.md` (title, S5, lines 112-137; add `test_check_runner.py` to tested files), `...-024.md`, `requirements/tiers/log.md` |

Unaffected, checked: `scripts/select_e2e_run.py` requires only integration, stress, perf and
acceptance, so Pages run selection does not change. No check step depends on `unit`. `tag-release`
reaches the new jobs through `checks`. The unit tests' skips are about Chromium, platform, symlinks
and requirement chunks, none made by a sibling check step, so `static-unit` should not newly skip
(to verify by comparison).

## 2. Cause of the 27.5 s per `diagrams` edit (spec, change 2)

The web host's iframe `srcdoc` inlines the diagram engines: 20.1 million characters for `diagrams`,
1.07 million for `blocks`. The test names that `<iframe>` element 10 times per case (3 `startStudio`,
4 `shownFrame`, 3 `frame.click`), and each time Playwright previews and serializes all its
attributes: 0.5 to 1.5 s a call locally, 1 to 5 ms with a one-line `srcdoc`. No wait reaches its
limit and nothing is retried. Reusing the frame takes a case from 15.0 to 7.3 s with the same equal
states. Not fixed here. Full measure, tables and how to run it again: `diagrams-cost.md`.

## 3. Risks

**R1 Margin.** Spec figures, not remeasured: `unit` alone took 318 s and 566 s on Windows runners, so
a slow `static-windows-unit` leaves little under 12 min after set-up and compile; the named fallback
is two Windows unit jobs with `--test-shard`. Shard 1 is `diagrams` alone (349 s in one test), which
cannot be split further: with set-up it is the floor of the equality jobs.

**R2 Concurrency.** `static`, `static-unit`, both Windows jobs, `security`, `viewer-graph`, `embed`,
four `visual`, four `equality` run side by side. GitHub documents 20 concurrent jobs on the Free plan
(plan of this account not checked). Two PRs pushed together would queue, so space the five runs.

**R3 Five becomes six.** A matrix job has one result, so `checks` gains one entry. Places: `ci.yml`
`VISUAL_RESULTS`, the literal `"skipped skipped skipped skipped skipped"`, `"$skipped" = 5`, the echo
line and two comments; `test/build/test_visual_scope.py` `SCOPE_JOBS` (line 22), the readers set and
the `checks` needs set (373-389), `_checks()` and its "sixth job" cases (426-465); `CONTRIBUTING.md`
~563; SwRS DELIV-035 lines 132-137; `ci.guidelines.md` rule 13; the two `visual-scope` script
comments. `report` must not gain `equality` in `needs`, so a loop over `SCOPE_JOBS` must not assume it.

**R4 Pinned shapes.**
- `test_check_runner.py`: exact unknown-scope text (447), the job-to-command map (481-483).
- `test_no_merge_commits.py` ~276-286 splits the `ci-static` recipe on `just check &&` and the first
  `elif`; 300 parametrizes `["static", "static-windows"]` for full history and LFS (add both jobs).
- `test_workflows.py`: `PART_2/3/4_CALLS` with `test:equality shard=n-1` (317-347), 137-141 (`just
  audit` read from the recipe), 304-313 preflight order.
- `test/site/howWeTest.test.ts` fails unless `docs/how-we-test.md` names the three new job keys in
  code spans. That file is also in the equality corpus: keep a plain prose paragraph to edit.

**R5 Derived values.**
- Shard count: comments in `justfile` (606-607 "parts 2 to 4 each run a third", 634 "shard 1 to 3"),
  `test/visual/capture.py` 449-451 (also says timeout 15, already stale), `editEqualityCorpus.ts`
  353-359 (case counts per shard), and the header of `editEqualitySharding.test.ts` ("visual parts";
  only its comment would change, not its assertions).
- Timeouts: the four `visual` jobs have 20 min because of equality; `test_workflows.py:422` asserts
  20 and `ci.guidelines.md` rule 11 quotes "up to 13.5 min". `static` 15 and `static-windows` 20 are
  lightened too. Set each to about twice its measured time, none raised.

**R6 Environment.** Both variables reach every step's child processes: `release-tests` runs under
`SKIP` (the checks scopes), the unit tests under `ONLY=unit`. A test that itself runs `run-steps.sh`
or `just check` on a scratch project inherits them. `test_check_runner.py` `_without_skip()` strips
only `SKIP`: strip `ONLY` too.

**R7 Test comparison.** Node suites write junit under `out/reports/<suite>/`. The `release-tests`
pytest call writes none and prints no names: list them with `pytest --collect-only -q` on base and
head and compare the pass counts from the logs. `test/build/test_embed_workflow.py` is not in that
call or any other recipe found, so its assertions on `checks` never run. Pre-existing; not this CR's
scope unless the coder relies on it.

**R8 Conflicts.** `justfile`, `ci.guidelines.md`, `CONTRIBUTING.md`, `AGENTS.md`, the requirements
log and perhaps `scripts/node-test.mjs` are shared with CR local-check-ends-on-windows.

Also seen: `.agents/guidelines/change-requests-lifecycle.guidelines.md:28` lists the visual jobs as
visual evidence. `equality` takes no screenshot, so leaving the line is right.

## 4. Questions for the user

None.

## 5. Evidence plan

Kind: CI and build change. Nothing to see: no screenshot.

| What | Before | After |
|---|---|---|
| Duration, first job created to end of `checks` | the five baseline runs of the spec (12.5 to 18.2 min) | five visual PR runs after the last layout, `justfile` or shard change, no job waiting over 1 min, re-runs counted; median and max |
| Per job | `gh run view --json jobs` on the baseline runs | same on the five runs: median, longest, run ids, longest wait |
| Same tests, same results | names and results from a base run's junit artifacts and logs (pytest: collect-only) | same on a PR run; a formerly run test now skipped fails |
| Scopes and jobs equal the whole | none | `test_check_runner.py` on the real recipes with stubbed steps; `test_visual_scope.py` red, cancelled, skipped new jobs; a test that the `ci.yml` matrix equals `EQUALITY_SHARDS`; `test_workflows.py` for `ci-equality` |
| New targets run | none | locally: one `ci-equality` shard and both unit scopes' commands, last line shown (on Windows run `npm run bundle` then `npm run bundle:web-host` first, else `unit` does not end) |
| `diagrams` cost | CI log of run 51065182605 | `diagrams-cost.md` |

Cannot be shown: the duration on runners not yet seen (five runs are a sample), and a timing on the
push-to-`main` layout before the merge.
