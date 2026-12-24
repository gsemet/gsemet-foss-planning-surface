## Summary

The edit equality tests check that a page that took an edit is the page a fresh load gives. Two of their documents are shipped documentation pages, and one of them, the review comments guide, gave the tests nothing to edit: its test passed by comparing a page with itself. A pull request that changed only one of these two documents also did not run the tests.

This pull request is stacked on #790, which creates the `equality` job. Its branch also sits on #793, which rewrites part of the review comments guide: until the stack is rebuilt on the forge, the branch holds the commits of both, and it shows as conflicting with its base.

## Deliverables

A shipped document with nothing to edit now fails the tests, and the message names the file and the cause. The review comments guide is really edited: paragraphs wrapped over several lines, or holding `: ; ( ) "`, now count as editable. The documentation text does not change.

`just ci-visual-scope` now gives two verdicts, so a change to a shipped test document runs the `equality` job without the rest of the visual stage:

| Run | `visual` | `equality` |
| --- | --- | --- |
| Push to `main`, or manual dispatch | `true` | `true` |
| Pull request that changes a path of `scripts/visual-scope-paths.txt` (the visual list: what the visual jobs depend on) | `true` | `true` |
| Pull request that changes only a shipped test document (or the new list) | `false` | `true` |
| Any other pull request | `false` | `false` |

## Changes

- `test/page/editEqualityCorpus.ts`: wider editable-paragraph pattern, no edit for a document without one, and one check shared by the two Chromium tests and a test that needs no browser.
- `scripts/equality-scope-paths.txt` (new): the shipped documents; a test keeps it equal to the list of the corpus.
- `scripts/visual-scope.sh`: prints `visual=` and `equality=`.
- `.github/workflows/ci.yml`: the `equality` job follows its own verdict; `checks` accepts the skipped jobs of the two cases only.
- Requirements, contributor documentation and comments that say when `equality` runs.
- Existing assertions change only for the second verdict: stdout has two lines, the last line on stderr names both verdicts, the message for a run that is not a pull request names the equality tests, the outputs of `visual-scope` include `equality`, the condition of `equality` reads that output, and the `checks` cases set it and expect it in the log line.

## Impacts

No visual change and no product change: only tests, CI, requirements and documentation. A pull request that changes only one of the two shipped test documents now runs the `equality` job. The review comments guide now has cases. To keep the `equality` jobs even, the `included files` document moves from shard 4 to shard 3. No case is removed and no time limit is raised. Durations of the four jobs:

| Shard | Before (CI run 51473419657) | With this change (CI run 51508501862, `462e7ae`) |
| --- | --- | --- |
| 1 | 413 s | 439 s |
| 2 | 379 s | 360 s |
| 3 | 356 s | 446 s |
| 4 | 402 s | 448 s |

One run each, and runs vary: before the move, the job of shard 4 took 430 s in one run and 592 s in the next.

## Blast radius

- **1**: local and isolated; a plain `git revert` restores the previous behaviour.
- **2**: several features or shared code; revert is possible but needs checks or follow-ups.
- **3**: wide impact (data, formats, CI, release, public API); rollback is complex or partial.

Grade: 3 (it changes which CI jobs run on a pull request and what the final check accepts; a plain revert restores it).

## Autonomous decisions

- The review comments guide gets editable paragraphs by widening what counts as one, so that the documentation keeps its text.
- The Studio cases of the review comments guide, which are marked to-do (reported without failing the run), differ after undo. The page cases pass, so no product code changes here.

## Human decisions

- A pull request that changes only a shipped test document runs the equality tests alone, not the whole visual stage.
- A document with no editable paragraph fails the test instead of passing.
- This change builds on the one that creates the `equality` job.

## Known gaps

- **UNVERIFIED:** the case where `equality` runs alone on the real CI. This pull request is in the visual scope, so the whole stage runs; tests prove the verdicts and the final check. The first later pull request that changes only one of the two documents will confirm it.
- The nine Studio to-do cases of the review comments guide differ after undo (an extra insert point stays before a paragraph). This is not the reason their to-do states, and its cause is not investigated. Seen on the guide both before and after #793.
- The paragraphs picked in `docs/how-we-test.md` differ from before, because the pattern is wider and this change edits that page.

## Test plan

- [x] New or changed tests (they fail on the previous code): with the previous editable-paragraph pattern, the new check fails on the review comments guide, and it passes with the new one (run before the commit)
- [x] Requirements: SwRS updated, markers in code and tests, `just requirements-update`
- [x] Changelog: No user-facing change
- [x] Local gates: `just check` passed on this change before its rebase onto #793 (first commit), and `just ci-equality 4` passed before that commit. Not run again after the rebase: the CI run below is the gate
- [x] Review: approved at `462e7ae`, and the restack at `5ea21cc`
- [x] Verified at `5ea21cc`
- [x] CI green at `5ea21cc` (pull request run 51534151127). The timing table above was measured before the restack, at `462e7ae`

## Internal references

CR-673.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
