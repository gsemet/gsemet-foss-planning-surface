# Review comment threads stored in the Markdown file
issue: https://github.com/gsemet/markdown-okf-schema-studio/issues/604

Short name: `comments-in-file`. Repository: `markdown-okf-schema-studio`, base `origin/main`.

## Goal

Today a review thread started from a selection in the preview is stored in `<name>.comments.json`
next to the document, anchored by line numbers, a quote and its context. When a plain editor or an
agent rewrites the document, the Markdown and that file drift apart, repeated text makes a quote
ambiguous, and an agent cannot work with the threads without special tools.

After this change the Markdown file is the only place a new thread is stored. Two hidden HTML-comment
markers with the same thread ID delimit the commented passage, and a hidden HTML comment below the
passage holds the thread, its resolved state and its messages. A Markdown renderer that passes
HTML comments through or drops them (GitHub, a CommonMark renderer with raw HTML on) shows none of
it; one that escapes raw HTML shows the comments as text. In the preview, commenting works as before: select,
Comment, reply, resolve, reopen, delete. A thread stays on its passage whatever editor moves or
rewrites the text, as long as its two markers and its thread block are kept.

## Decisions of the grill (02-answers.md)

Every answer, as it binds this change:

1. Q1, existing `.comments.json`: read-only. No migration command; their threads stay displayed.
   This replaces the issue's migration bullet.
2. Q2: one format. The new `COMMENT` format replaces both the JSON range threads and what
   `<!-- THREAD` does today; existing `<!-- THREAD` comments are still read.
3. Q3: the setting turns the whole feature on or off, on by default. No more JSON storage.
4. Q4: code blocks, diagrams and tables are anchored with markers around the whole block, for now.
   Comments on a part of a diagram, an image or code are a separate backlog item
   (`comments-on-a-part-of-a-diagram-an-image`), out of scope here.
5. Q5: a comment is written like any Studio edit: into the open document, saved by the user or by
   autosave. The Studio does not save the file.
6. Q6: the first action on a thread read from a `.comments.json` file moves that thread into the
   Markdown.
7. Q7: the tag is the issue's `COMMENT` form: a start marker, an end marker and a thread block.
8. Q8: the setting is the existing `markdownOkfSchemaStudio.preview.showComments`. Off blocks the
   display and the creation; the document is left untouched.
9. Q9: a thread moved into the Markdown is removed from the JSON file; it then lives only in the
   Markdown.
10. Grilled enough, destination batch-11.
11. No further question to the owner on the grill; a gap is ruled by the Chief of Staff.

Rulings of the Chief of Staff on this specification's gaps (answers 12 to 20):

12. B: the Thread button and `/thread` put block markers around the block after which the thread is
    inserted, the thread block below.
13. C: existing `<!-- THREAD` comments keep Reply and Delete thread in the old format; no conversion.
14. D: the first Reply, Resolve or Reopen on an orphaned JSON thread appends its thread block at the end of
    the document without markers (orphaned, "both markers are missing") and removes it from the
    JSON file; nothing is guessed.
15. E: a JSON file whose last thread leaves is kept, with an empty list.
16. F: a JSON file is still moved and renamed with its document, as today (`REVIEW-125`).
17. G: a selection boundary that cannot take an inline marker widens the range to the whole
    top-level block.
18. H: the Comment button stays absent over code, diagrams and math; only tables, commentable
    today, become whole-block ranges.
19. I: the format details below (` resolved` word, entity escaping, ID form, ISO UTC dates) are
    confirmed.
20. J: Undo after a JSON thread was moved removes it from the document while its JSON entry is gone
    (Redo brings it back); accepted.

Rulings of the Chief of Staff on the spec-critic's points (answers 22 to 25): with the setting off,
ordinary HTML comments keep their gray chips hidden as today (22); a comment is still refused on
an untitled (never saved) document, as today (26, replacing 23); an external save while a comment is unsaved is proved
in real VS Code (24); this stays one CR (25).

The owner's agreement on the approved requirements (answer 21, 2026-12-03): asked "#604:
approuvez-vous la modification des 4 exigences REVIEW-001, -003, -012 et -015 telle que décrite dans
le tableau ci-dessus?" over the before/after lines of "Requirements" below, the owner answered
"Oui, j'approuve".

The rest of the issue's expected behaviour stands: orphaned threads with a reason and never
re-attached silently; message text that can neither close the thread block nor render as HTML;
edits of only the relevant source ranges that never overwrite a concurrent external save.

## The format

```markdown
Select a sentence, then click **Comment**. <!-- COMMENT:t_1a2b3c4d:start -->This passage is under
review.<!-- COMMENT:t_1a2b3c4d:end --> The next sentence.

<!-- COMMENT:t_1a2b3c4d:thread
<comment id="c_5e6f7a8b" name="Ada" date="2026-12-03T13:00:00.000Z">
Can we clarify this passage?
</comment>
<comment id="c_9c0d1e2f" name="Bob" date="2026-12-03T13:05:00.000Z">
Done, see the new wording.
</comment>
-->
```

- **Thread ID** and **comment ID**: the IDs `newId("t_")` and `newId("c_")` of
  `src/core/comments/commentStore.ts` make today (`t_` or `c_` and 8 hex characters). The parser
  accepts `[A-Za-z0-9_-]{1,64}`, so IDs of moved JSON threads (any non-empty string up to that
  form) are kept; a JSON ID outside that form gets a new ID when it is moved.
- **Start marker** `<!-- COMMENT:<thread-id>:start -->` and **end marker**
  `<!-- COMMENT:<thread-id>:end -->`, each one HTML comment, either inside a line (inline marker) or
  alone on its line between two top-level blocks (block marker).
- **Thread block**: one top-level HTML comment. First line `<!-- COMMENT:<thread-id>:thread`,
  followed by the word ` resolved` when the thread is resolved. Then one `<comment …>` element per
  message, in order, each with the attributes `id`, `name` and `date` (ISO 8601 in UTC, as
  `Date.toISOString()` writes it, like `createdAt` today), its body on the lines between the opening
  and the closing `</comment>`, verbatim. The last line is `-->` alone.
- **Escaping**: in a body, `&`, `<` and `>` are written `&amp;`, `&lt;` and `&gt;` and read back,
  so a body can contain neither `-->` nor `</comment>` and never becomes HTML. An attribute value
  also escapes `"` as `&quot;`. A name is one line without control characters, and `Anonymous`
  when empty (as `cleanThreadAuthor` of `src/core/comments/inlineThread.ts` does).
- **Limits**: those of `src/core/comments/commentModel.ts`: at most `MAX_THREADS` (1000) threads
  per document, `MAX_COMMENTS_PER_THREAD` (200) messages per thread, `MAX_BODY_LENGTH` (10 000)
  characters per body.
- **Reading** is tolerant of CRLF and trailing spaces. Only HTML comments the Markdown parser sees as
  HTML count: the same text inside a fenced or indented code block, an inline code span, a math block
  or the front matter is text, never a marker or a thread. The documentation and the writing skill
  show the format in code blocks; those examples must never become threads.

### Where the markers go

The rule they all serve: the rendered page of the document with the markers and the thread block is
the page without them, except for the hidden elements of the markers. Heading IDs, list tightness,
tables and emphasis do not change.

- An inline marker goes at the source offset of the first selected character (start) and right after
  the last selected character (end).
- A marker never goes where it would be text or change the render: inside an inline code span, a
  link destination or title, a role or directive syntax, inline math, an HTML tag, the front matter;
  nor at the start of a line's content (after its indentation and its `>` or list markers), because
  CommonMark reads a line that starts with `<!--` as an HTML block and the passage would stop
  rendering. A start that falls at the start of a later line of the same paragraph goes at the end
  of the line before it (the soft line break joins the range).
- Where a boundary cannot take an inline marker, the range widens to the whole top-level block that
  holds that boundary: block markers on their own lines before and after that block. This is how a
  table, a fenced code block, a diagram or a math block is anchored (answer 4), and so is any other
  boundary that cannot take an inline marker (answer 17).
- The thread block goes after the top-level block that holds the end marker (after the whole list,
  quote, table or directive, so a list item's tightness never changes), after the thread blocks that
  already follow that block, with one blank line before and after it.

### States of a thread

The host reads the open buffer of the document (else the file, as `currentDocumentText` of
`src/session/features/comments.ts` does) and gives each thread block one state:

- **anchored**: exactly one start and one end marker with its ID, the start before the end;
- **orphaned**, with its reason shown in its entry of the Orphaned comments box:
  "the start marker is missing", "the end marker is missing", "both markers are missing",
  "a marker appears more than once", "the end marker comes before the start marker",
  "another thread block uses this ID" (every block with that ID is orphaned),
  "the thread block is not valid" (a header, an attribute, a date or a body the parser cannot read:
  the messages it can read are shown).

An orphaned thread is never attached elsewhere and never removed by the Studio. Markers whose thread
block is missing are ignored and stay hidden. A thread block that is not valid is never rewritten:
Reply, Resolve, Reopen and Delete are refused for it, with "Fix the thread block in the Markdown
source first." (the rule of today's `REVIEW-004`: what cannot be read is never overwritten).

## What changes, area by area

### Core: the format (`src/core/comments/`)

- A new pure module (for example `src/core/comments/inFileThreads.ts`, no `vscode`, no DOM) that
  parses a document into its threads with their states and source ranges, and plans the text edits
  of each action as `TextEdit`s (`src/core/edits/textEdit.ts`):
  - create: the two markers and the thread block, in one edit list;
  - reply: one `<comment>` element inserted before the closing `-->` of the thread block;
  - resolve and reopen: the header line of the thread block only;
  - delete: the thread block (whole lines, one surrounding blank line as `threadDeleteRange` does)
    and the two markers (the marker text only; a block marker takes its line).
  Every other byte of the document stays as it was; the document's line ending is kept.
- Mapping the selection to source offsets reuses the rendered-text-to-source mapping of
  `src/core/edits/findReplace.ts` (the page names the block lines, the selected text and which
  occurrence it is, as the find bar does), extended to give the start and end offsets of a
  selection over one or several blocks.
- `commentModel.ts`, `commentStore.ts` and `anchoring.ts` stay for the read-only JSON threads.
  Anchor persistence on save (`persistAnchors`) stops: the JSON file is no longer written for that.

### Render (`src/core/render/commentMarkers.ts`)

- A `COMMENT` marker becomes an empty hidden element (`span` inline, `div` as a block) carrying the
  thread ID as data (`data-okf-comment-start` / `data-okf-comment-end`), never a gray chip, whatever
  `preview.showComments` says. A thread block renders nothing visible (no chip). Neither is offered
  as a block of its own in edit mode (`isCommentHtml`).
- `<!-- THREAD` comments render as today (`threadNode`, `REVIEW-167`).

### Host (`src/session/features/`)

- `comments.ts`: the controller reads the threads from the document text on every change of the
  document (the existing debounced `schedule` and `shiftForEdits` path), merges the read-only JSON
  threads, and posts `previewComments` as today, each thread flagged with its source (`document` or
  `json`) and, when orphaned, its reason. A JSON thread whose ID is also in the document is not
  shown (the document wins). The sidecar watch stays, for the JSON threads only.
- Create, reply, resolve, reopen and delete of a document thread apply their edits to the open
  document through the same path as `handleThreadChange` of `src/session/features/sourceEdits.ts`:
  one undo step; refused while a Markdown edit is open ("Save or cancel the open Markdown edit
  before changing a thread."); refused when the document changed between the plan and the apply
  ("The document changed meanwhile. Try again."); refused on a file VS Code holds read-only with
  `READ_ONLY_FILE` of `src/core/edits/readOnlyReasons.ts`; refused on an untitled (never saved)
  document with today's text "save the document first.", keeping today's `file:` checks of `post`
  and `writeComment` (answer 26). They work in Restricted Mode and for a file outside the
  workspace. The Studio writes only through the
  editor buffer, never the file on disk, so a concurrent external save is never overwritten. The
  assumption this rests on, proved in real VS Code (answer 24): when the file changes on disk while
  the buffer holds an unsaved comment, VS Code neither reloads over the buffer nor saves over the
  file silently; a save (manual or autosave) reports the conflict and leaves the disk text as the
  other writer left it until the user chooses. When the buffer is clean, VS Code reloads the new
  text and the comment applies to it. The document is left unsaved
  (answer 5). The outcome goes back to the page with `previewCommentResult` as today, so typed text
  is kept until the host accepts it (`REVIEW-044`, `REVIEW-086`).
- The author is resolved as today (`resolveAuthor`: `comments.authorName`, Git `user.name`, system
  user name).
- `preview.showComments` off (answer 8): the gray chips of ordinary HTML comments stay hidden as
  today, along with every review thread (answer 22); the host posts no thread and refuses
  `previewCommentCreate`, `previewCommentReply`, `previewCommentResolve`, `previewCommentDelete`,
  `previewThreadReply` and `previewThreadDelete` with "Review comments are turned off
  (preview.showComments)."; the document and the JSON file are never touched.

### The read-only `.comments.json` threads (answers 1, 6, 9)

- Read, validated and shown as today (`REVIEW-001`, `REVIEW-004`, `REVIEW-012`): highlighted by their
  quote, orphaned when the quote is not found, one warning for a file that is not valid. A comments
  file is never created.
- Reply, Resolve or Reopen on a JSON thread moves it: the host places its markers at the passage its
  anchor finds (`reanchorThreads`, then the source mapping above), writes its thread block with all
  its messages (IDs, authors, dates, bodies, resolved state) plus the action's effect, as one edit
  of the document; only once VS Code applied that edit, the host removes the thread from the JSON
  file through the per-file queue of `createCommentStore` (read latest, change, write atomically).
  When that removal fails, the thread is in both places and the document copy is shown; a warning
  says the JSON entry is left.
- Delete on a JSON thread removes it from the JSON file only, after the confirmation in the popover.
- Reply, Resolve or Reopen on an orphaned JSON thread (its quote is not found) appends its thread block at
  the end of the document without markers, so it stays orphaned with "both markers are missing",
  then removes it from the JSON file (answer 14).
- A JSON file whose last thread leaves is kept, with an empty list (answer 15).
- A renamed or moved document still takes its JSON file along, as today (`REVIEW-125`, answer 16).
- Undo of the document edit that moved a JSON thread removes the thread from the document while its
  JSON entry is already gone; Redo brings it back (answer 20). The user documentation says so.

### Page (`src/page/modules/`)

- `commentCompose.ts`: the create message carries what the host needs to map the selection to the
  source (block lines, selected text, occurrence), on top of today's anchor (`REVIEW-049`,
  `REVIEW-069`, and its validation in `src/core/protocol/pageToHost.ts`). A selection inside a table
  is offered and anchored around the whole table. Over code, diagrams, math, the properties table
  and open editors, the Comment button stays absent as today (answer 18). With
  `preview.showComments` off, neither the Comment button nor Cmd+Alt+M (Ctrl+Alt+M) offers a
  comment.
- `commentPlan.ts` and `commentPlacements.ts`: a document thread is highlighted on the text between
  its rendered start and end elements, never by a quote search, so the same sentence written twice
  is highlighted where its markers are. A range around a code block, a diagram or a math block shows
  the block's badge, as today. Orphaned threads list their reason.
- `commentThreads.ts` and `commentThreadData.ts`: same popover and actions for both sources.
- The Thread button and `/thread` (`insertThread` in `src/page/modules/inlineEditActions.ts`,
  `editActions.ts`) insert a thread in the new format instead of `<!-- THREAD` (answer 2): block
  markers around the block after which it is inserted, the thread block below it (answer 12). Not
  offered with `preview.showComments` off.
- `<!-- THREAD` comments keep their chip, Reply and Delete thread in the old format, with no
  conversion (`src/page/modules/inlineThread.ts`, `planThreadReply` and `planThreadDelete`,
  answer 13).

### Settings

- `showComments` in `src/core/configuration/settingsRegistry.ts`: the description says it turns the
  whole review comment feature on or off (display and creation, the in-file threads and the JSON
  ones), default on. `package.json` is regenerated with `just generate-settings`.

### Requirements (`requirements/`)

Read `requirements/guidelines/requirements.guidelines.md` and `project.guidelines.md` ("During a
change") first.

- Approved StRS the change alters, owner `gaetan@xeberon.net`: `StRS-MDOKFSTUDIO-REVIEW-001`
  (threads in a file next to the document), `-003` (changes saved in the comments file, the file
  created when missing), `-012` (the setting hides chips; now also blocks creation), `-015` (the
  inline thread format). The owner's agreement the rule "Approved requirements" needs is recorded
  above (answer 21, "Oui, j'approuve", 2026-12-03). So the change sets `approved_by` to
  `gaetan@xeberon.net` and `approved_at` to the time of the change with its UTC offset, the PR body
  lists the four under "Approved requirements changed", and the agent that opens the PR requests
  the owner's review on it. What changes in each, in its normative statement, as approved:
  - `StRS-MDOKFSTUDIO-REVIEW-001`. Before: when a document has a review comments file next to it,
    the Studio highlights each thread's quoted text and lists a thread whose text cannot be found
    with confidence as orphaned, keeping it in the file. After: when a document holds review
    threads in its Markdown (or, read-only, in a comments file next to it), the Studio highlights
    each thread's marked passage and lists a thread whose markers are missing, duplicated or out of
    order as orphaned with its reason, keeping it in the document.
  - `StRS-MDOKFSTUDIO-REVIEW-003` (its "Reasons a change cannot be saved" list is kept whole: "a
    document that is not saved yet" stays, answer 26; "a damaged comments file" and "a comments file
    with unsaved changes in an editor" stay, for the JSON threads). Before: a comment, reply, resolve, reopen or delete is saved in
    the review comments file, which is created when missing. After: it is written into the open
    document (hidden markers and a hidden thread block) as one undo step, left for the user or
    autosave to save; no comments file is created, and a thread read from one moves into the
    document on its first action.
  - `StRS-MDOKFSTUDIO-REVIEW-012`. Before: the setting hides the gray comment chips and the review
    marks. After: the setting turns review threads off entirely: nothing shown, nothing created,
    the document and the comments file untouched. It still hides the gray chips of ordinary HTML
    comments as today; every other clause (the chips and their box, the TODO chips that always
    show, the TODO toggle, the Comments button) is unchanged (answer 22).
  - `StRS-MDOKFSTUDIO-REVIEW-015`. Before: the Thread action inserts an inline `<!-- THREAD`
    comment, shown as a chip with Reply and Delete. After: the Thread action inserts a thread in the
    `COMMENT` format around the block; existing `<!-- THREAD` comments are still shown, answered and
    deleted as today.
- `StRS-MDOKFSTUDIO-REVIEW-008` (proposed): threads follow edits through their markers; the
  re-anchoring and the rename of the comments file apply to the JSON threads only.
- SwRS to update, with their markers moved with the code: at least `REVIEW-001`, `-004`, `-012`,
  `-028`, `-038`, `-049`, `-054`, `-069` to `-074`, `-086`, `-094`, `-100`, `-101`, `-107`, `-119`,
  `-125`, `-133`, `-152`, `-167`, `-171`, `-186`, `-192`, `-219`, `-223`, `-224`; every SwRS whose
  `@implements_req` sits in a touched function is checked.
- New SwRS (`okfreq new … --lifecycle proposed`) for: the format and its escaping, the placement rule
  and its render invariance, the states and orphan reasons, the move of a JSON thread on its first
  action, the setting refusing creation.
- `just requirements-update`, and a dated entry in `requirements/tiers/log.md`.

### Documentation, skill, glossary, changelog

- `docs/user/review-comments.md`: rewritten around the in-file format (the example above, the
  states, the document left unsaved after a comment, the markers visible in a block editor's text,
  the read-only JSON threads and their move on the first action, the setting). The JSON example
  goes.
- `docs/user/editing.md` (the Thread button paragraph and the "Review comments" bullet),
  `docs/user/settings.md` (`preview.showComments`), `README.md` ("Review with comment threads").
- Writing skill `skills/writing-for-markdown-okf-schema-studio/` (constitution 6): the Review row of
  `SKILL.md` and an example in `references/examples.md` that the skill test renders (markers hidden,
  thread block not a chip).
- `.agents/glossary/common.md`: "Comment thread", "Orphaned thread", "Sidecar file" and
  "Re-anchoring" updated; new terms "Start marker", "End marker", "Thread block".
- `CHANGELOG.md` `## Unreleased`: one `feat` line ending with the CR reference
  (`CR-<number> comments-in-file`), the PR and `issue #604`. The PR's Issues References:
  `Closes #604`.

## Out of scope

- A migration command, and any automatic conversion of a JSON file (answer 1).
- Comments on a part of a code block, a diagram or an image (answer 4, separate item).
- Converting existing `<!-- THREAD` comments to the new format (answers 2 and 13).
- Offering comments over code, diagrams and math (answer 18).
- Other Studio actions that wrap lines in a comment (TODO toggle, Ctrl+/) over lines holding
  markers: unchanged; a thread they break shows as orphaned with its reason.
- Diagnostics in VS Code's Problems panel: the reason is shown in the Orphaned comments box.
- Merge conflicts in Git: one file makes them reviewable, it does not remove them.
- Backlog item `comment-failure-messages-and-lost-drafts` (P3) stays open. Its first point (raw
  error text and a full path when a comments file write fails) becomes obsolete for document
  threads, which write no file; it remains for the two JSON writes left (removing a moved thread,
  the rename move). Its second point (a typed draft lost when its thread vanishes or Comments is
  toggled off) overlaps: a thread vanishes too when its thread block is edited away; this change
  does not fix it.

## Evidence

Every check reads the shipped files at the head under test (the skill's `references/examples.md`,
`docs/user/review-comments.md`, `package.json`), never a copy. A prepared text is used only for a
broken input (a thread block that is not valid, duplicated or missing markers), named as such.

- **Format** (`test/core/comments/`, new test file next to `inlineThread.test.ts`): parse and
  serialize round trip; bodies with `-->`, `</comment>`, `<script>`, `&amp;` come back exactly and
  never close the block; CRLF; the limits; every orphan reason; the `COMMENT` text inside a fenced
  code block, an inline code span and the front matter is not a thread.
- **Render invariance** (`test/core/render/commentMarkers.test.ts` or a new test): for markers placed
  by the planner in a paragraph (middle, start, start of a later line), across emphasis and strong
  boundaries, in link text, a heading, a list item, a quote, an admonition, a table, a fenced code
  block and over several blocks, the Studio's rendered HTML with markers and thread block, marker
  elements removed, equals the rendered HTML without them (heading IDs included); rendered with
  `markdown-it` in CommonMark mode with HTML on, the visible text is the same and no `COMMENT:` text
  shows.
- **Edit plans** (core): create, reply, resolve, reopen and delete change only their ranges; the
  rest of the document is byte for byte the same; the line ending is kept.
- **Host** (`test/session/`, with `src/host-memory/`): a create in an untitled document is refused
  with "save the document first." and changes nothing;
  with the setting off, an ordinary HTML comment's chip is hidden as today; a create edits the buffer, leaves the file on
  disk unchanged until a save, and creates no `.comments.json`; one undo step per action; the
  refusals (open edit, changed revision, read-only file, setting off) with their texts; a JSON thread
  is moved on Reply and on Resolve, removed from the JSON file after the document edit, deleted from
  the JSON file only on Delete; a save of the document never writes the JSON file; a thread block
  that is not valid is never rewritten.
- **Page** (`test/page/modules/`): the same sentence twice, the highlight lands where the markers
  are; an orphan entry shows its reason; no Comment button and no Thread action with the setting
  off; a table selection posts a whole-table create.
- **Real VS Code** (`test/integration/commentWrite.test.ts`, `reviewComments.test.ts`,
  `inlineThread.test.ts`, `commentAnchors.test.ts`): select, Comment, save: the document is dirty,
  then saved with its markers; Undo removes the whole create; a passage moved by an external rewrite
  that keeps markers and block stays highlighted; Reply on a JSON thread moves it; a comment left unsaved, the file then rewritten on disk by another writer,
  then a save and, in a second case, autosave (`files.autoSave` `afterDelay`): the disk keeps the
  other writer's text and VS Code reports the conflict, nothing is lost silently (answer 24). These
  run in CI
  only on `main` or a dispatch: `gh workflow run ci.yml --ref <branch> -f heavy=true` before the PR
  is ready.
- **Visual**: `test/visual/fixtures/45-review-threads.md` gains in-file threads (anchored, resolved,
  orphaned, around a table); the visual jobs run because `src/core/` and `src/page/` change.
- **Performance**: `REVIEW-223` and `REVIEW-224` still pass (saving one comment restyles few
  elements of a large document).
- `just requirements-lint`, `just requirements-update`, the writing skill test, and `just preflight`.

Default matrix (`markdownOkfSchemaStudio.preview.showComments`, shipped default versus configured):

| Cell | Result it must show | Flow that proves it |
| --- | --- | --- |
| Shipped default (no setting) | Markers and thread blocks hidden, threads highlighted, Comment button and Thread action offered, a comment written into the document | Host test and real VS Code test with no user setting |
| Configured `false` | No highlight, popover, Orphaned box or Comment button; Thread action absent; every create, reply, resolve and delete message refused with its text; document and JSON file unchanged byte for byte | Host test and page test with the setting off, and the real VS Code test that turns it off |

## Questions for the Chief of Staff

None. Question A is closed by the owner's agreement (answer 21); B to J by the rulings (answers 12
to 20).

## Amendment 1: inline markers in tables, lists and admonitions (owner, 2026-12-04)

This section wins over any statement above that disagrees ("Where the markers go", the page section,
the tests, the acceptance criteria). Source: `02-answers.md`, Amendment 1.

- Only code (fences, code blocks), diagrams, figures and math are anchored around the whole block.
  A table is **not**: this replaces "a table selection is anchored around the whole table".
- A selection in any of these takes inline markers around exactly the selected text, and the thread
  block goes after the enclosing top-level block: a table cell (pipe table, `{list-table}`, other
  table directives with text cells), a list item, a list inside a table cell, an admonition or
  alert, a nested admonition, a list or a table inside an admonition.
- The highlight covers exactly the selected text, in the page, in every case above. A selection over
  several cells or items highlights that range, not the whole table or list.
- This includes a selection that starts at the first character of a list item, a table cell or a
  line of an admonition. A `<!--` that opens a line's content starts an HTML block and breaks the
  render, so the marker must go somewhere safe that still highlights exactly the selection. The
  render of the page without the markers' hidden elements stays unchanged (`REVIEW-226`), also in
  an ordinary Markdown reader. If a case cannot meet both, hand back blocked naming the case and its
  source text; do not widen it silently.
- Table edits made by Studio (cell editor, row and column insert, move, delete) keep the markers of a
  cell's text with that text. A thread whose markers a table edit removes is listed as orphaned,
  never lost.
- `REVIEW-226` (and any other requirement that says a table is anchored whole), the user doc, the
  writing skill and the PR body change with it.
- Tests: for each container above, the written source, the unchanged render and the highlighted text,
  including the first-character case; one real VS Code or Chromium proof of a comment on text in a
  table cell. The feature clip shows the highlight on the cell's text only.

## Rulings of the Chief of Staff, 2026-12-04 (under the owner's autonomy order)

These win over any statement above that disagrees.

1. **Backtick-fenced directives** (```` ```{note} ````, ```` ```{warning} ````, ```` ```{list-table} ````):
   the markers go inline around exactly the selection. Studio's render is unchanged and the highlight
   is exact. A plain Markdown reader already shows such a fence as raw source, so it also shows the
   marker text: a known limit, stated in `REVIEW-226` S4, the user doc, the writing skill and the PR
   body. The author's fence style is never rewritten and the range is not widened.
2. **A selection end inside a code span, a role or inline math** (code is not altered): its marker goes
   just outside that whole construct, and the highlight covers the whole construct. This applies in
   every container (cell, list item, admonition, paragraph) and replaces widening to the top-level
   block there. No marker ever goes inside the construct. Where no safe place exists outside it, hand
   back blocked with the source text. Requirement, user doc, writing skill and tests say so.
3. **`markdown-it`** as a direct dependency (`^14.3.1`, the copy the lock file already holds through
   `myst-parser`) is allowed by this task (constitution, section 5). The PR body names it.
4. The cell editor showing the raw markers stays as it is: a known gap in the PR body.
