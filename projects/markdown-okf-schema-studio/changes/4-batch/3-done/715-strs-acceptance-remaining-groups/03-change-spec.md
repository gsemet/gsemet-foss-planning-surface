# Use case walks: strict coverage mode and a check on both columns

## Goal

On the published requirements site, every path of every use case shows a "Tested by" and an "Accepted by", and stays that way: a change that leaves one of them empty no longer passes the checks.

A use case that no test can prove shows "waived" and the reason under both columns. None is waived today, and none is planned.

This is the last change of the series. The 13 `strs-walks-<scope>` changes and `strs-scenarios-editing` write the missing tests. This one makes the result compulsory. The product does not change: nothing under `src/` is edited.

## Words

- **Path**: one declared way through a use case, `S1`, `S2`..., in the `scenarios:` of a StRS.
- **Scenario**: one `### Scenario S<n>` of a SwRS, declared in its `scenarios:`.
- **Tested by**: a test marked `@tests_req <ID>#S<n>`. For a path, it is outside `test/integration/`.
- **Accepted by**: a test marked `@accepts_req <StRS-ID>#S<n>`.
- **Waiver**: `acceptance_exemption: true` with a non-blank `acceptance_exemption_reason`, on a whole StRS.
- **Strict mode**: the okfreq coverage mode `linked-swrs-and-acceptance-paths`. The mode today is `linked-swrs-and-validation-test`.
- **Live**: a requirement that is neither `deprecated` nor `superseded`.

## Decisions

| Decision | What it means here |
| --- | --- |
| Every declared path of every live StRS, both columns (the owner, 2026-11-27) | The check reads each path, not each use case. |
| The coverage-mode switch and its gate come last (the owner, 2026-11-26) | This change, after the 14 others. The specification of CR-505 is the design. Its gate (item B9) refuses a path not accepted, a scenario not tested and a StRS with no `scenarios:`. |
| Strict mode plus a check of our own on "Tested by" (strs-acceptance-Q5) | The same gate also refuses a path with no "Tested by". One check refuses the four gaps of section 3, because the strict mode alone only warns (told to the owner on 2026-12-26). |
| A waived StRS passes both, and shows "waived" with its reason under both columns (2026-11-27; walks-trust-Q1: in this last change) | Section 2. This replaces "in the first change" (strs-acceptance-Q6). |
| The waiver under "Tested by" is drawn in this project's site code, not in okf-schema (strs-acceptance-Q11) | Section 2, in `test/site/requirementsSite/frame.ts`. |
| A gap that comes from outside the series is filled by this change, by the rules of the series; it stops if a new use case walk is needed (strs-acceptance-Q10) | Section 7. |
| Each waiver goes back to the owner, one by one; slow or expensive is no reason (Q6) | No waiver is set here. The check prints how many there are, so that a new one is seen in review. |
| CI unchanged (Q4) | The check is a line of `just requirements-lint`, which already runs in the job `static`. |
| Strict marker rule unchanged (2026-11-26), with the exceptions the owner agreed to | The check accepts the exceptions as they are marked (section 3). It knows no bench, no folder and no list of exceptions: `just check-markers` holds where a marker may sit. |
| All changes of the series are in batch-16 (Q9). Spec critic: no | |

## State at `8ff00b5e`

`strs-walks-trust` is merged in this commit. The 13 other changes of `depends.json` are not.

- 108 live StRS with 184 paths: 168 have no "Tested by", 146 no "Accepted by", 139 neither. No StRS has a waiver, and each one declares its paths.
- 635 live SwRS with 3,289 scenarios: 663 have no test, 3 of them on SwRS exempt from markers. Each one is in the scope of one of the 13 changes still to come: there is no gap from outside the series yet.
- The switch was tried on a copy of this commit, with okf-schema 0.21.0, the version of `uv.lock`:
  - `okfreq validate` and `okfreq lint --check` still pass, with 79 warnings `W004` (a StRS with no acceptance at all). **The strict mode alone refuses no empty column**: this is why the check covers both.
  - `okfreq update-coverage` adds two generated fields, `tested_in_files` and `accepted_in_files`, to each of the 108 StRS. No SwRS changes.
  - 13 of the 108 StRS count as covered.
  - A `.venv` with an older okfreq gives other results: 0.19.0 reports errors `E10` on this bundle and rewrites SwRS files. Run `just dev` in the worktree first.
- okfreq draws the page of a use case. In strict mode it shows a waiver under "Accepted by" only. Under "Tested by" it still shows the files, or 0.

## What changes

### 1. The switch

- `requirements/config.yml`: `strs_test_coverage_mode: linked-swrs-and-acceptance-paths`.
- `just requirements-update`, with the files it generates. The 108 StRS get their two generated fields. 17 of them are `approved`: a generated field is not a change of meaning, so `approved_by` and `approved_at` stay as they are.

What the mode then counts:

| | Before | After |
| --- | --- | --- |
| A SwRS is tested when | one marker names it | every scenario it declares has a marker |
| A StRS is covered when | its SwRS are tested, and one `@tests_req` names it | its SwRS are tested or exempt, and every path is accepted, or the StRS is waived |

### 2. The waiver under both columns

okfreq writes the body of each page, and `test/site/requirementsSite/` puts it in the frame of the site. The frame already corrects one thing in a body: `homeBody` of `frame.ts` replaces the title of the home, and stops the build when it does not find it. The waiver is done in the same way, here and not in okf-schema (strs-acceptance-Q11): there, a waiver is about the acceptance only, for every project that uses it.

- A new function in `frame.ts`, used by `pageDocument` on the pages of level `use-case`. For each path that okfreq shows as waived, the content under "Tested by" becomes what okfreq writes under "Accepted by": the word "waived" in the heading, the badge and the reason.
- It applies whether or not a marker names the path, as "Accepted by" does today.
- A page with no waiver is not changed by one byte.
- If a body has a waived path but not the two columns in the expected form, the build stops with a message that names the use case. A new version of okfreq cannot make the waiver disappear unseen.

The figures of the home stay those of okfreq: they count real markers, so a waived path is never counted as tested or accepted.

### 3. The check: `scripts/check_scenario_coverage.py`

**What it reads.** The bundle (`requirements/config.yml` and the frontmatter of each requirement) and the output of `okfreq trace requirements --json`, whose `scenario_markers` gives each marker with its requirement (`id`), its scenario (`fragment`) and its file. It reads YAML with `ruamel.yaml`, as `check_main_paths.py` and `check_requirement_wording.py` do. It does not use `okfreq generate-report`: on the run of `98d52a9f`, that took 38 s in the job `static`, against 4 s for the trace.

**What it refuses.** For each live requirement, one line per requirement and per rule, with the file first:

| Rule | Message after `<path of the file>: ` |
| --- | --- |
| A path with no `@tests_req`, StRS not waived | `StRS-X: paths with no "Tested by": S1, S3` |
| A path with no `@accepts_req`, StRS not waived | `StRS-X: paths with no "Accepted by": S2` |
| A StRS that declares no `scenarios:` | `StRS-X: no scenarios: declared` |
| A scenario with no `@tests_req`, SwRS not exempt | `SwRS-X: scenarios with no test: S2, S4` |

- A waiver counts only when it is `true` with a non-blank reason. The same holds for the exemption of a SwRS (`annotation_exemption` and `exemption_reason`).
- **Exit codes.** 1 when a line is printed. 2, with one line that says why, when the mode of `config.yml` is not the strict one, or when the trace is missing or cannot be read: the check never passes on data it did not get. 0 otherwise, with this last line:
  `scenario coverage: <n> use cases, <p> paths tested and accepted, <w> waived; <s> scenarios tested`.
- **The exceptions pass as they are marked**, with no list in the script. These are the paths whose "Tested by" is not an ordinary walk of `test/walks/`, or rests on an exception:

| Path | Its "Tested by" is in | Agreed in |
| --- | --- | --- |
| TRUST-005 S2, TRUST-006 S1 | `test/security/` | walks-trust-Q3, Q2 |
| WORK-007 S1 | `test/security/` | walks-workspace-Q1 |
| DELIV-002, DELIV-003 and DELIV-004 | `test/build/`, `test/site/` | walks-delivery-Q1, Q2 |
| DELIV-001; DELIV-005 to DELIV-007 | `test/walks/`; `test/embed/` | walks-delivery-Q3 |
| EMBED-001 | `test/host-web/` | walks-delivery-Q1, applied by `strs-walks-embed` |
| REVIEW-008 S1 | `test/core/comments/` | walks-review-Q2 |
| PREVIEW-014 S2 | `test/visual/` | no exception: the path stays in the page |

**Where it runs.** In the recipe `requirements-lint` of the `justfile`, after `check_requirement_wording.py`: one line writes the trace under `out/reports/requirements/`, in a file of its own, and the next runs the check on it. The recipe is part of `just check`, and in CI of the job `static`.

**Its tests.** `test/build/test_check_scenario_coverage.py`, added to the list of the recipe `release-tests`. The shipped bundle can hold no refusal, so the tests use small prepared bundles and traces. The shipped bundle is checked by `just requirements-lint` itself.

### 4. Tests of the site

- `test/site/requirementsSite/okfreqChunks.test.ts`: the page of a waived use case, drawn by okfreq in strict mode (the bundle `waivedAcceptancePaths`), goes through the frame. Both columns show the badge and the reason, for the use case with test markers and for the one without. The present checks of okfreq's own body stay.
- `test/site/requirementsSite/frame.test.ts`: a page with no waiver is unchanged; a waived body in another form stops the build.
- `test/site/requirementsSite/chunks.test.ts`, on the real requirements: today one listed file in the whole site is enough. The test becomes stricter: under both columns, each path lists at least one file or shows the waiver.

These run in the job `viewer-graph`, except `frame.test.ts`, which runs with the unit tests.

### 5. Requirements

- **A new SwRS** for the check, made with `okfreq new`: scope `delivery`, derived from `StRS-MDOKFSTUDIO-DELIV-002` like the marker check (DELIV-022) and the wording check (DELIV-037), `proposed`.
  - Title: "The requirements lint refuses a path or a scenario with no test".
  - Description: "When a maintainer runs the requirements lint, Markdown OKF Studio SHALL fail and name each use case path with no test or no acceptance, unless the use case is waived, and each behaviour scenario with no test, unless the behaviour is exempt from markers."
  - Scenarios: everything is marked; a path with no "Tested by"; a path with no "Accepted by"; a scenario with no test; a waived use case and an exempt behaviour pass; a waiver with a blank reason does not count; a StRS with no `scenarios:`; another coverage mode, or no trace.
- **`SwRS-MDOKFSTUDIO-DELIV-036`**: the waiver is in place of the tested files and of the accepted files. The title stays. The description, the statement, S2 and the verification notes change. S2 also says today that the project uses the other mode, which stops being true; what okfreq does in that mode stays, with its test. The new function of `frame.ts` carries `@implements_req` for this SwRS.
- **`SwRS-MDOKFSTUDIO-DELIV-001`** S5: "1 covered" is a figure of the former mode. Its GIVEN names that mode.
- `requirements/tiers/log.md`: a dated entry, with the figures before and after (paths tested, paths accepted, StRS covered, scenarios tested).

No StRS changes, except its generated fields.

### 6. Documentation

- `docs/how-we-test.md`:
  - the line that names the mode, and what "covered" now means: the acceptance decides it, and "Tested by" is held by the check;
  - `just requirements-update` also writes the generated fields of the StRS;
  - the new script in the commands of `just requirements-lint`;
  - the introduction, which says that the page ends with what is not enforced yet;
  - the section "What is not enforced yet" goes away, as `test/site/howWeTest.test.ts` asks in strict mode. What stays true in it (the wording warnings that do not block; paths accepted by suites of `integration`) moves to the section it belongs to, if it is not there already.
- `requirements/guidelines/project.guidelines.md`:
  - "Benches": the mode, and what the check refuses;
  - "During a change": a change that adds a path adds its walk and its acceptance, and a change that adds a scenario adds its test, in the same pull request. A waiver needs the owner's agreement, one by one. The mention of the section "What is not enforced yet" goes away.
- `CONTRIBUTING.md`: the paragraph on the pages of the requirements site (the waiver under both columns, the mode of the project), and what `just requirements-lint` refuses.
- `.agents/glossary/common.md`: "Waiver", shown under both columns and accepted by the check.
- `AGENTS.md`, "Main targets", and the comment of the recipe in the `justfile`: what `just requirements-lint` refuses.

### 7. Gaps from outside the series

Another change of batch-16 may add a path or a scenario with no test before this one starts. The switch cannot pass with such a gap, so this change fills it (strs-acceptance-Q10). The changes of the series fill the gaps of their scope that are on the base of their own pull request, late additions included. A gap is therefore from outside the series when the path or the scenario reached `main` after the pull request of its scope, or is in a scope whose change did not have to fill it. `git log -S` on the requirement file shows which. Any other gap is a stop (see the end).

The rules of the series apply:

- **Existing tests first.** A test that already proves the scenario takes its marker. A test that proves a part of it is completed, and keeps its assertions and its markers. A new test is written only when no test comes close.
- **Strict marker rule.** Every state and outcome that the path or the scenario names is checked by the tests marked for it. A marker is never placed by guess.
- **A path** is filled only by completing an existing test into the whole walk, or an existing walk in real VS Code into its acceptance. If a new use case walk is needed, in simulation or in real VS Code, the coder stops and reports.
- A difference between the requirement and the product is reported. Neither `src/` nor the text of a StRS is changed here.

### 8. Commits

The gaps of section 7, if any, come first, in a commit of their own. The switch, its generated files, the check with its SwRS and the documentation that depends on the mode are one commit: each part fails without the others. The waiver on the site can come before it, in a commit of its own.

## What it changes for the next pull requests

- A pull request that adds a use case path needs both tests, and one that adds a scenario needs its test. Otherwise `static` is red.
- The check counts markers. It does not run the tests. The acceptance itself still runs on a push to `main` or on demand.
- A branch open during the switch takes the new generated fields by a rebase, then `just requirements-update`.

## Where it runs

| Host | The check (`requirements-lint`) | Its tests (`release-tests`) | Pages with a waiver, real pages |
| --- | --- | --- | --- |
| Developer, Windows included | `just check` | `just check` | `just ci-viewer-graph` |
| Linux, pull request and `main` | `static` | `static` | `viewer-graph` |
| Windows, pull request and `main` | not run, as today | `static-windows` | not run |

`requirements-lint` took 105 s of the 8 minutes of `static` on the run of `98d52a9f`. The check adds one trace, about 4 s there.

The site is published with a release: the owner sees the result on GitHub Pages at the next one.

## Out of scope

- Any change under `src/` or `.github/`.
- A waiver on any StRS.
- A walk, an acceptance or a scenario test that belongs to one of the 14 other changes.
- A new use case walk, for any path (strs-acceptance-Q10).
- The text of a StRS.
- A change in okf-schema, or an upgrade of it.
- When the acceptance and integration jobs run (Q4).
- The advisory wording warnings of `scripts/check_requirement_wording.py`.

## Evidence

Every check reads the files of the head under test, unless a prepared copy is named.

- **C1**: `requirements/config.yml` has `strs_test_coverage_mode: linked-swrs-and-acceptance-paths`, and `just requirements-lint` passes. The pull request quotes the last line of the check: every path tested and accepted, 0 waived.
- **C2**: `okfreq validate` prints no error, no `W003` and no `W004`.
- **C3**: a count made apart from the script, from `okfreq trace requirements --json` and the declared `scenarios:`, gives the same numbers of use cases, paths and scenarios as the line of C1.
- **C4**: on a throwaway copy of the head, three markers are removed one at a time: the only `@tests_req` of a path, the only `@accepts_req` of a path, the only `@tests_req` of a SwRS scenario. Each time, `just requirements-update` is run on the copy, since a stale generated field would stop the recipe before the check. Then `just requirements-lint` fails, and the check names the file, the requirement and the scenario.
- **C5**: `test/build/test_check_scenario_coverage.py` passes. On prepared bundles, as the shipped one holds no such case, it covers each rule, a waived StRS with no marker, a waiver with a blank reason, an exempt SwRS, a retired requirement, another coverage mode, and a trace that is missing or broken.
- **C6**: each path of the table of exceptions of section 3 passes the check, and the script names none of these requirements and no test folder.
- **C7**: on the page of a waived use case, drawn by okfreq from a prepared bundle (no shipped StRS is waived) and put in the frame, each path shows "waived" and the reason under "Tested by" and under "Accepted by", with and without test markers. A screenshot is in the pull request.
- **C8**: a waived body without the expected columns stops the build with a message that names the use case.
- **C9**: on the site built from the real requirements, the page of every live StRS lists at least one file under each column for each path. `chunks.test.ts` checks it in `viewer-graph`, where it is not skipped.
- **C10**: the home of that site shows "StRS paths tested" and "StRS paths accepted" complete, and every StRS covered. The pull request gives a screenshot, and the figures before and after. The screenshots show no user name and no home folder.
- **C11**: in the 108 StRS, and any added since, the difference with the base is only `tested_in_files` and `accepted_in_files`. `approved_by` and `approved_at` do not change.
- **C12**: `test/site/howWeTest.test.ts` passes with no change to its assertions. No maintained page still says that the project uses the former mode, or that a path with no acceptance is not refused: a search for `linked-swrs-and-validation-test` finds only dated log entries, tests, and texts on what okfreq does in that mode.
- **C13**: the new SwRS and DELIV-036 have a marker on each scenario, and `just check` passes with no growth of a baseline.
- **C14**: the pull request CI is green at the final head. The pull request gives the time of `requirements-lint` and of `static` before and after.
- **C15**: the difference with the base holds no file under `src/` or `.github/`, no change of the version of okf-schema, and no StRS with `acceptance_exemption: true`.
- **C16**: the pull request lists each gap filled under section 7: the path or the scenario, the change that added it, and the test that now proves it. It says "none" when there was none. Each of these tests checks every state and outcome its path or scenario names, and passes in the CI of the final head. For a test that runs only on `main` or on demand, the pull request links a run of `gh workflow run ci.yml --ref <branch> -f heavy=true` at that head.

## The coder stops and reports when

- one of the 14 changes of `depends.json` is not in the base;
- the check finds, on the base, a gap that one of them had to fill: the report lists the paths and scenarios, and no marker is placed to silence the check;
- a gap from outside the series needs a new use case walk (section 7);
- a use case seems to need a waiver: it is the owner's decision, never the coder's;
- okfreq does not behave as "State" says: the fields of the trace, the pages, or the generated fields.

## Questions for the Chief of Staff

None. The two questions of the first version are answered by strs-acceptance-Q10 (section 7) and strs-acceptance-Q11 (section 2).
