# Gaps left around sample insertion and label lines

## Goal

A writer inserts a sample block (Mermaid, Table, Admonition and so on) near a label line, a footnote or a directive. The sample must not take the label away from its block, hide a footnote or close the directive around it. CR-752 (PR #912, released in 1.19.0) left seven gaps of this kind. This change fixes six; the seventh, gap 4, is a separate inbox item (Q1).

A label line is a MyST target, `(name)=`: it names the block that follows it.

## Base

`origin/main` at `e1b587186`. The line and behaviour references below were read there. Gaps 1, 2, 3, 5, 6 and 7 were reproduced there by calling the actions and the renderer directly, with no VS Code window.

## Decisions

From `02-answers.md` (2027-01-01):

| | Decision |
| --- | --- |
| D1 | No grill question is asked. The CR runs in batch-16 |
| D2 | Behaviour follows what the shipped product already does elsewhere |
| D3 | A point that needs a product decision is an open question, never decided here |

## What changes

In the tables, `|` is the caret and `§` the place of the sample, in the text of the open text box. In the rows about tables, the caret is described in words.

### Gap 1: a line that only looks like a label

File: `src/page/modules/sampleBlocks.ts`. The patterns `NOT_PARAGRAPH` and `TARGET` accept any text between the parentheses. `TARGET_LINE`, in the same file, already copies the renderer's rule: 1 to 100 characters among letters `a-z` and `A-Z`, digits and `| @ < > * . / _ - + :`, nothing after `=` but spaces, indented less than 4 columns in its container.

Every place that recognises a label line uses the renderer's rule. Any other line is ordinary text: `(x y)=`, `(x, y)=`, `(été)=`, `()=`, a name over 100 characters, or text after `=`.

| Text and caret | Today | With this change |
| --- | --- | --- |
| `- a\|a\n(x y)=\nZed.` (one list item in the preview) | `- aa\n(x y)=§\nZed.` cuts the item | `- aa\n(x y)=\nZed.§` |
| `Term\n: de\|f\n(x y)=\n# Head` | `: def§\n(x y)=` cuts the definition | `: def\n(x y)=§\n# Head` |
| `(x \|y)=\n# Head` (a paragraph, then a heading) | After `# Head` | `(x y)=§\n# Head` |

### Gap 2: HTML table and Table with caption with a line directly under the table

File: `src/page/modules/tableEditActions.ts`. `tableAtCaret` takes every line up to the next blank line as a row. With one column, `(x)=` and `# Head` become rows of the HTML table, or go inside `:::{table}`. With two columns or more, the lines do not parse as rows and a second, empty table is inserted.

The table ends where the preview ends it: before a label line, and also before any other line that starts a new block, such as `# Head`, `> quote` or the closing `:::` of a directive. These lines have the same cause and were reproduced too. A plain text line stays a row, as in the preview.

| Table, caret in a cell | Action | With this change |
| --- | --- | --- |
| One or more columns, `(x)=` then `# Head` directly under it | HTML table | The table is converted; `(x)=` and `# Head` stay under it, unchanged, set apart by a blank line |
| The same | Table with caption | The table alone is wrapped; the label still names the heading |

`tableAtCaret` also serves Column alignment and the table conversion, which get the same end of table.

### Gap 3: a label inside a footnote, a list item or a quote

File: `src/core/render/fastMystToHtml.ts`, `transformTree`. This is a renderer defect, and it happens without any sample. For a label nested in another block, the code takes the label's position inside its own parent and applies it to the top-level blocks of the document. The label's id then lands on an unrelated block. When that block is the footnote definition, its own id is overwritten and the footnote section disappears.

| Document | Today |
| --- | --- |
| `x[^1]\n\n[^1]: a note\n    (x)=`, then two paragraphs | The footnote section is missing; with one or three paragraphs it is there |
| `- a\n\n  (x)=`, then two paragraphs, then `# Four` | `id="x"` is on `# Four`; the icon in the list has no id |
| `- aa\n  (x)=\n    more\n[^1]: n\n\nZed.` with a math sample after the footnote | The id moves from `more` to the sample |

With this change, a label names the next block of its own parent, and never a block outside it. With no block after it in its parent, it names nothing, and its anchor icon keeps the id, as SwRS-MDOKFSTUDIO-MYST-010 (S2) already states for a label at the end of the document. Top-level labels do not change.

The code copies the `myst-to-html` package on purpose, and that package has the same defect. The comment above the code and the notes of SwRS-MDOKFSTUDIO-PREVIEW-002 say that nested labels differ, and why. `test/core/render/fastMystToHtml.test.ts` compares both writers on documents; its list keeps its documents and its assertion.

### Gap 5: a reference definition on several lines under a label

File: `src/page/modules/sampleBlocks.ts`. `REFERENCE_DEFINITION` matches only the first line of a definition. The address and the title may be on the following lines. The whole definition, as the renderer reads it, is passed over.

| Text and caret | Today | With this change |
| --- | --- | --- |
| `(a\|)=\n[r]:\n  http://u\n  "t"\n# T` | The sample goes before `# T` and takes the label | After `# T` |
| `(a)=\n[r]: u\n  'ti\|t'\n# T` | The same | After `# T` |
| `(a)=\n[r]:\nhttp\|://u\n\npara` | The sample goes before `para` and takes the label | After `para` |

### Gap 6: footnotes written directly under a list

File: `src/page/modules/sampleBlocks.ts`. In the preview, a footnote definition written directly under a list ends that list: a `- b` after it starts a second list, and a label after it is outside the first list. The shipped rule puts the sample after the footnote line (`- a|a\n[^1]: n\n\nZed.` gives `[^1]: n§`). The same place applies to these shapes:

| Text and caret | Today | With this change |
| --- | --- | --- |
| `- a\|a\n[^1]: n\n  (x)=\n\nZed.` (the label names `Zed.`) | After `(x)=`: the sample takes the label | `[^1]: n§\n  (x)=` |
| The same with `  [^1]: n` indented by 2 | The same | The same |
| `- a\|a\n[^1]: n\n  (x)=\n- b\n\nZed.` | After `- b` | `[^1]: n§\n  (x)=` |
| `- a\|a\n[^1]: n\n- b\n\n(x)=\n\nZed.` | After `- b` | `[^1]: n§\n- b` |
| `- a\|a\n[^1]: n\n- b\n  (x)=\n\nZed.` | After `(x)=` | `[^1]: n§\n- b` |

The shape `- a|a\n  (x)=\n    more\n[^1]: n\n\nZed.` keeps its place, after the footnote. Its label moved because of gap 3.

### Gap 7: a fenced sample inside a directive with the same fence

File: `src/page/modules/editActionHelpers.ts` (`insertBlockAt` and `insertBlockAfterSelection`, which every sample goes through), with the fences known by `sampleBlocks.ts`. Today the sample's closing line also closes the directive, and the directive's own closing line then opens a code block that swallows the rest of the document.

The product already has a rule: the outer fence is longer than the longest fence inside (SwRS-MDOKFSTUDIO-EDIT-096 for Admonition). It applies here. When an enclosing directive has the sample's fence character and a fence that is not longer, its opening and closing lines are lengthened to one more than the longest fence inside, from the innermost directive outwards.

| Text box, caret in `body` | Action | With this change |
| --- | --- | --- |
| `:::{note}\nbody\n:::` | Admonition (tip) | `::::{note}\nbody\n\n:::{tip}\n\n:::\n\n::::` |
| ```` ```{note} ```` with `body` | Mermaid | The note's two fences get 4 backticks; the diagram keeps 3 |
| `::::{note}\n:::{tip}\nbody\n:::\n::::` | Admonition (tip) | The outer fences get 5 colons, the middle ones 4, the sample 3 |
| `:::{note}\nbody\n:::` | Mermaid | Nothing is lengthened: the fence characters differ |

- The sample and the fences are one edit, so one Undo restores the text. The sample's word is selected as today.
- Only the run of fence characters changes: indentation, quote marks, name, title and options stay.
- Table with caption follows the rule when it wraps a table inside a directive, since gap 2 makes that wrap possible in `:::{note}`.
- The fix needs the directive's fence lines in the text box. A click on the title or the frame of an admonition opens the whole of it; a click on a paragraph of its body opens that paragraph only (SwRS-MDOKFSTUDIO-EDIT-005). That second case is not fixed here (Q2).

### Requirements, skill and changelog

- SwRS-MDOKFSTUDIO-EDIT-094, "Details" lines: the label rule (gap 1), definitions on several lines (gap 5), the footnote under a list (gap 6), and the fence rule for every sample (gap 7).
- SwRS-MDOKFSTUDIO-TABLE-017 and TABLE-018: where the table ends (gap 2). TABLE-017 also gets the fence rule.
- SwRS-MDOKFSTUDIO-MYST-010: a nested label names the next block of its own parent only. SwRS-MDOKFSTUDIO-GFM-019: a label in a footnote never hides it. SwRS-MDOKFSTUDIO-PREVIEW-002: the difference with the package (gap 3).
- `just requirements-update`, and a dated entry in `requirements/tiers/log.md`.
- `CHANGELOG.md`, under `## Unreleased`: `fix:` lines for the insertion gaps and for the vanished footnote.
- No syntax is added or removed, so the writing skill changes only if it states one of these rules otherwise.

## Out of scope

- Gap 4: a click on a list item or a paragraph of an alert opens only that part, so the sample can split the block in the document. It is the inbox item `an-inserted-sample-goes-after-the-whole-` (Q1).
- Actions that wrap selected text inside a directive, such as Admonition on a selection. They close the directive in the same way (Q3).
- The results of the raw copy, which shares the line scan `src/core/mapping/rawCopyScan.ts`: they do not change.
- Comment (`%`) and block break (`+++`) lines, and a fence that is never closed.

## Evidence

Each new test fails on `e1b587186` and passes at the head under test. The insertion tests go in `test/page/modules/sampleInsertion.test.ts` and check the text produced by the action; "in the preview" means that the test also renders the text with `renderMyst`.

- **C1**: gap 1. The three rows of its table give the stated place, and each other form listed there is treated as text under a list item, a quote and a table.
- **C2**: gap 2. HTML table and Table with caption, on a table of one column and of two, with `(x)=` and `# Head` directly under it, convert or wrap that table only. In the preview, `x` still names the heading.
- **C3**: gap 2. The same two actions end the table before `# Head`, `> quote` and a closing `:::`; a plain text line under the table stays a row.
- **C4**: gap 3. In the preview, a footnote that holds a label shows its section and its text with 0 to 4 blocks after it, for both indented shapes: `[^1]: a note\n    (x)=` and a label after a blank line.
- **C5**: gap 3. In the preview, a label nested in a list item, a quote, a directive and a footnote puts `id="x"` inside that block exactly once, with 0 to 5 blocks after it, a heading among them.
- **C6**: gap 3. The comparison test of `fastMystToHtml.test.ts` passes with its documents and its assertion unchanged.
- **C7**: gap 5. The three rows of its table give the stated place, and in the preview `a` names the same block before and after the insertion.
- **C8**: gap 6. The five rows of its table and the `more` shape give the stated place, and in the preview `x` names the same block before and after the insertion.
- **C9**: gap 7. The four rows of its table give the stated text. In the preview, the sample is inside the directive and the paragraph after the directive is still a paragraph.
- **C10**: gap 7. The result is one edit, with the sample's word selected; the same holds for a directive inside a list item and inside a quote, and for Table with caption on a table inside `:::{note}`.
- **C11**: the existing tests pass with their assertions unchanged, except one. In "a `(label)=` line directly under a block is no line of it…", the rows that expect HTML table and Table with caption to insert a new table under a two-column table now expect that table to be converted or wrapped. The pull request says why.
- **C12**: the raw copy tests pass unchanged.
- **C13**: `just requirements-lint` and `just check` pass on the rebased head, and the pull request CI is green at the same commit.

## Decisions of the owner and the Site Manager (2027-01-01)

These override any other line of this document. No open question.

1. A label that ends a list item, quote, directive or footnote names nothing outside its parent; its
   anchor icon keeps the id. SwRS MYST-010 records this as a known difference from a Sphinx build.
2. A sample whose fence would close the directive it is written in lengthens the enclosing fence lines in
   the same edit.
3. The table ends, for HTML table, Table with caption, Column alignment and Convert, at every line the
   preview ends it at, `%` and `+++` included (this replaces the matching Out of scope line). The evidence
   lists them and checks each against the rendered table. SwRS TABLE-016 and TABLE-022 are updated too,
   with one criterion that Column alignment and Convert stop at the same line.
4. The two existing rows of `sampleInsertion.test.ts` that place a sample in a backtick `{note}` change:
   the place holds, the edit now also carries the longer fences; the pull request says why.
5. One CR. Gap 4 stays in its own inbox item; the text-box-only paragraph case joins it; actions that
   wrap a selection stay out of scope.
