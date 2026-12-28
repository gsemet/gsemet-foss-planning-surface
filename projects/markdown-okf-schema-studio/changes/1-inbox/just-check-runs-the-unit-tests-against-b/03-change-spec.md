# `just check` runs the unit tests on bundles built from the sources

## 1. Goal

A maintainer who runs `just check` gets a result about the sources in the worktree. The unit tests
never load a bundle older than those sources, so a rebase no longer gives a false failure, nor a
false pass.

## 2. What was found

Read on `main` `adea5c41`. This specification's author ran no build and no test: the reproduction
below comes from the record of CR-719, and the first task of this CR is to repeat it (C1).

**The cause.** In the `check` recipe of the `justfile`, `unit` waits for `compile` only. `compile`
(`tsc -p .`) writes `out/src` and `out/test`, not the bundles. Some unit tests open the embedded
Studio in Chromium from `out/embed/host/`, which only `npm run bundle:web-host` writes. When that
folder is there from an earlier build, the tests are new and the page they load is old.

**The case of CR-719** (`work/debugger/diagnosis.md` of that CR). The bundles were built at 10:55, a
rebase at 12:19 brought `2bbbfd56` (Ctrl+A in the embedded Studio), and the four tests of
`studioInChromium.test.js` failed. After `npm run bundle && npm run bundle:web-host`, with no source
change, the four passed. The verification of CR-654 records the opposite: a pass on a stale bundle.

**Which bundle.** By a search of the test sources, `out/embed/host/` is the only bundle of the
worktree that the unit tests load:

| Folder | Written by | Loaded by the unit tests |
| --- | --- | --- |
| `out/embed/host/` | `npm run bundle:web-host` | Yes: the `*InChromium` tests of `test/host-web/`, `diagramElements` and `diagramPick` of `test/page/`, `test/site/cfmSpec.browser.test.ts` |
| `out/embed/page/` | `npm run bundle` | Through the web host, which is built from it |
| `out/bundle/`, `out/test/bundle/` | `npm run bundle` | No: used by the walks, the integration tests and the package |

Today these tests are skipped when `out/embed/host/` does not exist (`launchHost` in
`test/host-web/hostPage.ts`), or when no Chromium can start. They are required in the CI jobs
`visual` and `equality`, which build the web host themselves.

**The build tool.** Both commands run esbuild from a script. esbuild keeps no record between two
runs that says whether an output is up to date, so each run writes every output again. This is known
behaviour of esbuild, not something tried here.

## 3. The decision and how it is applied

From `02-answers.md`, one routine decision of the Chief of Staff, in four parts:

| Decision | Applied as |
| --- | --- |
| Build the bundles the unit tests load before they run | `just unit` builds them, then runs the tests (section 4) |
| Only when stale, if the build tool allows it | The tool does not allow it, so they are built on each run. No staleness check of our own is added: a wrong one would bring the fault back |
| State the time added to `just check` and to CI | Section 5 gives what is known; C8 and C9 measure it at the head |
| CI must not build the same bundle twice | No CI job builds a bundle twice because of this change (C6). For duplicates that already exist, see question 2 |

## 4. What changes

### `justfile`

- The `unit` recipe runs three commands, in this order: `{{ npm }} run bundle`,
  `{{ npm }} run bundle:web-host`, `{{ npm }} run test:unit`. The web host needs
  `out/embed/page/index.js`, which `bundle` writes, so the order matters.
- `just` stops a recipe at its first failed command. A failed build therefore ends `unit` before any
  test runs. `just check` shows `unit FAILED` with the log of the build.
- The comment above `unit` says that it builds the bundles its tests load. The comments of `check`
  say the same where they describe `unit`.
- The list of steps of `check`, their prerequisites and the `ci-static` recipe do not change.

The build is in `unit` and not in a step of its own for two reasons. `just unit` run alone is covered
too. The scopes `checks` and `windows-checks` of `ci-static` skip `unit`, so they build nothing more,
and the job `static` does not build in `check` what `just audit` builds again after it.

### Tests

- `test/build/test_check_runner.py`: a new test runs the `unit` recipe of the real `justfile` with a
  stand-in for npm (`STUDIO_NPM`, as `_ci_visual` in `test/build/test_workflows.py` does) and checks
  the three calls and their order. A second one makes each build fail in turn and checks that
  `test:unit` is not called and that the exit status is not 0.
- The existing tests of the step list and of the CI scopes stay as they are and still pass.

### Requirement

- `SwRS-MDOKFSTUDIO-DELIV-024` (proposed), "The repository check runs its steps in parallel and names
  each result": a new scenario S8. GIVEN bundles older than the sources, WHEN `just check` or
  `just unit` runs, THEN the bundles the unit tests load are built from the current sources before
  the first unit test starts, and a failed build fails `unit` with no test run. Its statement, S1 to
  S7 and the user requirement it derives from do not change.
- The new tests carry `@tests_req SwRS-MDOKFSTUDIO-DELIV-024#S8`. `just requirements-update` runs, and
  `requirements/tiers/log.md` gets a dated entry.

### Documentation

- `CONTRIBUTING.md`, the paragraphs on `just check`: `unit` builds the bundles it loads, and what
  that adds in time.
- `docs/how-we-test.md`, "Unit tests": the same fact beside the command.
- `AGENTS.md`, "Main targets", the entry of `just check`: a few words, no figure.
- `test/host-web/hostPage.ts`, the comment of `launchHost`: it says that a `just check` run has no web
  host, which is no longer true. The code of the function does not change.
- `.agents/guidelines/ci.guidelines.md`: only if it states a time that the measures of C9 change.

## 5. Time added

Known today, from the logs and file times of earlier runs:

| Where | Added by the build | Source |
| --- | --- | --- |
| CI, Linux | About 4 s: 3.5 s for `bundle`, 0.5 s for `bundle:web-host` | Job `viewer-graph` of run 52267279861 |
| CI, Windows | Not known | No log of a Windows CI job that builds them was found |
| Local, Windows | 15 to 50 s in most worktrees of batch-16, 113 s in one under load | Times of the output files, so the start of the build is not counted |

**The build is not the main cost on a local machine.** Where `out/embed/host/` does not exist today,
the tests that need it are skipped. Once it is built, they run, if Chromium is installed (`just dev`
installs it). In the worktrees of batch-16, `unit` took 9 to 24 minutes without the web host, mostly
under 19, and 19 to 32 minutes with it. The machine load differed between these runs, so this is an
order of magnitude. Question 1 is about this cost.

The CI jobs `static-unit` and `static-windows-unit` have no Chromium, so these tests stay skipped
there and only the build is added. Their limits are 10 and 15 minutes; the `static-unit` runs seen
took 4 to 6 minutes.

## 6. Out of scope

- The extension, the embedded Studio and the content of the bundles: no file of `src/` changes.
- Which tests are in `unit`, and the tests themselves.
- The CI jobs `visual`, `equality`, `viewer-graph` and `embed`, which already build what they load.
- `just security`: its tests that read the bundles build them in a folder of their own.
- `just contracts`: it loads no bundle. It also runs no test today, because no file of the repository
  matches its pattern `*.contract.js`. That is a separate matter, reported here and not fixed.
- `out/requirements-chunks`, which two tests of `test/site/` read when it exists. It is generated
  pages, not a bundle; see question 3.

## Evidence

- **C1**: the fault is reproduced first, at the base. Build the web host from sources where
  `hostEditKey` (`src/page/features/textControls.ts`) lacks the change of `2bbbfd56`, restore the
  sources, then run `just check`: tests of `studioInChromium.test.js` fail. If it does not reproduce,
  stop and report.
- **C2**: with the same stale web host, `just check` at the head passes those tests, with Chromium
  installed and none of them skipped.
- **C3**: the false pass is closed too. With a good web host already built, break `hostEditKey` in the
  sources without building: at the base `unit` passes these tests, at the head it fails them. The
  break is then removed.
- **C4**: the new test on the real `justfile` proves the order `bundle`, `bundle:web-host`,
  `test:unit`. It fails when the recipe of the base is put back.
- **C5**: a failed build, of either bundle, ends `unit` with a non-zero status and no unit test run.
- **C6**: no CI job builds a bundle twice because of this change. In the CI logs of the head,
  `static-unit` and `static-windows-unit` show each build once, and `static` and `static-windows` show
  no build of these bundles by `just check`.
- **C7**: the matrix below, one result per line.

  | System | Chromium | `out/embed/host/` before the run | Expected | Proved by |
  | --- | --- | --- | --- | --- |
  | Windows, local | Installed | Stale | Built, web host tests run and pass | C2 |
  | Windows, local | Installed | Absent | Built, web host tests run and pass | A run of `just unit` |
  | Windows, local | Installed | Current | Built again, same result | A second run of `just unit` |
  | Linux, CI | None | Absent | Built, web host tests skipped with the reason "no Chromium" | Job `static-unit` |
  | Windows, CI | None | Absent | Built, web host tests skipped with the reason "no Chromium" | Job `static-windows-unit` |

- **C8**: the time added to `just check` is measured on one machine, base and head, with the web host
  absent and present before the run. The pull request gives the time of the build and of `unit`
  separately.
- **C9**: the time added to `static-unit` and `static-windows-unit` is read in the CI logs of the head
  and given in the pull request. Both jobs stay under their limits. Only the first CI run can prove the
  Windows figure.
- **C10**: `just requirements-lint` passes with the new scenario and its markers.
- **C11**: `just check` passes on the rebased head, and the CI of the pull request is green at the same
  commit.

## Questions for the Chief of Staff

1. **When `out/embed/host/` does not exist, should `just unit` build it?** Sections 4 and 5 follow the
   decision as written: yes, always. Each local `just check` then also runs the web host tests, the
   long edit equality tests included, for perhaps 10 minutes more. The other way is to rebuild only
   when the folder exists and otherwise leave these tests to the CI jobs `visual` and `equality`, as
   today. No test would load a stale bundle either way, and the CI unit jobs would build nothing. The
   answer changes the `unit` recipe, S8, C7 and C9.
2. **Does "CI must not build the same bundle twice" cover the duplicates that already exist?** Two were
   found: `just ci-equality` runs `bundle:web-host`, then `test:equality` runs it again (about 0.5 s),
   and the job `security` runs `bundle` twice, for the VSIX and for the embed package (a few seconds).
   The specification reads the decision as covering only what this CR adds, and leaves both.
3. **Is a stale `out/requirements-chunks` to be handled here?** It can mislead two tests in the same
   way. The specification leaves it out: it is not a bundle, and generating it took about 80 s in CI.
