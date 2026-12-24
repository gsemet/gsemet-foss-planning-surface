## Summary

The edit equality tests check that a page that took an edit is the page a fresh load gives. Two of their documents are shipped documentation pages, and one of them, the review comments guide, gave the tests nothing to edit: its test passed by comparing a page with itself. A pull request that changed only one of these two documents also did not run the tests.

## Deliverables

A shipped document with nothing to edit now fails the tests, and the message names the file and the cause. The review comments guide is really edited: paragraphs wrapped over several lines, or holding `: ; ( ) "`, now count as editable. The documentation text does not change.

`just ci-visual-scope` now gives two verdicts, so a change to a shipped test document runs the `equality` job without the rest of the visual stage:

| Run | `visual` | `equality` |
| --- | --- | --- |
| Push to `main`, or manual dispatch | `true` | `true` |
| Pull request that changes a path of the visual list | `true` | `true` |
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

No visual change and no product change: only tests, CI, requirements and documentation. A pull request that changes only one of the two shipped test documents now runs the `equality` job. The job takes longer, since the review comments guide now has cases.

## Blast radius

- **1**: local and isolated; a plain `git revert` restores the previous behaviour.
- **2**: several features or shared code; revert is possible but needs checks or follow-ups.
- **3**: wide impact (data, formats, CI, release, public API); rollback is complex or partial.

Grade: 3 (it changes which CI jobs run on a pull request and what the final check accepts; a plain revert restores it).

## Autonomous decisions

- The review comments guide gets editable paragraphs by widening what counts as one, so that the documentation keeps its text.
- The Studio cases of the review comments guide, which are to-dos, differ after undo. The page cases pass, so no product code changes here.

## Human decisions

- A change to a test document only runs the equality tests alone, not the whole visual stage.
- A document with no editable paragraph fails the test instead of passing.
- This change builds on the one that creates the `equality` job.

## Known gaps

- **UNVERIFIED:** the case where `equality` runs alone on the real CI. This pull request is in the visual scope, so the whole stage runs; tests prove the verdicts and the final check.
- The nine Studio to-do cases of the review comments guide differ after undo (an extra insert point stays before a paragraph). This is not the reason their to-do states, and its cause is not investigated.
- The paragraphs picked in `docs/how-we-test.md` differ from before, because the pattern is wider and this change edits that page.

## Test plan

- [ ] New or changed tests (they fail on the previous code)
- [ ] Requirements: SwRS updated or added, markers in code and tests, `just requirements-update`
- [ ] Changelog: No user-facing change
- [ ] Local gates:
- [ ] Review
- [ ] Verified
- [ ] CI green
