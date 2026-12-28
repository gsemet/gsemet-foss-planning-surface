# `just check` runs the unit tests on bundles built from the sources

## 1. Goal

A maintainer who runs `just check` gets a result about the sources in the worktree. The unit tests
never load a bundle older than those sources, so a rebase no longer gives a false failure, nor a
false pass.

## 2. What was found

Read on `main` `adea5c41`. The author of this specification ran no build and no test: the
reproduction below comes from the record of CR-719, and the first task of this CR is to repeat it
(C1).

**The cause.** In the `check` recipe of the `justfile`, `unit` waits for `compile` only. `compile`
(`tsc -p .`) writes `out/src` and `out/test`, not the bundles. Some unit tests open the embedded
Studio in Chromium from `out/embed/host/`, which only `npm run bundle:web-host` writes. When that
folder is there from an earlier build, the tests are new and the page they load is old.

**The case of CR-719** (`work/debugger/diagnosis.md` of that CR). The bundles were built at 10:55. A
rebase at 12:19 brought `2bbbfd56` (Ctrl+A in the embedded Studio), and the four tests of
`studioInChromium.test.js` failed. After `npm run bundle && npm run bundle:web-host`, with no source
change, the four passed.

**Which bundle.** By a search of the test sources, `out/embed/host/` is the only bundle of the
worktree that the unit tests load:

| Folder | Written by | Loaded by the unit tests |
| --- | --- | --- |
| `out/embed/host/` | `npm run bundle:web-host` | Yes: the `*InChromium` tests of `test/host-web/`, `diagramElements` and `diagramPick` of `test/page/`, `test/site/cfmSpec.browser.test.ts` |
| `out/embed/page/` | `npm run bundle` | Through the web host, which is built from it |
| `out/bundle/`, `out/test/bundle/` | `npm run bundle` | No: used by the walks, the integration tests and the package |

**When the folder does not exist**, these tests are skipped (`launchHost` in
`test/host-web/hostPage.ts`, `launchOrSkip` in `test/site/cfmSpec.browser.test.ts`). They are
required in CI jobs that build the web host themselves: `visual` and `equality`, and `viewer-graph`
for `cfmSpec`.

**The build tool.** Both commands run esbuild from a script. esbuild keeps no record between two
runs that says whether an output is up to date, so each run writes every output again. This is known
behaviour of esbuild, not something tried here.

## 3. The decisions and how they are applied

All are decisions of the Chief of Staff in `02-answers.md`.

| Decision | Applied as |
| --- | --- |
| Build the bundles the unit tests load before they run | `just unit` builds them, then runs the tests (section 4) |
| `just unit` rebuilds the web host only when `out/embed/host/` already exists; otherwise those tests stay with the CI jobs, as today, with no new local minutes for them | The recipe tests for the folder first. Without it, `unit` does exactly what it does today |
| Only when stale, if the build tool allows it | The tool does not allow it, so an existing web host is rebuilt on each run. No staleness check of our own is added: a wrong one would bring the fault back |
| State the time added to `just check` and to CI | Section 5; measured by C8 and C9 |
| CI must not build the same bundle twice | The CI unit jobs have no `out/embed/host/`, so they build nothing (C6) |
| Duplicate builds that CI already has, and a stale `out/requirements-chunks`, are out of scope | Section 6 |

## 4. What changes

### `justfile`

- The `unit` recipe becomes:
  1. if the folder `out/embed/host` exists: `{{ npm }} run bundle`, then
     `{{ npm }} run bundle:web-host`;
  2. `{{ npm }} run test:unit`, as today.
- The order of the two builds matters: the web host is built from `out/embed/page/index.js`, which
  `bundle` writes.
- A failed build, of either bundle, ends `unit` with a non-zero status before any test runs. `just
  check` then shows `unit FAILED` with the log of the build.
- The condition is written so that it works in the `sh` of Git for Windows too, which `just` uses on
  Windows.
- The comment above `unit` says that a web host already built is rebuilt first, and that without one
  its tests are skipped and left to CI. The comment inside `check` that explains why `unit` waits for
  `compile` gets the same fact in a few words.
- The list of steps of `check`, their prerequisites, `ci-static` and every other recipe stay the same.

The build is in `unit`, not in a step of its own, so that `just unit` run alone is covered too.

### Tests

- `test/build/test_check_runner.py`: new tests run the `unit` recipe of the real `justfile` in a
  temporary folder, with a stand-in for npm that logs its calls (`STUDIO_NPM`, as `_ci_visual` in
  `test/build/test_workflows.py` does):
  - with `out/embed/host/`: the calls are `run bundle`, `run bundle:web-host`, `run test:unit`, in
    this order;
  - without it: the only call is `run test:unit`;
  - with it, and each build failing in turn: `run test:unit` is not called and the exit status is
    not 0.
- The existing tests of the step list and of the CI scopes stay as they are and still pass.

### Requirement

- `SwRS-MDOKFSTUDIO-DELIV-024` (proposed), "The repository check runs its steps in parallel and names
  each result": a new scenario S8, "The unit tests load no stale web host". GIVEN a web host bundle
  built earlier in `out/embed/host/`, WHEN `just check` or `just unit` runs, THEN the page bundle and
  the web host are built from the current sources before the first unit test starts, and a failed
  build fails `unit` with no test run; without that folder nothing is built and the tests that need it
  are skipped.
- Its statement, S1 to S7 and the user requirement it derives from do not change.
- The new tests carry `@tests_req SwRS-MDOKFSTUDIO-DELIV-024#S8`. `just requirements-update` runs, and
  `requirements/tiers/log.md` gets a dated entry.

### Documentation

- `CONTRIBUTING.md`, "Checks", the paragraphs on `just check`: when `unit` builds, and the time that
  adds.
- `docs/how-we-test.md`, "Unit tests": the same fact beside the command, and how to run the web host
  tests locally (build the web host once, then `just unit` keeps it current).
- `test/host-web/hostPage.ts`, the comment of `launchHost`: it says that a `just check` run has no web
  host. It becomes: it has one only when it was built earlier, and `just unit` then rebuilds it. The
  code of the function does not change.

## 5. Time added

| Where | Added | Source |
| --- | --- | --- |
| CI, every job | Nothing: no job that runs `unit` has `out/embed/host/` | `ci.yml`, and the `dev-ci` and `ci-static` recipes |
| Local, no `out/embed/host/` | Nothing | The recipe builds nothing |
| Local, with `out/embed/host/` | The two builds: 15 to 50 s in seven worktrees of batch-16, 76 s and 113 s in two others (Windows) | Times of the output files, so the start of the build is not counted; the load of the machine is not known |

In the third row the web host tests already run today, on the old page, so only the build is new. 17
of the 39 worktrees of batch-16 hold the folder.

`just preflight` empties `out/` first, so its `unit` builds nothing either.

## 6. Out of scope

- The extension, the embedded Studio and the content of the bundles: no file of `src/` changes.
- Which tests are in `unit`, what they assert, and when they are skipped.
- Building the web host where it does not exist.
- `npm run test:unit` called directly: it runs the tests only, as today.
- The duplicate builds CI already has: `just ci-equality` and `test:equality` both run
  `bundle:web-host`, and the job `security` runs `bundle` for the VSIX and for the embed package.
- A stale `out/requirements-chunks`, which two tests of `test/site/requirementsSite/` read when it
  exists.
- `just security`: its tests that read the bundles build them in a folder of their own.

## Evidence

- **C1**: the fault is reproduced first, at the base, on a machine with Chromium. In `hostEditKey`
  (`src/page/features/textControls.ts`), remove the line that `2bbbfd56` added
  (`if (isEmbeddedPage(rt.context)) runEditCommand(command);`), run `npm run bundle` and
  `npm run bundle:web-host`, restore the source, then run `just check`: tests of
  `studioInChromium.test.js` fail. If they do not, stop and report.
- **C2**: with the same stale web host, `just check` at the head passes those tests, none of them
  skipped.
- **C3**: the false pass is closed too. With a current web host built, remove the same line from the
  sources and build nothing: at the base `unit` passes the tests of `studioInChromium.test.js`, at the
  head it fails some of them. The line is then restored.
- **C4**: the new tests on the real `justfile` prove the order `bundle`, `bundle:web-host`,
  `test:unit` when the folder exists. They fail when the recipe of the base is put back.
- **C5**: a failed build, of either bundle, ends `unit` with a non-zero status and no unit test run.
- **C6**: no CI job builds a bundle because of this change. In the CI logs of the head, `static-unit`
  and `static-windows-unit` show no `run bundle` and no `run bundle:web-host`.
- **C7**: the matrix below, one result per line.

  | System | Chromium | `out/embed/host/` before the run | Expected | Proved by |
  | --- | --- | --- | --- | --- |
  | Windows, local | Installed | Stale | Rebuilt, web host tests run and pass | C2 |
  | Windows, local | Installed | Current | Rebuilt, same result | A second run of `just unit` |
  | Windows, local | Installed | Absent | Not built and still absent after the run, web host tests skipped with "out/embed/host/ is not built" | A run of `just unit` |
  | Linux, CI | None | Absent | Not built, web host tests skipped as today | Job `static-unit` |
  | Windows, CI | None | Absent | Not built, web host tests skipped as today | Job `static-windows-unit` |

- **C8**: the time added to `just check` is measured on one machine, at the base and at the head, with
  `out/embed/host/` present. The pull request gives the time of the two builds and of `unit`
  separately, and says that nothing is added without the folder.
- **C9**: the pull request states that the time added to CI is zero, with the log lines of C6 as the
  proof.
- **C10**: `just requirements-lint` and `just check-markers` pass with the new scenario and its
  markers.
- **C11**: `just check` passes on the rebased head, and the CI of the pull request is green at the
  same commit.
- **C12**: a new test on the real `justfile` proves that without `out/embed/host/` the only npm call
  of `unit` is `run test:unit`.

## Questions for the Chief of Staff

None. The three questions of the previous version are decided in `02-answers.md` and applied above.
