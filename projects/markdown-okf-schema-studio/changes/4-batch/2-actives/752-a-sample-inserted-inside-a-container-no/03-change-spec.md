# A sample inserted inside a container goes after the whole block

## Goal

A writer puts the caret in a list, quote, code, math or HTML block, definition list or table and inserts a sample block (Collapsible, Mermaid, Table and so on). The sample goes after the whole block, which stays as it was. Today the sample is written at the caret and cuts the block in two.

Three questions at the end are open. Q1 decides whether the most common gesture, a click on a list item, is fixed.

## Base

CR-746 (PR #901, open), read at `c1fcadab8`. It made a sample go after the paragraph or heading that holds the caret; this change needs its code. The user wants this change before release 1.19.0, in batch-16.

## Decisions

| | Decision | Source |
| --- | --- | --- |
| D1 | The sample goes after the whole block that holds the caret, never inside it | User, 2026-12-29 |
| D2 | With nested blocks, the whole block is the outermost one | User, 2026-12-29 |
| D3 | The rest of the CR-746 rule for paragraphs applies here too | User, 2026-12-29 |
| D4 | The change is based on CR-746, and ships before 1.19.0 in batch-16 | User, 2026-12-29 |

## What changes

### Where the sample goes

`|` is the caret and `§` the place of the sample, in the text of the open text box.

| Caret in | Today | With this change |
| --- | --- | --- |
| A list item | `- a\n- b\|b\n- c` is cut at the caret | After the last line of the list: `- a\n- bb\n- c§` |
| A quote or a GitHub alert | Cut at the caret | After its last line, unquoted continuation lines included |
| A fenced or indented code block, or a code directive such as `{code-block}` or `{mermaid}` | Cut at the caret | After the closing fence, or after the last indented line |
| A math block (`$$` or `\begin{align}`) | Cut at the caret | After its closing line |
| An HTML block or an HTML comment | Cut at the caret | After the last line of the block as the renderer reads it (`<details>`: Q3) |
| A definition list: term, definition or continuation | Cut at the caret | After the whole list, all its terms included |
| A pipe table | Cut at the caret, except by the table actions | After its last row |
| A footnote definition | Cut at the caret | After its last line |
| A list in a quote, code in a list item, and any other nesting of the blocks above | Cut at the caret | After the outermost block |

The answers do not name the footnote definition. It is here because D1 covers any block, and CR-746 lists it with the others as "split at the caret".

A block ends where the renderer ends it. For example, `- a` followed by `* b` is two lists, so the sample goes between them.

### What D3 brings from CR-746

- **Before the first character of the whole block**: the sample goes above it, as today. Before the first character of a later item or line, the caret is inside the block, so the sample goes after it.
- **On a blank line between two lines of the same block** (between two items of one list, or in a code block): the caret is inside the block, so the sample goes after it. On any other blank line, nothing changes.
- **With a selection**: the actions that wrap it (Collapsible, Admonition, Dropdown, Definition list, Math, Figure) do not change. The others use the end of the selection as the caret and leave the selected text as it is.
- **Blank lines, selected words and Undo**: missing blank lines are added around the sample and not doubled, the same words of the sample are selected, and it is one edit.
- **`/` menu**: it gives the same result once its query is removed.

### The heading after a list with a `<br>` line

In `- a\n\n  <br>\n# Ti|tle`, the sample cuts the heading today. `otherBlockLines` lets the HTML block opened by `<br>` run past the end of the list, up to the next blank line, so it takes the heading for HTML. The HTML block must end with the list item that holds it. The sample then goes after the heading. The same shape with `<div>` in place of `<br>`, and with an underlined heading, fails in the same way and is fixed with it.

### Code

- `sampleOffset` in `src/page/modules/editActionHelpers.ts` chooses the place for every sample action, through `insertBlockAt` and `insertBlockAfterSelection`. The change belongs there, not in each action.
- `otherBlockLines`, in the same file, gets the `<br>` fix.
- `afterTable` in `src/page/modules/tableEditActions.ts` moves the caret to the end of the table first. For a table inside a list or a quote, the new table must then go after the outermost block.
- **HTML table** with the caret in a pipe table still converts that table, and **Table with caption** still wraps it.
- `scanSource` in `src/core/mapping/rawCopyScan.ts` gives the line ranges of most of these blocks. The raw copy uses it too, so its results for the raw copy must not change.

### Requirements

- **SwRS-MDOKFSTUDIO-EDIT-094**: its "Details" line lists the blocks where a sample stays at the caret. It must state the new rule. Add a scenario for the caret inside a container.
- **SwRS-MDOKFSTUDIO-TABLE-015**: S4 gains the table inside a list or a quote.
- **EDIT-096, 097, 098, 104, 125, 126, 131, DIAG-005, TABLE-017 and TABLE-018**, and the use case **StRS-MDOKFSTUDIO-TABLE-008**: where they say "after the paragraph that holds the caret", say "after the block that holds the caret".
- Run `just requirements-update` and add a dated entry to `requirements/tiers/log.md`.

### Tests and documents

- `test/page/modules/sampleInsertion.test.ts` has assertions that expect the cut "at the caret, as before" in lists, quotes, code, math, HTML, tables and definition lists. They now expect the sample after the block. The pull request says why: D1 replaces that behaviour.
- `docs/user/charts.md`: "after the paragraph that holds the caret" becomes "after the block that holds the caret".
- `CHANGELOG.md`, Unreleased: one `fix:` line.
- The writing skill does not change, since no rendered syntax changes.

## Out of scope

- Table of contents, Horizontal rule and an empty Code block, which keep going after the caret's line (CR-746).
- Actions that insert no sample block, such as Footnote, inline Math, Image, Alert, lists and checkboxes.
- The content of the samples.
- A fence or a comment that is never closed: it runs to the end of the text, so the sample goes there and is still read as part of it.

## Evidence

- **C1**: in `test/page/modules/sampleInsertion.test.ts`, each row of the first table is tested with the caret in the middle of the block and with text after the block. The block is unchanged and the sample follows it, with one blank line on each side. Each row runs with one action per helper (`mermaid` and `math` display) and fails on the base.
- **C2**: with the caret in a list item, every sample action that CR-746 covers puts its sample after the list, with the same words selected as in an empty text.
- **C3**: nesting: a list in a quote, a quote in a list, code in a list item and a table in a list each give one sample, after the outermost block. The table case also runs with the three table actions, except that **HTML table** converts and **Table with caption** wraps as before.
- **C4**: the places from CR-746: before the first character of the block, before the first character of its second item, on a blank line between two items, on a blank line in a code block, and on a blank line after the block.
- **C5**: with a selection inside a list item, a wrapping action gives the same result as on the base, and Mermaid goes after the list with the selected text unchanged.
- **C6**: `- a\n\n  <br>\n# Ti|tle`, the same with `<div>`, and the same with an underlined heading: the sample goes after the heading. All three fail on the base.
- **C7**: a sample placed after each block of C1 is checked with the project's renderer: the original block renders as it did without the sample, and the sample is a separate block after it.
- **C8**: in `test/page/modules/slashMenu.test.ts`, a query typed in the middle of a list item is removed, the list is whole, and the sample follows it in one replacement.
- **C9**: the CR-746 tests for paragraphs and headings, and the existing raw copy tests, pass with their assertions unchanged.
- **C10**: `just requirements-lint` and `just check` pass, and the pull request CI is green at the same commit.

## Questions for the Chief of Staff

Answered by the user (2026-12-29): the recommended answer for Q1 (A), Q2 and Q3; see 02-answers.md.

**Q1. What happens when the text box holds only part of the block?**

A click on a list item opens a text box with that item only (SwRS-MDOKFSTUDIO-EDIT-005 S3). A click on a paragraph or an item inside an alert or an admonition also opens only that part. An action sees and changes only the text box, so "after the whole block" can only mean the end of the box. In the document, the sample then lands between two items and still splits the list, or splits the alert. The whole list is in the box only when the list itself is opened or while it is being typed.

- **A**: the rule applies to the text in the box. The item is no longer cut, but the list still is. This is the change described above, and it fits before 1.19.0.
- **B**: the sample is written after the outermost block in the document, outside the box. This follows D1 to the letter. It needs a new way to save the open edit and write elsewhere, with Undo and focus to define, so it is a larger change.

Recommended: A now, with an inbox item for B. This leaves D1 unmet for a click on a list item, so the user should confirm it.

**Q2. Is a directive such as `:::{note}`, a card or a tab a block to leave, or a place to write in?**

D2 read literally puts the sample after the note. CR-746 keeps it inside the note when the caret is in one of its paragraphs, and a test checks that. The intent does not list directives.

Recommended: keep the sample inside a directive whose body is Markdown, after the outermost block within that body. After the whole directive when the caret is on its opening, option or closing lines, or when its body is data, such as `{list-table}`.

**Q3. Does `<details>` count as one block up to `</details>`?**

The renderer ends an HTML block at a blank line, so the block that Collapsible writes is several blocks. With the caret in the summary, the sample would go between the summary and the content, inside the collapsible. With the caret in the content, it already goes after that paragraph, still inside.

Recommended: from the summary or a tag line, after `</details>`. From the content, inside, as for a directive in Q2.
