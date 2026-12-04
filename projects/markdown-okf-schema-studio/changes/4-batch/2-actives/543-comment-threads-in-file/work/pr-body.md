## Summary

Review threads started in the preview were stored in `<name>.comments.json` next to the document,
placed by line numbers and a quote. A plain editor or an agent that rewrote the text made the two
files drift apart. Threads are now written into the Markdown file itself, in HTML comments the
preview hides, so a thread follows its passage through any rewrite that keeps its markers. A comment
on text in a table cell, a list item or a note highlights that text only; a selection that ends inside
inline code, a role or inline math takes that whole construct, and so does one that ends in an
image or a URL.

The pull request also upgrades `dompurify` (shipped through `mermaid`) from 3.4.17 to 3.5.0, in its
own commit: the dependency audit fails on 3.4.17, as it does on `main`, for the advisories
GHSA-hrxw-jjj6-2g2j (high) and GHSA-qm7q-q8h9-jg8q (medium).

Fixes #604

## Deliverables

One thread is a start marker, an end marker and a thread block:

```markdown
Select a sentence. <!-- COMMENT:t_1a2b3c4d:start -->This passage is under
review.<!-- COMMENT:t_1a2b3c4d:end --> The next sentence.

<!-- COMMENT:t_1a2b3c4d:thread
<comment id="c_5e6f7a8b" name="Ada" date="2026-12-03T13:00:00.000Z">
Can we clarify this passage?
</comment>
-->
```

In a table cell, a list item or a note the two markers sit around the selected text, and the thread
block follows the whole table or list:

```markdown
| Backend | <!-- COMMENT:t_1a2b3c4d:start -->120<!-- COMMENT:t_1a2b3c4d:end --> ms |
```

A comment is an ordinary edit of the open document: one undo step, saved by you or by autosave.

```mermaid
flowchart LR
  page[page: comment box and highlights] -->|selection| host[session/features/comments.ts]
  host --> doc[documentComments.ts]
  doc --> plan[core/comments: inFileThreads, inFilePlacement, inFileSource]
  plan --> buffer[(open document buffer)]
  host -->|read only, moved on first action| json[(.comments.json)]
  render[core/render/commentMarkers.ts] --> page
```

| | Before | After |
| --- | --- | --- |
| Where a new thread is stored | `<name>.comments.json` | the Markdown file |
| What places it | lines, quote, context | two markers with the thread ID |
| When it is written | at once, to the JSON file | in the editor buffer, saved like any edit |
| Existing `.comments.json` threads | | still shown; moved into the document on reply, resolve or reopen |
| `preview.showComments` off | chips and marks hidden | no threads shown and none created |
| Thread button and `/thread` | `<!-- THREAD` comment | the new format around the block |

Because a comment now edits the document, the page redraws after each save. So that this stays cheap
on a large document, the page now keeps unchanged blocks in place on every update. Elements restyled
when one comment is saved on the 464-line test document (the limit is 100):

| | Without these page changes | With them |
| --- | --- | --- |
| Edit mode off | 23,973 | 74 to 77 |
| Edit mode on | about 28,700 | about 3,200 |

The figures "with them" hold with the default (Margin) width and with Auto width, whether Git tracks
the document or not.

Compared with a one-word edit on the previous version, on the same document (medians; "time" is the
page's work plus the host's re-render and thread read):

| Setup | Edit mode | Comment save: elements, time, file write | One-word edit before: elements, time |
| --- | --- | --- | --- |
| Margin width, Git | off | 75, 266 ms, 245 ms | 3,076, 281 ms |
| Margin width, Git | on | 3,194, 317 ms, 225 ms | 4,981, 305 ms |
| Auto width, no Git | off | 74, 292 ms, 226 ms | 8,654, 299 ms |
| Auto width, no Git | on | 3,193, 378 ms, 244 ms | 10,559, 369 ms |
| Auto width, Git | off | 77, 294 ms, 238 ms | 8,657, 285 ms |
| Auto width, Git | on | 3,196, 374 ms, 242 ms | 10,562, 350 ms |

The file write is the host's work before the redraw; a one-word edit typed in the editor has no such
step. Planning the new thread takes about 180 ms of it: 131 ms to render the document before and after
and check that the page does not change, 18 ms to read back the written threads, 17 ms to find the
top-level blocks and 5 ms to check a plain Markdown reader's page. The other 45 to 60 ms apply the
edit and send the messages to the page. The cost of VS Code applying the edit was not measured.
Figures at `82e1868`, headless Chromium, 6 repetitions each. The timings were not measured again
after the later page changes; with them, the restyle tests give 74 and 77 elements with edit mode
off (the edit-mode-on figure was not measured again).

## Approved requirements changed

The maintainer agreed to these changes before the work. The request for their review was refused by
the forge: `Review cannot be requested from pull request author.` (HTTP 422).

- `StRS-MDOKFSTUDIO-REVIEW-001`: threads are read from the document (a comments file stays
  readable); a thread with missing, duplicated or misordered markers is listed as orphaned with its
  reason and kept. Its rationale also loses the bullet "Writing a new comment is refused while the
  file is not valid.": a new comment no longer writes a comments file.
- `StRS-MDOKFSTUDIO-REVIEW-003`: a change is written into the open document as one undo step; no
  comments file is created; a thread of one moves into the document on its first action.
- `StRS-MDOKFSTUDIO-REVIEW-012`: the setting turns review threads off entirely; it still hides the
  gray chips of ordinary HTML comments.
- `StRS-MDOKFSTUDIO-REVIEW-015`: the Thread action inserts a thread in the new format; existing
  `<!-- THREAD` comments are shown, answered and deleted as before.

## Blast radius

Grade: **3**. It changes where review data is written (into users' Markdown files) and how the
preview applies every live update. A revert restores the old code, but threads already written into
documents stay in them: the previous preview shows each as three gray "comment" chips (start, end,
and the block with its messages), not as a thread, and threads moved out of a JSON file do not
return to it.

## Autonomous decisions

Format and gaps of the specification:

- The Thread button puts markers around the block and the thread block below, so one format covers
  every thread.
- Existing `<!-- THREAD` comments are not converted: they have no passage to convert.
- The first reply, resolve or reopen of an orphaned comments-file thread appends it at the end of
  the document without markers: nothing is guessed.
- A comments file whose last thread leaves is kept with an empty list; a renamed document still
  takes its comments file along.
- A start that would open a line (a list item, a table cell, a line of a note) is written at the end
  of the text line before, or on its own line before the block, since a comment that opens a line
  turns it into raw HTML.
- Code blocks, display math, diagrams, figures and `{csv-table}` (a raw body) take the whole block;
  so does an edge for which no placement leaves the rendered page unchanged (a link address, an HTML
  tag other than `<img>`, and the footnote, raw-image and indented-paragraph forms under Known
  gaps).
- A selection edge inside inline code, a role or inline math puts its marker just outside the whole
  construct, which is then highlighted, in a cell, a list item, a note or a paragraph (decided by
  the batch's Chief of Staff). An image, an inline `<img>` tag and a URL written as `<...>` or bare
  are taken whole in the same way (same decision). An image has no text, so the page frames it, and
  a click or the keyboard on it opens the thread.
- For the first line of an untitled note or alert the start marker goes to the end of the text line
  before the block (on a line of its own when there is none), and the highlight skips the title
  Studio adds.
- The HTML table conversion keeps the markers of a cell as comments.
- `markdown-it`, already shipped through `myst-parser`, is now a direct dependency: it checks that a
  placement leaves a plain Markdown reader's page unchanged.
- The last four thread reads are kept, so a save parses each text once.
- No Comment button over code, diagrams and math, as before.
- Undo after a comments-file thread moved removes it from the document while the JSON entry is
  gone (Redo brings it back).
- A comment is still refused on a never-saved document.
- With the setting off, the gray chips of ordinary comments stay hidden as before.

Placement and actions:

- The selection is mapped to source offsets with the rendered-to-source alignment used by "Copy as
  Markdown", not the find-and-replace mapping, which cannot cross formatting; the Markdown parser
  decides what counts as HTML.
- A boundary takes its exact source offset or widens; when the two edges are in different blocks,
  only the failing one widens; blank lines at the end of a block range are ignored; markers on their
  own lines get blank lines around tables, HTML and indented text.
- A new thread block goes after the thread blocks and stand-alone end markers that follow its block;
  inside a raw `<details>` it stays inside.
- A comment whose box was opened before the document changed is written only when the selected text
  is at its lines and appears nowhere else; a whole-block one is then always refused.
- On an orphaned thread of the document, reply, resolve, reopen and delete work on your act; a
  thread block with a duplicated ID or that cannot be parsed refuses all four.
- The 1000-thread limit is refused with "the document holds too many threads."; refusals keep the
  "The comment was not saved: ..." warning.
- The page generates new IDs; a duplicated thread ID is keyed `id#2` on the page.

Comments files:

- A quote that is not found or is ambiguous in its block takes the whole block; an anchor that
  cannot be placed refuses the move; an ID already used or outside the accepted form is replaced;
  offset dates are converted to UTC.
- Delete of a comments-file thread is not refused by an open Markdown edit.
- An unreadable comments file keeps the last read threads; with the setting off it is neither read
  nor watched.
- Requirements about moved lines now apply to comments-file threads only.

Preview and editor:

- Threads are posted only when the page shows the text they were read from; after a failed render
  they are posted on the old page. Every change of the shown document posts them again.
- Document threads claim highlighted text before comments-file threads; a range with no text shows a
  badge on its first block; an orphan entry shows its reason in place of the quote; marker elements
  do not split quoted text.
- Selection edges are read when the comment box opens, falling back to block lines; the box stays
  open if the setting is turned off.
- Thread surrounds the whole text of a top-level block editor. On a labelled or nested block, a
  directive part, a footnote definition or the properties, it opens the comment box for the whole
  block instead (a changed editor must be saved first). It is not offered with nothing to wrap, with
  an unclosed fence, math, comment, `pre`, `script`, `style` or `textarea`, in a table cell, or with
  the setting off. Its button has no colour swatch.
- Text typed in an inserted thread block is escaped on save, so a typed literal `&amp;` reads as
  `&`; a thread block inserted this way may precede later thread blocks.
- No "Blank line" row is offered inside a thread block.
- The first-block spacing rule is now an attribute set by the page.

Page updates:

- Unchanged blocks are kept and only new or moved ones inserted; a block whose line numbers cannot be
  matched safely is rebuilt (radio buttons and tab sets still are).
- A wide table or diagram is measured again only when its content, size or surroundings change
  (`SwRS-MDOKFSTUDIO-LAYOUT-023`, one scenario changed).
- `SwRS-MDOKFSTUDIO-REVIEW-223` is narrowed to "with edit mode off", with the edit-mode figure as a
  known issue.

Requirements and tests:

- `SwRS-MDOKFSTUDIO-REVIEW-225` to `-230` are new (proposed); `-119` is rewritten (a save never
  writes a comments file); `-219` and `-227` criteria and links
  follow; `SwRS-MDOKFSTUDIO-TRUST-005`, the comparison page and the README are updated too.
- `StRS-MDOKFSTUDIO-REVIEW-015` gains a third scenario and `-003` one more refusal bullet.
- Requirement scenario numbers are never reused: a scenario keeps its number while its situation is
  the same, even with a new outcome or title, and one with another subject is retired.
- Unused anchor and thread helpers are removed, with the three tests of writes on save, so
  `SwRS-MDOKFSTUDIO-REVIEW-119` loses scenarios; the table-comment undo scenario now also covers a
  thread orphaned by removing its row.
- The writing skill's `THREAD` example is replaced by a `COMMENT` one.

## Known gaps

- With edit mode on, saving one comment on a large document still restyles about 3,200 elements
  (limit 100): the insert-point hover rules and the table row and column handles would need a
  redesign.
- A comment save takes about as long to redraw as a one-word edit did, and about 0.23 to 0.25 s more
  before the redraw for the file write. Medians for Margin width with Git, Auto width without Git and
  Auto width with Git: with edit mode on, 317, 378 and 374 ms without the file write and 545, 623 and
  623 ms with it; with edit mode off, 266, 292 and 294 ms without and 511, 522 and 540 ms with it. The
  one-word edit before took 305, 369 and 350 ms (on) and 281, 299 and 285 ms (off).
- After a "The document changed meanwhile. Try again." refusal, Save from the same box is refused
  again: copy the text, close the box and select again.
- A browser hover or sibling style that changes a table's natural width without changing its boxes
  is picked up only at the next other change.
- The real VS Code tests cover two cases only in part: resolving or creating a comment while a
  comments file is invalid, and reopening a thread moved from a comments file (both are covered by
  the host tests).
- In backtick-fenced directives (```` ```{note} ````, ```` ```{warning} ````, ```` ```{list-table} ````,
  the form Studio's own list-table conversion writes) a plain Markdown reader shows the markers as
  text; the preview does not.
- A thread inside an HTML `<table>` written in the source, a converted one included, is kept but
  shows no highlight.
- The table cell editor shows the markers of a cell as raw text.
- A comment that starts or ends in a footnote definition whose whole text is one token with no space
  (`[^1]: ![alt](a.png)`, `[^1]: <https://example.com/x>`, `[^1]: https://example.com/x`,
  `[^1]: <img src="a.png" alt="alt">`, `[^1]: Word.`) takes the whole top-level block: a quote, list
  or note around the definition is taken in whole; at top level, the definition and the definition
  lines under it with no blank line. The footnote's own text is not highlighted, and a comment on it
  alone at top level shows a badge (accepted by the batch's Chief of Staff).
- An `<img>` tag that is a block of raw HTML of its own takes the whole top-level block: for
  `> <img src="a.png" alt="alt">`, the whole quote; the same for a note, an alert or a loose list,
  which is highlighted with its other content. At top level, a passage that ends on that image shows
  a badge and no highlight. Alone on the line of a tight list item, the markers stay around the tag
  (accepted by the batch's Chief of Staff).
- An end in a later paragraph of a footnote or definition list indented four spaces or more
  (`[^1]: First.`, blank line, `    See <https://e.org/x>`) takes the whole top-level block: other
  viewers show that paragraph as code (accepted by the batch's Chief of Staff).
- A selection of ordinary words in such a later paragraph (`x[^1]`, blank line, `[^1]: First.`,
  blank line, `    Second words here.`, or the same under a definition-list term) takes the whole
  top-level block too, for the same reason. Not yet ruled on: it is with the batch's Chief of Staff.
- An image inside another block of raw HTML (`<p align="center">` around `<img>`) shows a badge and
  no highlight.
- A comment that starts at the first character of a footnote also highlights what the preview shows
  between the text before it and the footnotes.
- An image selected alone shows no Comment button: select some text with it.
- After a line that ends in a literal backslash (for example in a `{list-table}` row), a comment that
  starts on the next line also highlights that backslash.
- **UNVERIFIED:** no real VS Code test selects text in a table cell, a list item or a note and saves
  a comment on it. The Node and Chromium page tests prove how those markers are written; the real VS
  Code and visual tests only show a thread already in a cell.

<details>
<summary>Details</summary>

## Changes

- `src/core/comments/inFile*.ts`: format, parsing with states and orphan reasons, escaping, limits,
  selection-to-source mapping, marker placement, edit plans, move of comments-file threads.
- `src/core/render/commentMarkers.ts`: markers render as empty hidden elements; a thread block
  renders nothing.
- `src/session/features/comments.ts`, `documentComments.ts`: threads read from the document on
  every change, merged with read-only comments-file threads; actions edit the buffer only. Saving a
  document no longer writes the comments file.
- `src/page/`: highlight between the markers, orphan reasons, Comment button rules, comments on text
  in a table cell, new Thread action; content updates keep unchanged blocks; width verdicts are
  cached (`widthVerdicts.ts`).
- `src/core/render/mystNormalize.ts` marks the titles Studio adds to notes and alerts;
  `src/core/mapping/rawCopyAlignment.ts` also aligns table rows without leading pipes;
  `package.json` and the lock declare `markdown-it`.
- `src/core/mapping/rawCopyKinds.ts`: an abbreviation is one piece, so a selection that ends in an
  `{abbr}` role maps to the whole role, in "Copy as Markdown" too. That mapping also reads an image
  and its address once for both, with nested brackets, parentheses in the address and `>` in an
  `<img>` attribute, and it now aligns tables in a quote or without outer pipes, footnote
  definitions, and wrapped image labels, titles and `<img>` tags, in "Copy as Markdown" too.
- User documentation, README, writing skill, glossary, `preview.showComments` description,
  CHANGELOG.
- `package-lock.json`: `dompurify` 3.4.17 to 3.5.0, the lowest version clear of both advisories; no
  other package moves.

## Human decisions

- Existing `.comments.json` threads are read-only: no migration command.
- One format; old `<!-- THREAD` comments are still read.
- `preview.showComments` turns the whole feature on or off, on by default; no more JSON storage.
- Code blocks, diagrams, figures and math are anchored around the whole block; text in a table cell,
  a list item or a note takes markers around exactly the selection, with the thread block after the
  enclosing top-level block.
- A comment is written like any edit, and saved by you or autosave.
- The first action on a comments-file thread moves it into the Markdown and removes it from the
  JSON file.
- The tag is the `COMMENT` form: start marker, end marker, thread block.
- The four approved requirement changes listed above.

## Impacts

- New threads appear as hidden comments in the Markdown source and in Git diffs; a renderer that
  escapes raw HTML shows them as text.
- Commenting makes the document dirty; no `.comments.json` is created.
- Live updates of the preview redraw less on large documents.
- Screenshots: added after verification.

## Test plan

- [ ] New or changed tests (they fail on the previous code)
- [ ] Requirements: SwRS updated or added, markers in code and tests, `just requirements-update`
- [ ] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [ ] Local gates before commit: `just check` (15 steps), `just ci-static`, the Chromium page tests
      of the changed behaviour and of the diagrams, `just package`
- [ ] Review
- [ ] Verified
- [ ] CI green

Requirements added or changed, with their source and test files. Stakeholder requirements
`StRS-MDOKFSTUDIO-REVIEW-001`, `-003`, `-008`, `-012` and `-015` are covered through the software
requirements below (`SwRS-MDOKFSTUDIO-<id>`). Files this change touches are named; the others are
counted.

| Requirement | Source | Tests |
| --- | --- | --- |
| BLOCK-273 | `rawCopyAlignment.ts` | `rawCopy.test.ts` |
| BLOCK-266 | `blankRuns.ts`, `editModeStyles.ts`, `mystRenderer.ts` (+10 unchanged) | `blankRuns.test.ts`, `pageToHost.test.ts` (+10 unchanged) |
| LAYOUT-007 | `contentLayoutStyles.ts` | `previewStylesGutter.test.ts`, `firstBlockInChromium.test.ts` (+1) |
| LAYOUT-023 | `widthMode.ts`, `widthVerdicts.ts` (+1) | `previewStylesGutter.test.ts`, `widthVerdictsInChromium.test.ts` (+9) |
| LIFE-069 | `contentMorph.ts`, `rendering.ts` (+5) | `contentPatchInChromium.test.ts`, `contentMorph.test.ts` (+6) |
| PALETTE-114 | `blockSourceEditor.ts`, `commentCompose.ts`, `editPalette.ts`, `inlineEditActions.ts` | `commentThreadActionInChromium.test.ts`, `editActions.test.ts`, `threadWholeBlock.test.ts` |
| REVIEW-001 | `commentModel.ts`, `commentThreadData.ts` | `commentModel.holes.test.ts`, `reviewComments.test.ts`, `commentThreads.test.ts` (+1) |
| REVIEW-004 | `commentModel.ts`, `comments.ts` (+1) | `commentEditing.test.ts`, `commentModel.holes.test.ts`, `commentWrite.test.ts`, `reviewComments.test.ts`, `documentComments.requirements.test.ts` (+1) |
| REVIEW-012 | `comments.ts`, `rendering.ts` | `coreReq.requirements.test.ts`, `commentAnchors.test.ts`, `commentWrite.test.ts`, `reviewComments.test.ts`, `documentComments.requirements.test.ts`, `reviewReqComments.requirements.test.ts` |
| REVIEW-028 | `commentPlacements.ts` (+1) | `previewStylesGutter.test.ts`, `commentDocumentThreads.test.ts`, `commentThreads.test.ts` (+1) |
| REVIEW-038 | `commentCompose.ts` (+1) | `commentCompose.test.ts` (+2) |
| REVIEW-049 | `commentCompose.ts` | `commentInContainerInChromium.test.ts`, `commentCompose.test.ts` |
| REVIEW-054 | `inFilePlacement.ts`, `pageToHost.ts`, `comments.ts` (+2) | `commentEditing.test.ts`, `pageToHost.test.ts`, `commentWrite.test.ts`, `documentComments.requirements.test.ts`, `reviewReqComments.requirements.test.ts` (+3) |
| REVIEW-074 | `commentModel.ts`, `pageToHost.ts`, `comments.ts` | `commentEditing.test.ts`, `pageToHost.test.ts`, `commentWrite.test.ts`, `documentComments.requirements.test.ts` |
| REVIEW-094 | `comments.ts` (+1) | `commentAnchors.test.ts`, `reviewReqComments.requirements.test.ts` (+1) |
| REVIEW-100, -107 | scope narrowed to comments-file threads, files unchanged | unchanged |
| REVIEW-119 | `comments.ts` | `commentAnchors.test.ts`, `documentComments.requirements.test.ts`, `reviewReqComments.requirements.test.ts` |
| REVIEW-133 | `commentMarkers.ts`, `mystGridToctree.ts` | `commentMarkers.test.ts` (+1) |
| REVIEW-152 | `settingsRegistry.ts`, `hostHandlers.ts`, `commentThreads.ts` (+4) | `previewStylesGutter.test.ts`, `commentThreads.test.ts`, `reviewReqIncoming.requirements.test.ts`, `scenarioDefinitions2.ts` (+6) |
| REVIEW-186 | `inlineThread.ts`, `pageToHost.ts`, `sourceEdits.ts` | `pageToHost.test.ts`, `reviewReqThreads.requirements.test.ts` (+4) |
| REVIEW-192 | `inlineThread.ts`, `pageToHost.ts` | `pageToHost.test.ts` (+3) |
| REVIEW-219 | `comments.ts` | `tableCommentUndo.ts`, `reviewReqComments.requirements.test.ts` |
| REVIEW-223 | `contentLayoutStyles.ts`, `contentMorph.ts`, `widthVerdicts.ts` | `previewStylesRestyle.test.ts`, `commentRestyle.test.ts`, `contentPatchInChromium.test.ts`, `widthVerdictsInChromium.test.ts` |
| REVIEW-225 (new) | `inFileFormat.ts`, `inFileSource.ts`, `inFileThreads.ts` | `inFileThreads.test.ts`, `editActions.test.ts` |
| REVIEW-226 (new) | `inFilePlacement.ts`, `inFileThreads.ts`, `contentLayoutStyles.ts`, `commentMarkers.ts`, `mystNormalize.ts`, `commentPlan.ts`, `firstBlockMark.ts` | `inFilePlacement.test.ts`, `commentMarkers.test.ts`, `commentInContainerInChromium.test.ts`, `firstBlockInChromium.test.ts`, `commentCompose.test.ts`, `commentDocumentThreads.test.ts`, `firstBlockMark.test.ts`, `markdownTable.test.ts` |
| REVIEW-227 (new) | `inFileThreads.ts`, `commentPlacements.ts`, `commentPlan.ts`, `documentComments.ts` | `inFileThreads.test.ts`, `tableCommentUndo.ts`, `commentDocumentThreads.test.ts`, `documentComments.requirements.test.ts`, `scenarioDefinitions2.ts` |
| REVIEW-228 (new) | `inFileThreads.ts`, `documentComments.ts` | `inFileThreads.test.ts`, `commentWrite.test.ts`, `reviewComments.test.ts`, `documentComments.requirements.test.ts` |
| REVIEW-229 (new) | `inFileMove.ts`, `comments.ts` | `inFilePlacement.test.ts`, `commentWrite.test.ts`, `documentComments.requirements.test.ts` |
| REVIEW-230 (new) | `settingsRegistry.ts`, `hostHandlers.ts`, `commentCompose.ts`, `editActions.ts`, `comments.ts`, `sourceEdits.ts` | `reviewComments.test.ts`, `commentCompose.test.ts`, `editActions.test.ts`, `documentComments.requirements.test.ts` |
| TRUST-005 | `sourceEdits.ts`, `pageMessages.ts` (+5) | `commentWrite.test.ts`, `reviewReqComments.requirements.test.ts`, `reviewReqThreads.requirements.test.ts` (+14) |

## Internal references

CR-543 comments-in-file.

</details>
