## Summary

In edit mode, a click just above a horizontal rule could land on a transparent button of the block above and delete or move that block instead of opening the rule. A toolbar button that inserts a sample block cut the paragraph holding the caret in two.

This pull request is stacked on #896.

## Deliverables

In front of a horizontal rule, the move and delete buttons are shorter and end above the clickable zone of the rule. Other blocks keep the same buttons.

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
- The figure editor loses a branch that nothing could reach.
- The user documentation on charts and the requirements say where the block goes. Five existing test assertions expected the split paragraph and now expect the block after it.

## Impacts

Users no longer lose a block by clicking a rule, and no longer get a split paragraph from a sample button.

## Blast radius

- **2**: the insertion point is shared by every sample and table action. A plain `git revert` restores the previous behaviour, with no data migration.

Grade: 2

## Known gaps

- Inside a list item, a quote, a code block, a definition list or a pipe table (table actions excepted for pipe tables), a sample is still written at the caret and splits it.

## Test plan

- [ ] New or changed tests (they fail on the previous code)
- [ ] Requirements: SwRS updated, markers in code and tests, `just requirements-update`
- [ ] Changelog: two user-facing lines under `## Unreleased` in `CHANGELOG.md`
- [ ] Local gates: `just check`
- [ ] Review
- [ ] CI green

🤖 Generated with [Claude Code](https://claude.com/claude-code)
