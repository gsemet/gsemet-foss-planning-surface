## Summary

A writer who inserted a sample block (Mermaid, table, admonition and so on) near a label line `(name)=`, a footnote or a directive could get a broken document: the sample took the label away from its block, or closed the directive around it. Separately, a label written inside a footnote could make the whole footnote section disappear from the preview.

## Deliverables

A sample written inside a directive with the same fence character now lengthens the directive's fence, in the same edit:

```text
before            after "Admonition (tip)" in body
:::{note}         ::::{note}
body              body
:::
                  :::{tip}

                  :::

                  ::::
```

| Case | Before | After |
| --- | --- | --- |
| A line like `(x y)=`, which the preview shows as text | Treated as a label | Treated as text |
| HTML table or Table with caption, with `(x)=` or a heading directly under the table | Those lines joined the table, or a second empty table was added | The table ends where the preview ends it |
| A label nested in a list item, quote, directive or footnote | Its id landed on an unrelated block; a footnote could vanish | The label names the next block of its own parent |
| A link definition on several lines under a label | The sample took the label | The sample goes after the definition |
| A footnote written directly under a list | The sample could take the label | The sample goes after the footnote |
| A plain text line under a table of two columns or more | HTML table and Table with caption added a second, empty table | The line is a row of the table, as in the preview |

## Changes

- `sampleBlocks.ts`: the preview's own label rule, multi-line reference definitions, footnotes under a list.
- `tableEditActions.ts`: where a table ends, shared by HTML table, Table with caption, Column alignment and the table conversion.
- `editActionHelpers.ts`: the enclosing directive fences are lengthened, as one edit.
- `fastMystToHtml.ts`: a nested label names only a block of its own parent.

## Impacts

No visual change in the extension's interface: the change is in the text that the insert actions produce and in which block a nested label names in the preview.

- A label that ends a list item, quote, directive or footnote names nothing outside it; its anchor icon keeps the id. This differs from a Sphinx build.
- HTML table now leaves a blank line under the converted table when a line followed it directly.
- Two existing tests that insert inside a backtick `{note}` directive changed: the sample goes to the same place, and the edit now also lengthens the directive's fence.
- One case changes what a label names: with a footnote and `(x)=` both indented into a list item, `x` named nothing before the insertion and names the paragraph after the sample's place once the sample is inserted.
- In an existing test, a label line under a two-column table used to expect a second, new table; the existing table is now converted or wrapped.

## Autonomous decisions

In the footnote case above, the sample goes between the footnote and the label line, so the label reaches the paragraph it was written for.

## Blast radius

Grade: 2

Several insert and table actions and the preview's rendering of nested labels change; a plain `git revert` restores the previous behaviour.

## Test plan

- [ ] New or changed tests (they fail on the previous code)
- [ ] Requirements: SwRS updated, markers in code and tests, `just requirements-update`
- [ ] Changelog: user-facing lines under `## Unreleased` in `CHANGELOG.md`
- [ ] Local gates
- [ ] Review
- [ ] CI green

🤖 Generated with [Claude Code](https://claude.com/claude-code)
