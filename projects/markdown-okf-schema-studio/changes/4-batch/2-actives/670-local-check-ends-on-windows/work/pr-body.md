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

## Changes

- `scripts/node-test.mjs` and its preload `scripts/node-test-watch.mjs`: a 30-minute limit per test
  file for the suites `just check` runs; processes are stopped by their recorded ids only.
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

- The limit is 30 minutes per file: the slowest sound file took close to 17 minutes on the machine
  measured.
- The limit covers the Node suites only, not the Python release tests.

## Known gaps

- A test file whose own process ended, leaving a child that still holds its output, is not stopped.
  It is written as a known issue in the requirement.

## Test plan

- [ ] New or changed tests (they fail on the previous code)
- [ ] Requirements: SwRS updated or added, markers in code and tests, `just requirements-update`
- [x] Changelog: No user-facing change
- [ ] Local gates:
- [ ] Review
- [ ] CI green
