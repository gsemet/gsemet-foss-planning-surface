# Comment on a title: start marker after the # marks, old ones repaired

issue: https://github.com/gsemet/markdown-okf-schema-studio/issues/636

Short name: `comment-title-marker`.

## Goal

When a reviewer comments a heading in the preview, the thread's start marker is written inside the
heading, right after its `#` marks, and the line before the heading is left untouched:

```markdown
...scanner output.

## <!-- COMMENT:t_x:start -->References for implementation and review<!-- COMMENT:t_x:end -->
```

Today (issue 636) the start marker lands at the end of the previous text line, outside the heading:

```markdown
...scanner output.<!-- COMMENT:t_x:start -->

## References for implementation and review<!-- COMMENT:t_x:end -->
```

The selection decides where the markers go (answer Q1): only a selection that starts at the first
character of a heading's text puts the start marker after the `#` marks; a selection that starts
earlier (in the paragraph before) keeps its start there, a selection that starts in the middle of the
heading keeps its start at that character, as today.

Documents already written with the old placement are repaired when they are saved (answer Q2): only
the misplaced start marker moves, nothing else in the file changes, and the thread stays attached.

## Why it happens (for the coder)

`src/core/comments/inFilePlacement.ts`, `inlinePlaces()`: a start whose text before it on its line
matches `LINE_LEAD` is treated as "the beginning of a line's content, where `<!--` would open an
HTML block", and its places are the end of the previous text line (`previousText()` +
`textEnd()`), or the end of the line before an enclosing container (`openingAt()` loop). `LINE_LEAD`
includes the ATX heading marks (`#{1,6}(?=[ \t])`), so a start at the first character of a heading's
text gets those places. But the content of an ATX heading is inline: `## <!-- … -->Title` is an
inline HTML comment there, never an HTML block, in Studio and in a plain CommonMark reader.

## What changes

### 1. Placement of a new thread (`src/core/comments/inFilePlacement.ts`)

- In `inlinePlaces()`, for `side === "start"`, when the line is an ATX heading (`line.kind === "atx"`
  in the `RawScan` of `src/core/mapping/rawCopyScan.ts`) and the start offset is the first character
  of the heading's text (the offset the scan gives as the heading's text start, after the `#` marks
  and the spaces or tabs after them), the only inline place is the offset itself
  (`{ kind: "inline", offset }`). The end of the previous text line and the end of the line before an
  enclosing container are never offered for such a start.
- This holds for an ATX heading at top level and for one inside a quote, a list item, an admonition
  or another directive (`> ## Title`, `- ## Title`, `:::{note}` then `## Title`), and for a heading
  that is the first line of the document (`# Title` at line 1, which today takes a block marker on a
  line of its own before it).
- The rest of `planNewThread()` is unchanged: the attempt with the inline start after the `#` marks is
  checked like every attempt (plain reader page, thread read back, Studio page with heading IDs
  equal). Where it does not keep the page, the start widens to the block marker before the heading's
  top-level block, as for any other start that has no inline place; never to the previous line.
- The module's header comment and the comment of `LINE_LEAD` / `inlinePlaces()` say that a start at
  the first character of an ATX heading's text stays after its `#` marks.
- Setext headings (`Title` over `=====`), list items, table rows and admonition first lines keep
  today's rule (see "Out of scope").

### 2. Repair of the old placement on save

A new pure module in `src/core/comments/` (for example `inFileRepair.ts`, name free) exports a
function that takes a document's source and returns the `TextEdit`s (`src/core/edits/textEdit.ts`)
that move every misplaced start marker, or none.

A start marker `<!-- COMMENT:<id>:start -->` (any form `inFileFormat.ts` reads as a start marker) of a
thread that `readThreadSource()` reads is **misplaced** when all of these hold:

| Condition | Detail |
| --- | --- |
| It ends a text line | After it on its line there are only spaces, tabs and at most one backslash (the old planner wrote it before trailing spaces and a trailing backslash, `textEnd()`) |
| An ATX heading follows with nothing shown in between | Between that line and the next ATX heading line there are only lines the scan reads as blank (a quote's `>` alone included) and the opening lines of the containers that hold the heading (a fence or directive line, its option lines, an alert title line), which is what the old `openingAt()` loop skipped |
| The heading is where the passage begins | The same thread's end marker is after the first character of that heading's text, and no other marker of that thread is between them |

The repair, for each misplaced start marker:

- deletes exactly the characters of that marker comment from its line, nothing else (the spaces,
  tabs or backslash after it stay, so the line becomes byte for byte what it was before the thread);
- inserts the same marker text, unchanged, at the first character of the heading's text (after the
  `#` marks and the spaces or tabs after them);
- changes nothing else: no other marker, no thread block, no blank line, no line ending (CRLF kept),
  no other thread. The thread keeps its id, its block and its comments, so it stays attached to the
  heading, its highlight now covering the heading text alone.

A start marker in any other place is left as written, even if it is not where the planner would put
it today.

**When: on save, never on open.** Repairing on open would make the document dirty as soon as it is
opened (answer Q2 asks the specification to choose and names that cost). The repair joins the save:

- The host's will-save hook (`vscode.workspace.onWillSaveTextDocument`, in
  `src/host-vscode/activation.ts` next to the existing `onDidSaveTextDocument` registration) asks the
  session for the edits of the saved document and hands them to `event.waitUntil(...)`, so they are
  applied before the file is written: the saved file holds the repaired markers and the editor is not
  left dirty. The edit is one entry of the document's undo history.
- Only the host layer imports `vscode` (constitution, section 2): the session side is a new event of
  `src/session/hostEvents.ts` (next to `onDocumentSaved()`) that returns the edits, calling the core
  module; any port type it needs goes in `src/host-api/`, and `src/host-memory/` gets the same hook so
  session tests can drive a save.
- It applies to every save of a Markdown document (the `markdown` language): Ctrl+S, Save All,
  auto-save, and Studio's save command (`runSaveCommand()` in `src/session/previewManager.ts`), with
  or without an open preview.
- A document with no `COMMENT:` text, or with no misplaced start marker, gets no edit and no
  measurable delay: the function reads the source only (no render), and returns at once when the
  source holds no start marker.
- **Settings and trust (answer Q3):** the repair follows the rules of every other comment write.
  With `preview.showComments` off it writes nothing (the session reads the setting with
  `readPreviewConfiguration(host.settings.section(PREVIEW_CONFIGURATION_SECTION)).showComments`, from
  `src/core/configuration/previewConfiguration.ts`, since no preview may be open; the save goes on
  unchanged; whether a message is shown is open question 1). In Restricted Mode (an untrusted workspace) the repair runs, as thread writes do
  (`SwRS-MDOKFSTUDIO-TRUST-090`): the will-save path adds no trust check.

### 3. Requirements (`requirements/`, okfreq)

- `SwRS-MDOKFSTUDIO-REVIEW-226` (A new thread is written around its passage without changing the
  rendered page): scenario S1 gets a row: a passage that starts at the first character of a heading's
  text (the whole heading selected included, at top level, in a quote, a list item or an admonition,
  and the first line of the document) has its start marker right after the `#` marks and the space,
  and the line before the heading is unchanged. The row of S1 "A passage that starts at the first
  character of a list item, a table row or the first line of an admonition or alert" and the last row
  of S2 ("No marker is written … before the content of a line that starts a block") say that an ATX
  heading is the exception.
- A new SwRS in the `review-annotations` scope, created with `okfreq new` (id never hand-allocated),
  for the repair on save: the conditions of a misplaced start marker, the single move, nothing else
  changed, the thread still attached, on save only, no edit when nothing is misplaced, nothing
  written with `preview.showComments` off, the repair applied in Restricted Mode. It derives from
  `StRS-MDOKFSTUDIO-REVIEW-015` (a writer keeps a discussion in the Markdown source) and relates to
  `SwRS-MDOKFSTUDIO-REVIEW-225` (written form) and `SwRS-MDOKFSTUDIO-REVIEW-226`.
- `@implements_req` markers on the changed `inlinePlaces()` path (226), on the repair module, the
  session event and the host will-save registration (new SwRS); `@tests_req` on the tests below.
- `just requirements-update`, and a dated entry in `requirements/tiers/log.md`.

### 4. Writing skill

No rendered syntax changes: `skills/writing-for-markdown-okf-schema-studio/` is not touched.

## Decisions from the grill

- **Q1, where the markers go:** the user's selection decides; when the whole heading line is selected
  the start marker goes right after the `#` marks (`## <!-- start -->Title<!-- end -->`), never on the
  previous line. → section 1.
- **Q2, documents with the old placement:** B, repaired on open or save; this specification chooses
  **save**, because open would dirty the document. Only the misplaced marker moves, nothing else in
  the file changes, the thread stays attached. → section 2.
- **Q3, repair vs settings and trust:** the repair on save follows the rules of every other comment
  write: nothing written with `preview.showComments` off, allowed in Restricted Mode. See section 2,
  "Settings and trust".
- **Q4, setext headings:** headings underlined with `===` or `---` stay out of the fix and of the
  repair. See "Out of scope".
- Destination: next batch (3-ready).

## Out of scope

- Setext headings (`Title` then `===` or `---`): a start at their first character keeps today's
  rule (a marker at the start of that line would open an HTML block). Not repaired either
  (answer Q4).
- List items, table rows, admonition and alert first lines: unchanged.
- Repair of any other old placement than a start marker before an ATX heading; repair on open; a
  command to repair a whole folder.
- The highlight not shown on headings with a number or a bold lead (`missing-highlight`, another CR).
- Threads of a comments file (`.comments.json`): they hold no markers.

## Evidence

Every check reads the shipped code at the head under test.

1. **Placement, unit** (`test/core/comments/inFilePlacement.test.ts`, `@tests_req
   SwRS-MDOKFSTUDIO-REVIEW-226#S1` and `#S4`), through the file's `place()` and `assertUnchanged()`
   helpers (Studio page with heading IDs, plain reader page and text unchanged, thread read back).
   Each row fails on the code before the change (constitution, section 3):
   - the issue's case: `"...scanner output.\n\n## References for implementation and review\n\nText.\n"`
     with the whole heading selected gives `"...scanner output.\n\n## ${S}References for
     implementation and review${E}\n"`, and the paragraph line is byte for byte unchanged;
   - a heading right after a paragraph line with no blank line;
   - `# Title` on line 1 (no marker line before it);
   - a heading in a quote (`> ## Title`), in a list item (`- ## Title`), as the first line of a
     `:::{note}`;
   - `### Title` with only the first word selected (start after the marks, end after the word);
   - a selection starting in the paragraph before and ending in the heading keeps its start in the
     paragraph (the selection decides);
   - the existing row `## The ${S}release${E} plan` still holds.
2. **Repair, unit** (a new test file under `test/core/comments/`, `@tests_req <new SwRS>`): sources
   written with the old placement, built as the old planner wrote them (the issue's text, no blank
   line, the line ending in spaces or a backslash, a heading inside a note after its fence line, CRLF
   line endings), each repaired to the new placement with `applyTextEdits()`; the result equals the
   source the fixed planner writes for the same selection, the only difference with the input is the
   marker's move, `readThreadSource()` reads the same thread ids, comments and resolved state before
   and after. No edit for: a correctly placed start marker, a start marker before a paragraph, a list
   item or a setext heading, a start marker followed by shown text before the heading, a source with
   no marker. A prepared text is used here only because the shipped planner can no longer write the
   old placement.
3. **Save, integration in a real VS Code window** (`test/integration/commentWrite.test.ts` or a new
   file of the `review-annotations` group in `test/shared/e2eGroups.ts`): a document with an old
   misplaced marker, edited (dirty) then saved with `workbench.action.files.save`: the file on disk
   holds the repaired marker, the editor is not dirty after the save, one Undo brings the old marker
   back. A document with no misplaced marker saves byte for byte as typed.
4. **Session**, with `src/host-memory/`: a save through the memory host applies the repair edits;
   no edit for a document without `COMMENT:`; no edit with `preview.showComments` set to `false`
   (the misplaced marker stays, the save goes on); the edits applied with the workspace untrusted
   (Restricted Mode).
5. **Real comment in a real window** (`test/page/commentInContainerInChromium.test.ts` or the
   integration test above): commenting a whole heading from the preview writes the start marker after
   the `#` marks and highlights the heading text.
6. `just check`, `just requirements-lint`, `just requirements-update`, `just preflight`.

## Questions for the Chief of Staff

1. **Message when the repair is refused with comments off.** Q3 says the repair is refused with
   `preview.showComments` off, like any comment write, and those show `COMMENTS_OFF` ("Review
   comments are turned off (preview.showComments)."). On a save, the user did not ask for a comment
   write. Proposed: no message, the save goes on silently with the marker left as is. Or show the
   `COMMENTS_OFF` message (once per document, or at each save of a document with a misplaced marker)?
