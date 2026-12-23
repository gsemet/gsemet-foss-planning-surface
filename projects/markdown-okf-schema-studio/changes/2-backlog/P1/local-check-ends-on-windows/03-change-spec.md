# The local check ends on Windows, and no push serves a single line

## Goal

On the owner's Windows machine, `just check` never ends. Whoever prepares a change waits 15 to 48 minutes, misses real failures, and leaves processes that keep the machine at 100 %. In batch-16, eight pushes also re-ran the whole CI for one line: a pull request number in the changelog, or a blank line in the requirements log.

After this change:

- `just check` ends, and is green on a sound tree, whether the `node` on `PATH` comes from scoop or from fnm;
- a test that hangs is stopped and named, and its child processes are stopped with it;
- `just check`, run once before the push, is the only local gate; the green pull request CI at the same commit counts as `just preflight`;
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

- a test file still running after 20 minutes is stopped with every process it started, Chromium included. The limit is one constant. Question 5 asks to confirm its value: a sound file can take 17 minutes;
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

| File | Change |
| --- | --- |
| `.agents/constitution.md`, section 4 | "A change is complete only when `just preflight` passes" becomes the rule above. The owner agreed to this change. |
| `AGENTS.md`, "Completion gate" | The same rule, with its link to section 4. |
| `.agents/guidelines/change-requests-lifecycle.guidelines.md`, "Local work, CI judges" | Remove "`just preflight` stays a long gate before ready"; the green pull request CI at the pushed head is that gate. |
| `.agents/guidelines/ci.guidelines.md`, rule 7 | `just preflight` stays the one local command for the full gate; add that the green pull request CI at the same commit counts as it. |
| `CONTRIBUTING.md`, "Dependency Updates" and the checks "before opening a pull request" | Ask for `just check` before the push, and present `just preflight` and the longer targets as available, not required, when the pull request CI is green. |
| `CONTRIBUTING.md`, step 4 of "How to Release", and `.agents/guidelines/release-process.guidelines.md`, step 5 | These texts ask for, or assume, a local `just preflight` on the version pull request. Question 3 decides whether they change. |

`projects/markdown-okf-schema-studio/project.md` of the planning surface also says "Completion gate: `just preflight`". It is outside this repository, so the pull request does not touch it: the Chief of Staff updates it once this change is merged.

The `preflight` recipe does not change. The pull request CI does not open real VS Code windows, and runs the visual jobs only for the paths of `scripts/visual-scope-paths.txt`. The rules that ask for a heavy run (rules 13 and 14 of `ci.guidelines.md`, the release steps) therefore stay as they are.

### 4. The release adds the pull request number

`just changelog-refs` (`scripts/changelog_refs.py`) already adds the commit to each line of `## Unreleased`. It now also adds `PR #<number>`.

- **Source**: the merged pull request that GitHub links to the line's commit (`gh api repos/{owner}/{repo}/commits/<sha>/pulls`).
- **Place**: the existing order: commit, change request, pull request, issue. `(CR-463 change-bar-tooltip, issue #413)` becomes `(commit 1a5b98b, CR-463 change-bar-tooltip, PR #476, issue #413)`. A line with no group gets `(commit 1a5b98b, PR #476)`.
- **Already there**: a line that names its pull request keeps it and gets no second one, also when its group is followed by a full stop. The line ending with `(PR #758).` in today's `## Unreleased` is such a case.
- **Second run**: changes nothing. A line that has its commit but no pull request can still get the number.
- **Stacks**: the base branch of the pull request is not a criterion. A pull request merged inside a stack may have another branch as its base: #731 and #725 in 1.18.0.
- **GitHub does not answer** (`gh` missing, not signed in, network error): exit 1 with the reason, and nothing is written, as for a commit that is not on the base.

The source has two known defects. What guards against them is question 1:

- **No pull request found.** GitHub links none to 2 of the 12 lines of `## Unreleased` at `ea6babe6`: `ee6c3ad6` (PR #764) and `81e1786b` (PR #768). The same holds for 17 of the last 70 commits of `origin/main`, and for 2 of the 15 commits named in the 1.18.0 section: `0c7d6975` (PR #750) and `af303b7d` (PR #711).
- **The wrong pull request.** `git blame` gives the last commit that changed the line, which may belong to a later pull request. `CHANGELOG.md` line 15 at `ea6babe6` is the line of CR-663, PR #781. PR #787 reworded it, so blame gives `1a2297ed`, which GitHub links to #787. That line names its pull request and would keep it, but once authors no longer write the number, such a line would silently get the wrong one.

The module's docstring ("Uses Git only") and the comment of the `changelog-refs` recipe are updated.

Texts to change:

| File | Change |
| --- | --- |
| `.agents/guidelines/pull-request.guidelines.md`, "CHANGELOG line" | The pull request item is added by the release, like the commit. The author writes the change request and issue items only. Remove the paragraph that asks for a commit with the number after opening. Update the examples. |
| Same file, "Draft until mergeable" | Remove the condition that the changelog line names its pull request. |
| `.agents/guidelines/release-process.guidelines.md`, steps 2 and 5, and "The version PR on top of a stack" | `just changelog-refs` adds the commit and the pull request. The stack section follows the answer to question 2. |
| `CONTRIBUTING.md`, "How to Release" | The same, where it describes the references and `just changelog-refs`. |

### 5. The requirements log is put in form during the rebase

After a rebase and before the push, this command runs, and what it changes goes into the commits being pushed:

```bash
uv run --no-sync --group requirements python scripts/requirements_log.py requirements/tiers/log.md
```

It is the first command of `just requirements-update`. The whole target is not needed here: its lint takes minutes. No separate push serves the log. In a stack this holds for each rebased branch.

- `requirements/guidelines/project.guidelines.md`, "Log headings": name this command for the step after a rebase, in place of `just requirements-update`. The section stays the detailed reference, including its warning to read the new entries after a rebase.
- `.agents/guidelines/pull-request.guidelines.md`, "Updating a branch": add the step, with a link to "Log headings". The forge's own rebase action cannot run it; question 4 decides what the guideline says about that action.
- `.agents/guidelines/stacked-prs.guidelines.md`, "Pushing and restacking": run the command after every restack. `just requirements-update` stays the answer to a conflict on generated blocks.
- `.agents/guidelines/change-requests-lifecycle.guidelines.md`, the early push steps and "Rebase rule": add the step between the rebase and `just check`, or the push.

`scripts/requirements_log.py` and the `requirements-update` recipe do not change. After a change to the requirements themselves, the whole `just requirements-update` still runs, as today.

### Requirements and changelog

- `SwRS-MDOKFSTUDIO-DELIV-019` (`proposed`): its title, statement, S1 and S2 cover the pull request number, the refusal when GitHub does not answer, and the line with no pull request found.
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

Technical decisions of the Griller, after the spec critic (the owner is told and may change them):

6. **Time limit of a test file**: 20 minutes, one constant. The reason given, "above the longest own timeout of a test in the four suites (15 minutes)", does not hold in the code: see question 5.
7. **A hung test** means the Node suites only, not the Python tests of `release-tests`.
8. **After a rebase**, only the step that puts `requirements/tiers/log.md` in form runs, not the whole `just requirements-update`.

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
4. **The changelog script**: `test/build/test_changelog_refs.py` covers, without network, each rule of section 4 and the answers to questions 1 and 2, including a line reworded by a later pull request. Its existing assertions keep their intent; the pull request explains each one that changes.

   On the shipped file, in a detached worktree at the head under test, `just changelog-refs` runs on the real `CHANGELOG.md` with the real GitHub. The pull request shows the resulting diff: every line has one commit, no line has two pull requests, the line of PR #758 names it once, and the line of CR-663 still names PR #781. A second run, once that result is committed there, changes nothing. The worktree is then removed.
5. **The gate reads the same everywhere**: `git grep -n preflight -- AGENTS.md CONTRIBUTING.md .agents` at the head shows no text that still requires `just preflight` when the pull request CI is green, except the release steps if the answer to question 3 keeps them. `git grep -n "PR #" -- .agents CONTRIBUTING.md` shows no text that still asks the author for the number.
6. **The log**: `test/build/test_requirements_log.py` already proves that two branches rebased together give a log the command puts in form. It passes unmodified. The branch of this change follows the new step at each of its own rebases.
7. **This change follows its own rule**: `just check` once before the push, then a green pull request CI at the same commit. It changes `scripts/node-test.mjs`, a path of the visual scope, so that CI includes the visual jobs.

## Questions for the Chief of Staff

Questions 1 to 4 are for the owner. Question 5 reopens a technical decision of the Griller.

1. **What guards the changelog against a missing or wrong pull request number?** Both happen today (section 4): GitHub links no pull request to 2 of the 12 lines of `## Unreleased` and to 17 of the last 70 commits of `origin/main`, and a line reworded by a later pull request gets that one's number. Proposal: the script writes what GitHub gives and prints, for each line, the number and the title of its pull request. It lists apart the lines with no number, which get their commit only. Whoever runs the release compares the titles with the lines, and corrects or adds numbers by hand in the version commit. Stopping instead would block most releases for a reference.
2. **What happens to the lines of a stack released with its version pull request on top?** Their commits are not on `main` yet, so `--skip-missing` leaves these lines without a commit today, but they do carry the number their author wrote. With "as it does the SHA" taken literally, they would ship with neither. Proposal: whoever runs the release adds the number of those lines by hand in the version commit, since the pull requests of the stack are known then.
3. **Does the version pull request keep its local `just preflight`?** Step 4 of "How to Release" in `CONTRIBUTING.md` asks for it, and step 5 of `release-process.guidelines.md` assumes it. Proposal: no, the general rule applies to it too. The heavy runs on `main` before the version commit and after the version push stay required, and they open the real VS Code windows.
4. **Is the forge's rebase action still allowed for a branch that changes `requirements/tiers/log.md`?** `pull-request.guidelines.md`, "Updating a branch", allows it for every branch, but it cannot put the log in form, so a second push may follow. Proposal: no for such a branch, which is rebased locally; yes for the others.
5. **Is 20 minutes enough for a test file?** The `unit` suite also runs the two edit equality files when Chromium is installed. Their tests allow themselves 60 minutes (`test/host-web/editEqualityInChromium.test.ts`) and 30 minutes (`test/page/editEqualityInChromium.test.ts`), not 15. When `out/embed/host/` is built, the first file took 852, 873, 947 and 994 s in four local `unit` runs of batch-16 on the owner's machine (CR-665, 667, 663 and 668, sums of the test times in `out/reports/unit/tests-unit.xml`). That leaves about 3 minutes before a sound file is stopped, less on a loaded machine. Proposal: 30 minutes. A hung file then holds `just check` 10 minutes longer.
