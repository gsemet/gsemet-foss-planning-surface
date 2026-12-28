## Summary

A use case requirement declares its paths and writes their steps under "Main paths". The requirements lint checked only the software requirements cited there, so a declared path with no steps passed and its use case page had nothing to show. The lint now fails on such a path and names the use case file, the line and the path.

## Deliverables

For each declared path, `just requirements-lint` now wants a heading with at least one numbered state and one step (an indented bullet starting with a software requirement id; an `Option` bullet does not count):

```text
<path>:<line>: path S1 has no steps in Main paths
```

One use case (`StRS-MDOKFSTUDIO-WORK-009`, path S1, "Open Studio at a line") had a paragraph in place of steps. It now lists three states and cites the two software requirements the paragraph already described:

```markdown
1. A Markdown file shows in a text editor, with the caret on a line
   - SwRS-MDOKFSTUDIO-WORK-049: the reader runs Open in Studio at This Line ...
2. The Studio tab shows the line
   - SwRS-MDOKFSTUDIO-WORK-047: the reader follows a link to another Markdown file ...
3. The Studio tab of the other file shows the target
```

Run on the requirements as of commit 1b846272, before the missing steps of the other use cases were written, the check reports exactly the three paths that had none.

## Changes

- `scripts/check_main_paths.py`: one problem per declared path without a numbered state and a step; the top docstring states the rule.
- `test/build/test_check_main_paths.py`: cases for a missing section, an empty one, a missing heading, a paragraph only, states without steps, `Option` bullets only, an unindented bullet, one good and one bad path in either order, a good path with LF and CRLF line ends.
- `StRS-MDOKFSTUDIO-WORK-009` S1: steps in place of the paragraph. Id, title and test markers are unchanged, and no behaviour is added.
- Project guideline, `docs/how-we-test.md`, the `justfile` comment and the requirements log say what the lint now verifies.

## Impacts

No visual change: nothing under `src/` is edited. Contributors will see the lint fail when they declare a path and write no steps for it.

## Blast radius

Grade: **1**. A development check and requirement text only; a plain `git revert` restores the previous behaviour.

## Test plan

- [x] New or changed tests (the new failure cases fail on the previous code): 26 passed at 3c37a9b in `test/build/test_check_main_paths.py`, the earlier tests unedited
- [x] Requirements: use case text updated, log entry dated, `just requirements-update`; no behaviour change
- [x] Changelog: no user-facing change
- [x] Local gates: `just check` passed at 3c37a9b
- [x] Review: approved at 3c37a9b (the change is unchanged by the rebases since the review)
- [x] CI green at 3c37a9b (the real VS Code jobs do not run on a pull request)

## Autonomous decisions

- A numbered state is a line starting at column 0 with digits and a dot; a step bullet may start with `-`, `*` or `+`.
- When two headings carry the same path id, the first one is checked.
- The failure summary of the check now reads "main paths: N problem(s)"; the success line is unchanged.

## Human decisions

- The owner agreed to replace the paragraph of `StRS-MDOKFSTUDIO-WORK-009` S1 by steps restating the existing software requirements.

## Internal references

CR-727.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
