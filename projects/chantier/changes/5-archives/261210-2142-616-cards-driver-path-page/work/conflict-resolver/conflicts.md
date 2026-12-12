# CR-616 rebase onto CR-615

`git rebase origin/chantier/batch-35/cr-615-split-the-pr-template-between-the-driver` (base 14b78cd2), finished. `0e425aee` is now `ee1868c0fb5e81b1164e3760460bb45aa626d80b`, not pushed.

## Hunks

- `references/cr-driver.md`, "Rare cases": CR-616's list (no `cr-*` or `closing` pages), plus CR-615's `pr-template` and `pr-audit` entries.
- `references/topics/cr-ship.md` (deleted by CR-616, changed by CR-615): deleted. CR-615's two changes carried into `topics/cr-path.md`, "The PR" bullet: `help pr-template` after "else the shipped one"; "the template's audit list" is now "the audit list (`help pr-audit`; ...)".
- `tests/test_brief_bytes.py`: `cr-driver` is 8_200 (measured 8,174; the sides said 8_500 and 8_100).
- `tests/test_help_topics.py`, figures: the base's figures, minus the seven removed pages, plus CR-616's `commits=569` and `cr-path`, now 10860 (was 10833, grown by the carried words). `PATH_CEILING` stays 10_900.
- `tests/test_help_topics.py`, `CUT_FROM`: the base's two entries (the base removed `inspector-audit` and `verifier-description`), then CR-616's `ONE_PAGE`, `PATH_CEILING`, `PATH_RULES`.
- `tests/test_help_topics.py`, tests: the base's audit-list test and image-look test, plus CR-616's two path-page tests. CR-616's side also held the old `test_the_verifier_names_pr_images_...`, unchanged from its old base; the base had replaced it, so it was dropped.

## Fast gate

`just check-changed chantier/batch-35/cr-615-split-the-pr-template-between-the-driver`: FAILED (lint passed; tests 440 passed, 1 failed):

```
test_code_targets.py::test_files_and_functions_are_small_and_the_imports_have_no_cycle
AssertionError: tests\test_help_topics.py: over 400 lines
```

The file is 459 lines (base 386, CR-616 before the rebase 350): the two sides' additions together pass the limit. Not fixed, as it needs a new split outside the conflicts and a commit. Suggested fix for the next round: move CR-616's `ONE_PAGE`, `PATH_CEILING`, `PATH_RULES` and its two tests to a new test file.

The recipe stopped before `release-notes`; `just release-notes` run alone: ok.
