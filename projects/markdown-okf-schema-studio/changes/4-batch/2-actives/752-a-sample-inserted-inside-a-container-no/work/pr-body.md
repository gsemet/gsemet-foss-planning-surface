## Summary

A writer puts the caret in a list, a quote, a code block or a table and inserts a sample block (Collapsible, Mermaid diagram, Table and so on). The sample was written at the caret and cut that block in two. It now goes after the whole block, which stays as it was.

Stacked on #911: the base is that pull request's branch, and the head is 6294c23.

## Deliverables

With the caret at `|`, the Mermaid diagram action gives:

```text
caret            before this change       with this change

- one            - one                    - one
- tw|o           - tw                     - two
- three                                   - three
                 ```mermaid sample
                                          ```mermaid sample
                 o
                 - three
```

| Caret in | The sample now goes |
| --- | --- |
| A list, a quote, a GitHub alert, a footnote | After its last line |
| A code block, a code directive, a math block | After the closing line |
| An HTML block or comment | After the block; inside `<details>` when the caret is in its content |
| A definition list, a pipe table | After the whole list or table |
| A directive with a Markdown body (note, card, tab) | Inside it, after the block that holds the caret |
| A directive's opening, option or closing line, or a data directive | After the directive |
| A `(label)=` line, or the block it names | Between the block above and the label line, or after the block the label names, so the label stays on it |

With nested blocks, "the whole block" is the outermost one.

## Changes

- The block ranges are read in a new module, `src/page/modules/sampleBlocks.ts`; one placement rule serves every sample and table action.
- A sample that goes after a list, a quote, a GitHub alert, a pipe table or a footnote with a `(label)=` line directly under it is written before that line, so the label stays on the block that follows it. A test in `test/page/modules/sampleInsertion.test.ts` covers it; worth naming in the release notes.
- With the caret before the first character of the whole block, the sample goes above it. This now includes tables, where the table actions put it below.
- A `%` comment line, a `+++` break, a horizontal rule and the front matter are not cut either.
- A `<br>` or `<div>` line inside a list no longer makes the heading that follows the list count as HTML, so a sample no longer splits that heading.
- **HTML table** and **Table with caption** on the indented table of a list item keep the table inside the item.
- A `:::` fence with no directive name is treated as the code block the preview shows.
- Test assertions that expected the cut at the caret in these blocks now expect the sample after the block, since that behaviour is the one replaced. One old table case never held a table (its pipes were read as caret marks) and now does.
- Requirements and the chart documentation say where the block goes.

## Impacts

No visual change: only the place where the inserted text is written changes, as in the example above. Saved documents keep their blocks whole.

## Blast radius

- **2**: the insertion point is shared by every sample and table action. A plain `git revert` restores the previous behaviour, with no data migration.

Grade: 2

## Autonomous decisions

- A directive inside a list or a quote: the sample goes after the whole list or quote, since keeping it inside the directive would break the list.
- Footnote definitions, comment lines, breaks and front matter are treated as blocks too.

## Human decisions

- A sample goes after the whole block that holds the caret, the outermost one when nested.
- The rule applies to the text of the open text box. Writing after the whole block of the document is left for a later change.
- Inside a directive with a Markdown body, the sample stays in the directive.
- From a `<details>` summary or tag line, the sample goes after `</details>`; from its content, it stays inside.

## Known gaps

- A line shaped like a label that the preview does not accept, such as `(x y)=`, is still partly read as one: with the caret above it in the same list item or quote, the sample lands just before the text that follows that line; under a definition, before the line itself, which leaves the definition; and from that line the sample goes after the block below.
- On a table with a label line directly under it, **HTML table** and **Table with caption** insert a new table when the table has two columns or more; on a one-column table they still take the label and the lines below it into the table, as before this change.
- A label line indented into a footnote is no longer shown as a link target once a sample follows it, and when it ends a footnote of one paragraph the preview no longer shows that footnote.
- Clicking a list item, or a paragraph inside an alert or admonition, opens a text box with that part only, so the sample lands right after that part, which can still split the list or the alert in the document.
- A fenced sample written inside a directive body with the same kind and length of fence can close that directive, as it already could before this change.
- A reference definition written over several lines right under a `(label)=` line can leave the sample between the label and its block, or move the label to the sample.
- In two unusual shapes around a footnote definition under a `(label)=` line, the sample can take the label or go further down than the end of the list.

## Test plan

- [x] New or changed tests (the tests of the new behaviour fail on the previous code)
- [x] Requirements: SwRS updated, markers in code and tests, `just requirements-update`
- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [x] Local gates: `just check` at 6294c23 (carried from b350ed5: every step passed; 9642 unit tests passed, 0 failed, 103 skipped; the restack only resolved `CHANGELOG.md` and a blank line in the requirements log)
- [x] Review: approved at 6294c23 (carried from b350ed5)
- [x] CI green at 6294c23 (the jobs a pull request skips did not run)

## Internal references

CR-752, batch-16.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
