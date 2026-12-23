# The local check ends on Windows, and no push serves a single line

## Goal

On the owner's Windows machine, `just check` never ends. Whoever prepares a change waits 15 to 48 minutes, misses real failures, and leaves processes that keep the machine at 100 %. In batch-16, eight pushes also re-ran the whole CI for one line: a pull request number in the changelog, or a blank line in the requirements log.

After this change:

- `just check` ends, and is green on a sound tree, whether the `node` on `PATH` comes from scoop or from fnm;
- a test that hangs is stopped and named, and its child processes are stopped with it;
- `just check`, run once before the push, is the only local gate; the green pull request CI at the same commit counts as `just preflight`. The version pull request of a release is the one exception: it keeps its local `just preflight`;
- no push is needed for a pull request number or for the form of the requirements log.

The product does not change.

## The causes

Measures: `evidence/measures.md`. The code was read at `ea6babe6`.

1. **`release-tests` fails with scoop.** `fake_gh` in `test/build/test_copilot_plugin_publish.py` copies the `node` found on `PATH` as `gh.exe`. With scoop that file is a shim, which does not work without the `.shim` file beside it. Result: 10 failed, 12 passed; with the real `node.exe` first on `PATH`, 22 passed.
2. **`unit` never exits.** `test/site/cfmSpec.browser.test.ts` needs the web host bundle `out/embed/host/`, which `just check` does not build. Its four tests fail at once. The last one ("the examples are displayed in the Cream theme…") starts Chromium, then calls `startCaptureServer`, which throws when the bundle is missing. That call sits before the `try` whose `finally` closes the browser, so Chromium stays open. This comes from reading the code; the hang itself was reproduced twice.

CI does not show the second cause: the static jobs have no Chromium, so these tests are skipped there.

## What changes

### 1. The two causes

**`test/build/test_copilot_plugin_publish.py`**: `fake_gh` copies the real Node.js executable, the one Node.js itself reports (`process.execPath`), not the file found on `PATH`. The assertions do not change.

**`test/site/cfmSpec.browser.test.ts`**:

- When the web host bundle is missing, the four tests are skipped, with a message that names the missing folder and the commands that build it. `launchHost` in `test/host-web/hostPage.ts` already does this, with `hostBuilt()` from `test/host-web/hostServer.ts`.
- With `STUDIO_REQUIRE_CHROMIUM=1`, a missing bundle still fails the tests, as the header of the file says, and the process now exits.
- Every browser a test opens is closed, also when the server does not start.

`just check` does not build the bundle. These tests keep running in the `viewer-graph` job.

### 2. A hung test is stopped and named

`scripts/node-test.mjs` runs the Node test suites. For the suites that `just check` runs through it (`unit`, `contract`, `security`, `clip-kit`):

- a test file still running after 30 minutes is stopped with every process it started, Chromium included. The limit is one constant. It leaves room for the slowest sound file: `test/host-web/editEqualityInChromium.test.ts` took 852 to 994 s in four local `unit` runs of batch-16, with `out/embed/host/` built;
- the output names the test file and the limit it passed, and also names the running test when it is known;
- the other test files run to their end and are reported;
- the suite exits non-zero, so `just check` prints the step as `FAILED` with its log, as for any failure.

This also covers a file whose tests have all finished but whose process does not exit, which is the case met here. It does not cover the Python tests of `release-tests`: no hang was seen there.

Constraints:

- Processes are stopped by the ids the runner recorded, never by a name or a pattern.
- Stopping the test process is not proof that Chromium is gone. On Windows, the tree must be stopped while the parent still exists. On Linux, a browser may sit in a process group of its own.
- The other suites of `node-test.mjs` (`breakout`, `equality`, `embed`, `viewer-graph`) keep their behaviour: some of their tests are allowed several minutes.
- No test's own timeout is raised, and no new dependency is added.

### 3. One local gate before the push

The rule, with the same meaning everywhere: **run `just check` once before the push, on the rebased head. A change is complete when `just preflight` passes, or when the pull request CI is green at the same commit.** A push after that makes the CI result stale.

**One exception, which the texts state**: the version pull request of a release keeps its local `just preflight`; its green CI does not replace it. The release texts keep their current gate.

| File | Change |
| --- | --- |
| `.agents/constitution.md`, section 4 | "A change is complete only when `just preflight` passes" becomes the rule above, with its exception. The owner agreed to this change. |
| `AGENTS.md`, "Completion gate" | The same rule and exception, with the link to section 4. |
| `.agents/guidelines/change-requests-lifecycle.guidelines.md`, "Local work, CI judges" | Remove "`just preflight` stays a long gate before ready"; the green pull request CI at the pushed head is that gate, except for the version pull request. |
| `.agents/guidelines/ci.guidelines.md`, rule 7 | `just preflight` stays the one local command for the full gate; add that the green pull request CI at the same commit counts as it, except for the version pull request. |
| `CONTRIBUTING.md`, "Dependency Updates" and the checks "before opening a pull request" | Ask for `just check` before the push, and present `just preflight` and the longer targets as available, not required, when the pull request CI is green. |
| `CONTRIBUTING.md`, step 4 of "How to Release", and `.agents/guidelines/release-process.guidelines.md`, step 5 | The local `just preflight` on the version pull request stays, with what to do when the screen is locked. Each text adds that the general rule does not apply here: the green pull request CI does not replace it. |

`projects/markdown-okf-schema-studio/project.md` of the planning surface also says "Completion gate: `just preflight`". It is outside this repository, so the pull request does not touch it: the Chief of Staff updates it once this change is merged.

The `preflight` recipe does not change. The pull request CI does not open real VS Code windows, and runs the visual jobs only for the paths of `scripts/visual-scope-paths.txt`. The rules that ask for a heavy run (rules 13 and 14 of `ci.guidelines.md`, the release steps) therefore stay as they are.

### 4. The release adds the pull request number

`just changelog-refs` (`scripts/changelog_refs.py`) already adds the commit to each line of `## Unreleased`. It now also adds `PR #<number>`.

- **Source**: the merged pull request that GitHub links to the line's commit (`gh api repos/{owner}/{repo}/commits/<sha>/pulls`).
- **Place**: the existing order: commit, change request, pull request, issue. `(CR-463 change-bar-tooltip, issue #413)` becomes `(commit 1a5b98b, CR-463 change-bar-tooltip, PR #476, issue #413)`. A line with no group gets `(commit 1a5b98b, PR #476)`.
- **Already there**: a line that names its pull request keeps it and gets no second one, also when its group is followed by a full stop. The line ending with `(PR #758).` in today's `## Unreleased` is such a case.
- **Second run**: changes nothing. A line that has its commit but no pull request can still get the number.
- **Stacks**: the base branch of the pull request is not a criterion. A pull request merged inside a stack may have another branch as its base: #731 and #725 in 1.18.0.
- **What it prints**: for each line, the number and the title of its pull request, also when the line already named it. The lines with no pull request number are listed apart.
- **No pull request found**: the line gets its commit only, is in the list apart, and the script still exits 0. A missing number never blocks the release.
- **GitHub does not answer** (`gh` missing, not signed in, network error): exit 1 with the reason, and nothing is written, as for a commit that is not on the base. The command is run again once `gh` works.

**The check by hand.** Whoever runs the release compares each printed title with its line, and corrects or adds the numbers by hand in the version commit.

**A stack released with its version pull request on top.** The commits of its lines are not on `main` yet, so `--skip-missing` leaves these lines without a commit, as today, and without a number, since their author no longer writes it. The script puts them in the list apart, and whoever runs the release adds their numbers by hand in the version commit, in the same way.

The check by hand is needed because the source has two known defects:

- **No pull request found.** GitHub links none to 2 of the 12 lines of `## Unreleased` at `ea6babe6`: `ee6c3ad6` (PR #764) and `81e1786b` (PR #768). The same holds for 17 of the last 70 commits of `origin/main`, and for 2 of the 15 commits named in the 1.18.0 section: `0c7d6975` (PR #750) and `af303b7d` (PR #711).
- **The wrong pull request.** `git blame` gives the last commit that changed the line, which may belong to a later pull request. `CHANGELOG.md` line 15 at `ea6babe6` is the line of CR-663, PR #781. PR #787 reworded it, so blame gives `1a2297ed`, which GitHub links to #787. That line names its pull request and would keep it, but once authors no longer write the number, such a line would get the wrong one; the printed title shows it.

The module's docstring ("Uses Git only") and the comment of the `changelog-refs` recipe are updated.

Texts to change:

| File | Change |
| --- | --- |
| `.agents/guidelines/pull-request.guidelines.md`, "CHANGELOG line" | The pull request item is added by the release, like the commit. The author writes the change request and issue items only. Remove the paragraph that asks for a commit with the number after opening. Update the examples. |
| Same file, "Draft until mergeable" | Remove the condition that the changelog line names its pull request. |
| `.agents/guidelines/release-process.guidelines.md`, steps 2 and 5, and "The version PR on top of a stack" | `just changelog-refs` adds the commit and the pull request. Step 5 adds the check by hand. The stack section says that the numbers of the stack's own lines are added by hand in the version commit. |
| `CONTRIBUTING.md`, "How to Release" | The same, where it describes the references and `just changelog-refs`, the check by hand included. |

### 5. The requirements log is put in form during the rebase

After a rebase and before the push, this command runs, and what it changes goes into the commits being pushed:

```bash
uv run --no-sync --group requirements python scripts/requirements_log.py requirements/tiers/log.md
```

It is the first command of `just requirements-update`. The whole target is not needed here: its lint takes minutes. No separate push serves the log. In a stack this holds for each rebased branch.

- `requirements/guidelines/project.guidelines.md`, "Log headings": name this command for the step after a rebase, in place of `just requirements-update`. The section stays the detailed reference, including its warning to read the new entries after a rebase.
- `.agents/guidelines/pull-request.guidelines.md`, "Updating a branch": add the step, with a link to "Log headings". The forge's own rebase action cannot run it, so that action is no longer allowed for a branch that changes `requirements/tiers/log.md`: such a branch is rebased locally. It stays allowed for the others.
- `.agents/guidelines/stacked-prs.guidelines.md`, "Pushing and restacking": run the command after every restack. `just requirements-update` stays the answer to a conflict on generated blocks.
- `.agents/guidelines/change-requests-lifecycle.guidelines.md`, the early push steps and "Rebase rule": add the step between the rebase and `just check`, or the push.

`scripts/requirements_log.py` and the `requirements-update` recipe do not change. After a change to the requirements themselves, the whole `just requirements-update` still runs, as today.

### Requirements and changelog

- `SwRS-MDOKFSTUDIO-DELIV-019` (`proposed`): its title, statement, S1 and S2 cover the pull request number, the printed titles, the refusal when GitHub does not answer, and the list of the lines with no number.
- One new SwRS, created with `okfreq new` under `StRS-MDOKFSTUDIO-DELIV-002`: a hung test file is stopped with its processes and named. `@implements_req` goes in `scripts/node-test.mjs`, `@tests_req` in its test.
- `SwRS-MDOKFSTUDIO-DELIV-024` and `SwRS-MDOKFSTUDIO-DELIV-040` do not change.
- `just requirements-update`, and a dated entry in `requirements/tiers/log.md`.
- No `CHANGELOG.md` line: the pull request says "No user-facing change".

The project guidelines name no process role; `test/build/test_guideline_isolation.py` checks it.

## Decisions

From `02-answers.md`:

1. **Local gate** (cycle-40-Q3, A): the repaired `just check`, once before the push; the green pull request CI at the same commit counts as `just preflight`. The owner agrees to the change of section 4 of the constitution.
2. **Agent cycle** (cycle-40-Q4, B): nothing moves to chantier; only this project's files change.
3. **Scope** (local-check-Q1, A): `just check` ends with the node of scoop and of fnm; a hung test is stopped and named, with its Chromium processes; the release adds the pull request number as it does the SHA (the Griller's proposal, shown to the owner as such); `log.md` is put in form during the rebase, before the push.
4. **Destination**: the running batch, batch-16.
5. **Spec critic**: yes, because the change touches the constitution, the completion gate and the release step that writes the changelog.
6. **Guard for the pull request number** (local-check-Q2, A): the release script writes what GitHub gives, prints for each line the number and the title of its pull request, and lists apart the lines with none. Whoever runs the release compares them and corrects or adds numbers by hand in the version commit. The lines of a stack released with its version pull request on top are handled the same way. The release is never blocked for a reference.
7. **Local `just preflight` of the version pull request** (local-check-Q3, B): it keeps it; the release texts keep their current gate. The general rule does not apply to the version pull request, and the texts say so.
8. **The forge's rebase action** (local-check-Q4, A): not for a branch that changes `requirements/tiers/log.md`, which is rebased locally; allowed for the others.

Technical decisions of the Griller, after the spec critic (the owner is told and may change them):

9. **Time limit of a test file**: 30 minutes, one constant. It replaces the 20 minutes decided first, too close to the 994 s measured for a sound file.
10. **A hung test** means the Node suites only, not the Python tests of `release-tests`.
11. **After a rebase**, only the step that puts `requirements/tiers/log.md` in form runs, not the whole `just requirements-update`.

## Out of scope

- The duration of the CI (`normal-cr-in-40-minutes-to-green-ci`). Both change requests edit `ci.guidelines.md`, `CONTRIBUTING.md`, `AGENTS.md` and the `justfile`: the second to ship rebases on the first.
- The chantier roles, and the performance of the product.
- Making fnm optional: the justfile still calls npm through `fnm`, unless `STUDIO_NPM` is set.

## Evidence

1. **The whole check, on the owner's Windows machine**, with Chromium installed and no `out/embed/host/`. Each run ends with `check: passed`; the pull request gives the total times. After each run, no process started by it is left.

   | `node` first on `PATH` | Expected |
   | --- | --- |
   | the scoop shim | `check: passed`, the 22 tests of `test_copilot_plugin_publish.py` pass |
   | the `node.exe` installed by fnm | the same |

   In CI, on Linux and on Windows, the jobs that run `unit` are green at the pushed head. They have no Chromium, so they do not prove the second cause.
2. **The CFM test**, `node scripts/node-test.mjs unit out/test/site/cfmSpec.browser.test.js`, with Chromium installed:

   | Web host bundle | `STUDIO_REQUIRE_CHROMIUM` | Before | After |
   | --- | --- | --- | --- |
   | missing | not set | 4 failures, never exits | 4 skipped with the message, exits 0 |
   | missing | `1` | not measured | fails naming the bundle, exits non-zero |
   | built | `1` | passes | passes (job `viewer-graph` at the pushed head) |

3. **A hung test**: an automated test runs `scripts/node-test.mjs`, with a short limit, on prepared test files (a sound file cannot hold this case):
   - one whose test never ends, and one whose tests pass but whose process stays alive, each with a child process that has a child of its own;
   - beside them, one that passes.

   The run ends non-zero, names both hung files, reports the passing one, and leaves none of the started processes. The test fails on the previous code. It runs on Linux and on Windows; a new pytest file must be added to the list in the `release-tests` recipe.

   Once, by hand on Windows, the same is shown with a test that leaves a real Chromium open.

   The limit stops no sound file: on the owner's Windows machine, `just unit` with Chromium installed and `out/embed/host/` built, the longest case, ends with no file stopped. The pull request gives the time of the slowest file.
4. **The changelog script**: `test/build/test_changelog_refs.py` covers, without network, each rule of section 4, including the printed number and title of each line, a line with no pull request found (exit 0, listed apart), a line of a stack with `--skip-missing` (listed apart), and a line reworded by a later pull request (the printed title is that pull request's; a number corrected by hand is kept by the next run). Its existing assertions keep their intent; the pull request explains each one that changes.

   On the shipped file, in a detached worktree at the head under test, `just changelog-refs` runs on the real `CHANGELOG.md` with the real GitHub. The pull request shows the printed report and the resulting diff: every line has one commit, no line has two pull requests, the line of PR #758 names it once, and the line of CR-663 still names PR #781. A second run, once that result is committed there, changes nothing. The worktree is then removed.
5. **The gate reads the same everywhere**: `git grep -n preflight -- AGENTS.md CONTRIBUTING.md .agents` at the head shows no text that still requires `just preflight` when the pull request CI is green, except for the version pull request, and that the constitution, `AGENTS.md` and the release texts state this exception. `git grep -n "PR #" -- .agents CONTRIBUTING.md` shows no text that still asks the author for the number.
6. **The log**: `test/build/test_requirements_log.py` already proves that two branches rebased together give a log the command puts in form. It passes unmodified. The branch of this change follows the new step at each of its own rebases.
7. **This change follows its own rule**: `just check` once before the push, then a green pull request CI at the same commit. It changes `scripts/node-test.mjs`, a path of the visual scope, so that CI includes the visual jobs.
