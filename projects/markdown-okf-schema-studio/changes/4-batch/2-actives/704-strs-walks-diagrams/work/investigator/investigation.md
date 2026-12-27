# CR-704 investigation: diagrams walks
Smallest change: no `src/` edit. Walk bench options, walks and fixtures, one `diagrams` acceptance shard with `just dev-ci plantuml`, markers, docs. `test:walks` needs no work.
Questions for the user: none.
Risks:
- R1 No PlantUML JAR on this machine
- R2 Real VS Code has no process port to log the JAR starts
- R3 Steps added to one shard break two step equalities
- R4 Limits and lists written for two acceptance groups
- R5 The bench has a fixed memory workspace and an inert watcher and settings
- R6 Ubuntu's JAR is old and its path unchecked

## Files and entry points

Read only; no test, build or requirements command was run. Paths are in the worktree.

**`test:walks` is done on the base.** `package.json:478` has the script, and `ci-visual` part 3 runs it with `STUDIO_REQUIRE_CHROMIUM=1`. `scripts/visual-scope-paths.txt` covers `test/walks/` and `test/integration/fixtures/acceptance/` by prefix, so new files there need no line. Nothing in section 5 about moving the walks is left to do.

**Bench, `test/walks/bench.ts`** (`openWalk`; patterns `delivery.test.ts`, `trust.test.ts`, commit bce0f3ae):

| Need of the spec | Today | Change |
| --- | --- | --- |
| Files that change | watcher stub returns inert events; `capabilities.watch` is already true | keep each `watch(base, pattern)`; a bench write updates memory and fires create/change to the matching ones |
| User settings that change | `get` returns the default; `onDidChange` never fires; the manager does not subscribe | a mutable store, plus `host.settings.onDidChange` to `manager.events.onSettingsChanged`, as `src/session/activation.ts:195` |
| Programs that run | `processes.run` rejects | option: `createNodeProcessRunner()` wrapped to record starts, ends and concurrency |
| Engine not served | `serve()` serves every bundle file | option: 404 for one file of `out/bundle/` |
| Documents opened | `navigation.showDocument` already pushes to `record.openedLinks` | little or none |

- The watchers come from `src/session/dependencyWatch.ts` (one per folder, pattern `*`) and `sharedWatchers.ts` (folder plus escaped file name). `hostEvents.ts` `refreshReferencedPath` takes the event.
- A 404 is enough for a missing engine: `src/page/modules/diagramRuntime.ts` shows "... renderer is not available" on the script's error, and the host never reads the engine file (`webviewScripts.ts`).

**Acceptance.** New `test/integration/acceptance/diagrams.acceptance.ts` and `diagrams.vsix.acceptance.ts`. Patterns: `rendering-core.acceptance.ts`, `trust-security.vsix.acceptance.ts` (`windowKind = "vsix"`, `installedStudio()`), and `withFixturePreview` in `support.ts`, which the VSIX file must not import (spec). `acceptanceRunner.ts` and `test/build/runnerArgs.test.ts` need no edit (the latter passes its own file list).

**Live chart.** `test/integration/realInput/liveChart.ts` (`scenarioLiveChart`) already has the hover, the theme toggle, the policy-violation listener, the capture and the DIAG-022 S2/S4 markers.

**CI and set-up.** `justfile` `dev-ci` (from line 63; the `case`, then `[[ STAGE == visual ]] || exit 0`, then apt). `.github/workflows/ci.yml` `acceptance` (lines 748-797), apt restore to copy from `viewer-graph` or `embed`. `test/build/test_workflows.py:936`, `test/build/test_perf_workflows.py:62`.

**Docs.** `docs/how-we-test.md:273`; `requirements/guidelines/project.guidelines.md` "Benches"; `CONTRIBUTING.md`; `justfile` comment and error text (lines 60-62 and 80); `AGENTS.md:70`; `.agents/guidelines/ci.guidelines.md` rules 4 and 11.

## Risks

**R1 No PlantUML JAR on this machine.** Java 21 is there (`JAVA_HOME`); `plantuml` and `dot` are not on `PATH`, `STUDIO_PLANTUML_JAR` is unset. DIAG-003 S1 would skip, and the spec wants it proved before the push. Proposal: a released JAR in its own new folder under the worktree's `out/` (ignored by git), named by `STUDIO_PLANTUML_JAR`. Not under `work/`, which the planning repository does not ignore. Three sequence diagrams need no Graphviz.

**R2 Real VS Code has no process port to log the JAR starts.** C6 asks both DIAG-003 S1 walks for the command, JAR, one start per diagram and at most two at once. The bench wraps the runner; the acceptance walk runs inside the extension host and must observe there, without replacing the program: wrap `child_process.spawn` (`processRunner.ts` calls it through the module) or subscribe to Node's `diagnostics_channel` "child_process". Neither is checked against the built bundle (not built yet). Prove the recorder sees a start before trusting a count. The renderer also caches SVG by source and JAR for the process's life (DIAG-047): use three distinct diagrams that no earlier walk of the file drew with the JAR.

**R3 Steps added to one shard break two step equalities.** `test_workflows.py` asserts acceptance set-up steps == integration's; `test_perf_workflows.py` asserts perf's == acceptance's. Conditional steps and a conditional `just dev-ci` line break both. Both tests are named by the spec; leave the comparison exact for everything but the diagrams-only steps. In the `justfile`, `test_embed_workflow.py` and `test_security_scan_summary.py` also cut the recipe by its header, its `security)` branch and its first blank line: keep the three.

**R4 Limits and lists written for two acceptance groups.**
- Matrix: `[rendering-core, diagrams, trust-security]` (order of `e2eGroups.ts`; a test checks it).
- Limits, shared by all shards: job 5, step 3, with a comment citing run 51963048467 (trust-security, 95 s and 62 s). The spec sets 30/20 for the first heavy run, then lowers. Diagrams becomes the slowest shard and also installs packages: rewrite the comment with its figures.
- The lowered job limit must survive a cache miss: the job only restores, so a new runner image downloads PlantUML, Graphviz and their Java from a mirror the recipe's comment calls sometimes very slow.
- "`rendering-core` and `trust-security`" is written out in `how-we-test.md:273` and again in the "Benches" section.

**R5 The bench has a fixed memory workspace and an inert watcher and settings.** `WORKSPACE` is a module constant under a path that does not exist. DIAG-003 S1 needs a real temporary folder (the process starts in it), so the root becomes per walk. The renderer checks the JAR and Java with `host.files.stat` (`plantUmlRenderer.ts`), and the memory file system knows no outside file: fall back to the disk for paths outside the workspace. Keep every new option off by default, so the delivery and trust walks behave as today. Allow the missing-engine 404 in the "a walk fakes no answer of the host" rule.

**R6 Ubuntu's JAR is old and its path unchecked.** The 24.04 package is, from my own knowledge and not checked, a 1.2020 release, far behind the built-in engine (`@plantuml/core` 1.2026.10). Keep the three DIAG-003 S1 diagrams plain. The path `/usr/share/plantuml/plantuml.jar` waits for `dpkg -L plantuml` in the first heavy run.

## Evidence plan

Kind of change: tests, fixtures, CI, requirement markers and docs. The product does not change, so there is nothing to see in it: no before and after screenshot.

| What | Before | After | Technique |
| --- | --- | --- | --- |
| 18 paths, 31 scenarios (C1, C2, C9) | `just requirements-report` on the base, before the first marker | same report and the built site: 18/18 "Tested by" and "Accepted by" | report figures, table of the 31 |
| Bench walks (C3, C4) | walks of `test:walks` without diagrams | each diagrams walk passes, none skipped; each fails on a temporary break in `src/`, never committed | test log, the failing assertion per walk |
| Real VS Code (C5, C7, C8, C10, C14) | heavy run of the base | green `acceptance (diagrams)` and integration | `gh workflow run ci.yml --ref <branch> -f heavy=true`; run link, times |
| Real JAR (C6) | none | command, JAR, version, starts, in both walks | the walks' diagnostics |
| Unchanged product, workflow tests (C11, C13, C15) | - | `just check` green; no `src/` in the diff | logs, `git diff --stat` |
| Visual time (C12) | `visual-3` time on the base | with the walks, each job under 9 minutes | CI job times |

Cannot be shown on this machine, only in CI: `just dev-ci plantuml`, the Ubuntu JAR and its path, the installed VSIX under Xvfb, the added CI time. Logs quoted in the pull request come from the runner, or have the home folder removed.
