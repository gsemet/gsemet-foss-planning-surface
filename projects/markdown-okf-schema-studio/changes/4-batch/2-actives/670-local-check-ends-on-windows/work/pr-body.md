## Summary

On a Windows machine, `just check` could run without ever ending: one test failed with the `node` of
scoop, and one test file left a Chromium open so that its process never exited. Contributors waited
for tens of minutes and were left with processes to clean up. Some pull requests also needed one
more push, and one more full CI run, only for a pull request number in the changelog or the form of
the requirements log.

`just check` now ends, a hung test file is stopped and named, and neither of those pushes is needed.
The extension itself does not change.

## Deliverables

```mermaid
flowchart LR
  check["just check"] --> runner["scripts/node-test.mjs<br/>unit, contract, security, clip-kit"]
  runner -->|"one process per test file"| file["test file"]
  runner -->|"still running after 30 min:<br/>stop the whole process tree, name the file"| file
```

A hung file is stopped; the other files still run and are reported, and the suite exits non-zero:

```
node-test: <file> is still running after the limit of 1800 s for a test file: stopping it and every process it started (running test: <name>)
```

| | Before | After |
| --- | --- | --- |
| Local gate before a push | `just check`, and `just preflight` to complete a change | `just check` once; the green pull request CI at the same commit counts as `just preflight` |
| Version pull request of a release | local `just preflight` | unchanged |
| Pull request number in `CHANGELOG.md` | written by the author, one more push | added by `just changelog-refs` at release time |
| Requirements log after a rebase | often one more push | put in form during the rebase |

The `## Unreleased` section of the shipped changelog, run through the new `just changelog-refs`
against GitHub (at `ea6babe`, in a throwaway clone):

```
  PR #786 "perf: save a comment faster with many threads stored in the Markdown": perf: with the comment threads stored
  PR #758 "fix: distribute the prebuilt Markdown Studio canvas": fix: marketplace installations of the Copilot
  PR #781 "perf: open the comment box and Save faster on large documents": perf: on a large document, the
  ...
12 line(s) updated
```

Each line gains its commit item, for example `(PR #758).` becomes `(commit 45380b62, PR #758).`; the
one line that named no pull request (dragging a comment grip) also gains `PR #760`;
every line names one pull request, and a second run prints `No line to update`.

## Changes

- `scripts/node-test.mjs` and its preload `scripts/node-test-watch.mjs`: a 30-minute limit per test
  file for the Node suites `just check` runs; processes are stopped by their recorded ids only.
- `test/site/cfmSpec.browser.test.ts`: skips without the web host bundle (fails when Chromium is
  required) and always closes what it opens.
- `test/build/test_copilot_plugin_publish.py`: copies the real Node.js executable, not a scoop shim.
- `scripts/changelog_refs.py`: adds `PR #<number>` from GitHub, prints each pull request title so
  that it can be compared with its line, lists the lines with no number, and writes nothing when
  GitHub does not answer.
- Constitution, `AGENTS.md`, `CONTRIBUTING.md` and the guidelines: the new completion rule, the
  release check by hand and the requirements log step after a rebase.

## Impacts

No visual change: no product code is touched.

- Contributors run `just check` once before pushing.
- A branch that changes `requirements/tiers/log.md` is rebased locally, not with the forge's rebase
  button.
- Whoever runs a release compares the printed pull request titles with the changelog lines.

## Blast radius

- **1**: local and isolated; a plain `git revert` restores the previous behaviour.
- **2**: several features or shared code; revert is possible but needs checks or follow-ups.
- **3**: wide impact (data, formats, CI, release, public API); rollback is complex or partial.

Grade: 2. The test runner is shared by every Node suite, and the release step and completion rule
change. A plain revert undoes all of it.

## Autonomous decisions

- The limit is 30 minutes per file: the slowest sound file, the edit-equality test in Chromium,
  took 926 s in a `unit` run with the web host bundle built, measured before the commit (`ea6babe`
  plus the change), where no file was stopped.
- The limit covers the Node suites only, not the Python release tests.

## Human decisions

- `just check`, once before the push, is the only local gate; the maintainer agreed to the change of
  section 4 of the constitution. The version pull request of a release keeps its local
  `just preflight`.
- The release writes the pull request numbers as GitHub gives them and prints their titles for a
  check by hand; a missing number never blocks a release.
- A branch that changes the requirements log is rebased locally, not with the forge's rebase action.

## Known gaps

- A test file whose own process ended, leaving a child that still holds its output, is not stopped.
- A process whose intermediate parent has already exited may not be reached by the stop.
- Outside Windows, when `ps` cannot run, only the file's own process is stopped. All three are
  written as known issues in the requirement.
- On a machine busy with other full test runs, a timing-based test can fail `just check`: it failed
  twice before the last rebase, on two different tests that pass alone, and passed on the third run.

## Test plan

- [x] New or changed tests (they fail on the previous code)
- [x] Requirements: SwRS updated or added, markers in code and tests, `just requirements-update`
- [x] Changelog: No user-facing change
- [x] Local gates at `420e642`: `just requirements-ids-check` and the requirements log check passed.
      `just check` passed (18 steps, 919 s) on Windows before the last rebase, and was not run
      again after it: the rebase brought in only requirements documentation and one blank line in
      the log. Before the commit, on the same files but two test and runner corrections and the
      requirement's known issues, `just check` passed with the `node` of scoop (840 s) and of fnm
      (1044 s).
- [x] Review: approved at `420e642`
- [x] Verified at `420e642`
- [x] CI green at `420e642`

## Internal references

Change request CR-670.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
