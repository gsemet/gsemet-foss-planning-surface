## Summary

In edit mode, a click just above a horizontal rule could land on a transparent button of the block above and delete or move that block instead of opening the rule. A toolbar button that inserts a sample block cut the paragraph holding the caret in two.

**Not ready: the click-on-a-rule fix is incomplete (see Known gaps), and the branch has to be rebased on `main`.**

## Deliverables

In front of a horizontal rule, the boxes of the move and delete buttons are shorter and end above the clickable zone of the rule (their symbols can still overflow it, see Known gaps). Other blocks keep the same buttons.

A sample block now goes after the paragraph that holds the caret. With the caret at `|`, the Collapsible action gives:

```text
caret          before this change        with this change

one t|wo       one t                     one two

               <details> sample          <details> sample

               wo
```

## Changes

- Toolbar: the bar in front of a rule, a labelled one included, is marked, and its three buttons are less tall. The "+" button and the page spacing do not change.
- Insertion: with no selection, Collapsible, Admonition, Dropdown, Definition list, Math, Figure, Card, Grid, Vega-Lite, Vega, Content tabs, PlantUML, Mermaid and the three table actions insert after the paragraph. With the caret inside a heading, the sample goes after the heading.
- A selection still becomes the content of the actions that wrap it. The other actions insert after the paragraph and leave the selected text as it is.
- Table of contents, horizontal rule and empty code block still insert after the caret's line.
- Math blocks and block-level HTML directly under a paragraph are read as the preview reads them, so the block lands on the right side of them.
- The figure editor loses a branch that nothing could reach.
- The user documentation on charts and the requirements say where the block goes. Five existing test assertions expected the split paragraph and now expect the block after it, one of them with a selected word (a table does not wrap a selection).

## Impacts

With a paragraph, list, code block or heading above, a click on a rule no longer deletes that block. Users no longer get a split paragraph from a sample button.

## Blast radius

- **2**: the insertion point is shared by every sample and table action. A plain `git revert` restores the previous behaviour, with no data migration.

Grade: 2

## Autonomous decisions

- The two move buttons are shortened like the delete button, so the bar stays even and the left edge of a rule opens the rule.
- The table actions, and the actions that do not wrap a selection, follow the same placement rule.
- With the caret in a heading, the sample goes after the heading; lists, quotes and code blocks are left as before.

## Human decisions

- Narrow the button in front of a horizontal rule.
- Insert a sample after the paragraph.

## Known gaps

- With a table, an admonition or a figure above the rule, a click 10 px above its line still deletes or moves that block, at 100 % zoom (measured at 5bf0c57): the button symbol overflows the shortened button. To fix before this is ready.
- Inside a list item, a quote, a code block, a definition list or a pipe table (table actions excepted for pipe tables), a sample is still written at the caret and splits it.
- In one rare shape (a `<br>` line inside a list, directly followed by a heading), a sample written with the caret inside that heading splits the heading, as before this change.

## Test plan

- [x] New or changed tests (they fail on the previous code, checked before the review fixes)
- [x] Requirements: SwRS updated, markers in code and tests, `just requirements-update`
- [x] Changelog: two user-facing lines under `## Unreleased` in `CHANGELOG.md`
- [x] Local gates: `just check` passed at 5bf0c57 (9543 unit tests passed, 0 failed, 99 skipped)
- [x] Review: approved, committed as 5bf0c57
- [x] CI green at 5bf0c57 (real VS Code jobs do not run on a pull request)

## Internal references

CR-746, batch-16.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
