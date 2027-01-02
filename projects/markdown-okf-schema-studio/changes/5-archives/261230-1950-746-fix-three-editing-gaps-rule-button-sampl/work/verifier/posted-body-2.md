## Summary

In edit mode, a click just above a horizontal rule could land on a transparent button of the block above and delete or move that block instead of opening the rule. A toolbar button or slash menu command that inserts a sample block cut the paragraph holding the caret in two.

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

- Insert bar: the bar in front of a rule, a labelled one included, is marked, and its three buttons are less tall, with their symbols clipped to the button so that nothing reaches into the rule. The "+" button and the page spacing do not change.
- Insertion: with no selection and the caret past the first character of a paragraph, Collapsible, Admonition, Dropdown, Definition list, Math, Figure, Card, Grid, Vega-Lite, Vega, Content tabs, PlantUML, Mermaid and the three table actions insert after the paragraph. With the caret inside a heading, the sample goes after the heading.
- A selection still becomes the content of the actions that wrap it. The other actions insert after the paragraph and leave the selected text as it is.
- Table of contents, horizontal rule and empty code block still insert after the caret's line.
- Math blocks and block-level HTML directly under a paragraph are read as the preview reads them, so the block lands on the right side of them.
- The figure editor loses a branch that nothing could reach.
- The user documentation on charts and the requirements say where the block goes. Five existing test assertions expected the split paragraph: four now expect the block after it, one with a selected word (a table does not wrap a selection), and one now starts from a paragraph followed by a list.

## Impacts

A click just above a rule now opens the rule, whatever block is above it. Users no longer get a split paragraph from a sample button.

Before (fa2bc1a; after is 112aa57), light theme: round buttons above a horizontal rule

![Before (fa2bc1a; after is 112aa57), light theme: round buttons above a horizontal rule](https://github.com/user-attachments/assets/d1f03206-ee13-4f1e-bb3b-9618ca7d3424)

After (112aa57; before is fa2bc1a), light theme: shorter move and Delete block buttons in front of the rule

![After (112aa57; before is fa2bc1a), light theme: shorter move and Delete block buttons in front of the rule](https://github.com/user-attachments/assets/edfe862d-6a3f-4be6-9d6b-bb594a74d24b)

Before (fa2bc1a; after is 112aa57), dark theme: round buttons above a horizontal rule

![Before (fa2bc1a; after is 112aa57), dark theme: round buttons above a horizontal rule](https://github.com/user-attachments/assets/b14ce2f6-3b65-49ed-add1-ba9e715b19ff)

After (112aa57; before is fa2bc1a), dark theme: shorter move and Delete block buttons in front of the rule

![After (112aa57; before is fa2bc1a), dark theme: shorter move and Delete block buttons in front of the rule](https://github.com/user-attachments/assets/5f2fe37a-3c05-40fd-b478-9d38ece3f284)

## Blast radius

- **2**: the insertion point is shared by every sample and table action. A plain `git revert` restores the previous behaviour, with no data migration.

Grade: 2

## Autonomous decisions

- The two move buttons are shortened like the delete button, so the bar stays even and the left edge of a rule opens the rule.
- The table actions, and the actions that do not wrap a selection, follow the same placement rule.
- With the caret in a heading, the sample goes after the heading; lists, quotes and code blocks are left as before.
- With the caret before the first character of a paragraph, the sample still goes above the paragraph, as before.

## Human decisions

- Narrow the button in front of a horizontal rule.
- Insert a sample after the paragraph.

## Known gaps

- Inside a list item, a quote, a code block, a math block, an HTML block, a definition list or a pipe table (table actions excepted for pipe tables), a sample is still written at the caret and splits it.
- In one rare shape (a `<br>` line inside a list, directly followed by a heading), a sample written with the caret inside that heading splits the heading, as before this change.

## Test plan

- [x] New or changed tests (the tests of the new behaviour fail on the previous code)
- [x] Requirements: SwRS updated, markers in code and tests, `just requirements-update`
- [x] Changelog: two user-facing lines under `## Unreleased` in `CHANGELOG.md`
- [x] Local gates: `just check` passed at 112aa57 (9582 unit tests passed, 0 failed, 99 skipped)
- [x] Review: approved, committed as 112aa57
- [x] CI green at 112aa57 (real VS Code jobs do not run on a pull request)

## Internal references

CR-746, batch-16.

🤖 Generated with [Claude Code](https://claude.com/claude-code)


