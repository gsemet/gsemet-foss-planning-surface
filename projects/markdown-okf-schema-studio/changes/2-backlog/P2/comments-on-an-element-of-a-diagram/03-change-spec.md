# Comment a box, an arrow or a subgraph of a Mermaid flowchart

Short name: `diagram-comments`. Repository: `markdown-okf-schema-studio`, base `origin/main` (written
against `ab2b3c5a`). Destination: batch-16.

"Answer N" is entry N of `02-answers.md`; "question N" is an entry of the last section, where nothing is
decided. "As for code" and "as for frames" name shipped behaviour: comments on a passage of a code block
(SwRS-MDOKFSTUDIO-REVIEW-057 to -064) and on frames of a picture (-065 to -075). Requirement ids are
shortened to `REVIEW-NNN`.

## Goal

Today a reviewer can comment on a whole diagram only, through **Thread** in its block editor. They cannot
say "this box" or "this arrow".

After this change, a reviewer who reads a Mermaid flowchart points at a box, an arrow or a subgraph (a
dotted outline shows it), clicks it and presses **Comment**. The comment highlights that element in the
drawing. The source of the diagram is never altered: the two markers stand around the whole block, and
the hidden thread block names the element. The element is found again when the diagram changes; when it is
gone, the thread stays on the diagram with "Target not found", and the reviewer can give it another
element with **Set target**.

Visual reference: `prototypes/01-pick-element/index.html` (tab A: hover outline, click, **Comment**;
tab B: the saved highlight). Its colours are approximate; its texts are in French and are not shipped.

## Decisions

1. Answers 1 and 2: the commented content is not altered; the thread sits on the whole block and metadata
   names the element, found by id, text or position in the source.
2. Answer 3 (frames of an image) and answer 5 (exact passage of code) have shipped and do not change here.
3. Answer 4: code, then image, then diagram; this is the third.
4. Answer 6: a lost target leaves the thread on the whole block with a mention, and the user can move the
   target afterwards.
5. Answer 7 (batch-14) and "out of batch-14, backlog P2" are replaced by batch-16.
6. diagram-comments-Q1/Q2 (2026-12-10, no element picking for now) is replaced by answers 10 and 11 for
   flowcharts, and still holds for every other diagram: the whole diagram is commented.
7. diagram-comments-Q3: one element per thread.
8. diagram-comments-Q5 (arrows, "to be asked again") was asked again: answer 12.
9. Answer 10: Mermaid flowcharts only, written in a fence or a directive of the document; no diagram file.
10. Answer 11: hover outline, click on the element, then the Comment button. No mode.
11. Answer 12: boxes, arrows and subgraphs. An arrow is identified by its two ends.
12. Answer 13: the id when the source gives one; otherwise, or when the id is gone, the exact text of the
    element's source; the stored position only breaks a tie between identical texts (the nearest, the one
    after on a tie, as REVIEW-058); otherwise "Target not found". It reads the source only, no drawing.
13. Answer 14: with the popover open, click another element, then **Set target**, as for code.
14. Answer 15: the owner approved the new text of `StRS-MDOKFSTUDIO-REVIEW-002` ("Requirements" below).
15. Answer 16: the other diagrams are a follow-up, already filed in the inbox
    (`comment-an-element-of-the-other-diagram-`).
16. Closing note of the grill: the highlight look, the popover line and "not listed as orphaned" follow
    the shipped precedent; a diagram that fails to draw keeps its thread on the block with the same
    "Target not found" badge.

## Words

- **Flowchart**: a `mermaid` fence or a `{mermaid}` directive whose source is in the document and whose
  first statement, after front matter, `%%` comments and `%%{…}%%` directives, is `flowchart`, `graph` or
  `flowchart-elk`.
- **Element**: a box (a node), an arrow (a link between two ends, whatever its line and heads) or a
  subgraph. An invisible link (`~~~`) is not an element.
- **Source of the diagram**: the text its "Diagram source" panel shows (no fence, option line or container
  indentation). `mermaidPreview.ts` trims it before drawing: positions count in the untrimmed text.

## The format: a diagram target in the thread block

````markdown
<!-- COMMENT:t_9c8d7e6f:start -->

```mermaid
flowchart LR
  A[Request] --> B[Review]
  B -->|yes| C[Merge]
```

<!-- COMMENT:t_9c8d7e6f:end -->

<!-- COMMENT:t_9c8d7e6f:thread
<target kind="diagram" diagram="1" element="box" id="B" start="2:19" end="2:26">
[Review]
</target>
<comment id="c_1f2e3d4c" name="Ada" date="2026-12-25T13:00:00.000Z">
Who reviews here?
</comment>
-->
````

The arrow of line 3 is
`<target kind="diagram" diagram="1" element="arrow" from="B" to="C" start="3:5" end="3:12">` with the text
`-->|yes|`.

| Part | Meaning |
| --- | --- |
| `diagram` | The 1-based rank of the diagram among the diagrams between the two markers, in page order. Every registered kind of `diagramKinds.ts` written as a fence or a directive with its source counts, so a rank keeps its meaning when other kinds take targets. A diagram file (link, picture of a figure, directive with a path) and an empty directive do not count. |
| `element` | `box`, `arrow` or `subgraph`. |
| `id` | The id the source writes. Always there for a box; for a subgraph, only when it has one (`subgraph Two words` has none); for an arrow, only when it is named (`e1@-->`). |
| `from`, `to` | An arrow only, both required: the ids of its two ends as written, a subgraph id included. |
| `start`, `end` | `line:column` of the first and last character of the text below, in the source of the diagram, counted as for code: from 1, both included, in Unicode code points. |
| Body | The source text of the element without what its attributes already name, escaped as a message, 1 to 10 000 characters. |

The body, per element:

- **box**: what follows its id (`[Review]`, `{q}`, `@{ shape: circle }`), where the source gives the label
  Mermaid draws, which is the last such place. A box that is only named has its id as text, at its first
  mention;
- **arrow**: the link between its ends (`-->`, `-->|yes|`, `-- yes -->`), without `e1@`. In
  `A & D --> E`, both arrows have the same link text and differ by `from`;
- **subgraph**: its title as written after its id (`[Group one]`), else what follows the word `subgraph`.

Leaving the id out of the body is what lets answer 12's fallback work: a text that held the id could never
be found once the id is gone (question 5).

A thread block is not valid, so it is listed as orphaned and never rewritten, when its diagram target has
an unknown, repeated or missing attribute, an unknown `element`, `from` or `to` on something else than an
arrow, an empty id, a rank or a position below 1, an end before the start, or an empty or too long text.
Versions of the Studio before this change read every diagram target that way, as they do for each kind they
do not know. Reply, Resolve, Reopen, marker repair and moves keep the element byte for byte; Delete
removes it with its block.

## Finding the element again

On every read of the document, for an anchored thread with a diagram target, the host looks in the source
of the diagram of that rank between the markers, and nowhere else, among the elements of the same kind
(`element`):

1. **By identity**: the element with the stored `id`; for an arrow without one, or whose id is gone, the
   arrows with the stored `from` and `to`. One match is the element, whatever its text and place now.
2. **By text**: several matches (parallel arrows) keep those with the exact stored text. With no match, a
   box or a subgraph is looked for by its exact text among all those of the diagram. An arrow is not: its
   link text alone (`-->`) names no arrow, so an arrow whose end was renamed is not found.
3. **By position**: among several with that text, the nearest to the stored start, in code points; of two
   at the same distance, the one after.
4. Otherwise the target is **not found**: also when the rank names no diagram, or one that is not a
   flowchart any more.

Nothing is drawn for this and the stored target is never rewritten by a read. A thread with broken markers
stays orphaned with its reason and its target is not looked for.

## What changes, by area

### Core (`src/core/comments/`, pure)

- New `diagramTarget.ts`: the type `DiagramTarget`, its check (`isDiagramTarget`), its reader and
  `findDiagramTarget`, on the model of `codeTarget.ts` and `imageTarget.ts`.
- New `flowchartSource.ts`: lists the elements of a flowchart source with kind, id or ends, text and
  position. It covers node shapes, quoted and Markdown labels, `@{…}`, `:::class`, `&`, chains, link
  labels in both forms, link ids, nested subgraphs, `;`, and skips `style`, `classDef`, `class`, `click`,
  `linkStyle`, `direction`, `accTitle` and `accDescr`. What it cannot read for certain gives no element,
  never a guess. Its time stays proportional to the source, also on hostile input. The host and the page
  share it. No dependency is added, and Mermaid is not loaded in the host.
- `inFileFormat.ts` (`serializeTarget`, `planRetarget`) and `inFileBlockRead.ts` (`readTarget`): the new kind.
- `inFileSource.ts`: `walk` counts the diagrams as it counts code blocks, only when a thread block holds a
  target; a new step beside `findTargets` finds each element; `noteWrapped` and `findRetargetable` also say
  that the markers wrap one diagram. `shownCode.ts`: the number of diagrams before a start marker, beside
  `codesBeforeMarker`.

### Host (`src/core/protocol/`, `src/session/features/`)

- `pageToHost.ts` and `commentMessages.ts` accept a diagram target in `previewCommentCreate`,
  `previewCommentRetarget`, `previewCommentBoxLocate` and its answer; a malformed one drops the message.
- **Create** (`commentPassage.ts`, `documentComments.ts`): the markers go around the whole top-level block,
  as for code. The rank sent by the page is counted again between the markers, and the element must stand
  at its sent positions in that diagram; otherwise the create is refused as a conflict with the shipped
  alert "The document changed and this passage can no longer be found for sure. Your text is kept."
- When the document changed while the box was open, the element's source text is followed with the rules of
  a passage of code (REVIEW-084).
- **Set target** (`handleRetarget` of `comments.ts`): writes the `<target>` element alone, as one undo step,
  under the conditions of code: the element stands at its positions in a flowchart between the markers, and
  the thread has a diagram target, found or not, or has none and its markers wrap that diagram and nothing
  else. A thread with a code or picture target takes no diagram target, and the reverse. Refusals and
  their texts are the shipped ones of REVIEW-064 ("The document changed meanwhile. Try again.", …).
- `postedTarget`: the page gets the rank and the element as found today, or `targetNotFound`. A lost
  element never makes a thread orphaned.

### Page (`src/page/modules/`)

A drawn flowchart is an `<img>` with an SVG data address: the page holds no box to outline. Everything
below is therefore an overlay after the content, as for frames; the picture, its cache, the copy and the
export do not change.

- **Where the elements are.** New module `diagramElements.ts`: from the SVG Mermaid produced, it reads the
  area of each box and subgraph and the path of each arrow (its label included), in the units of the
  `viewBox`, whose origin is not 0. It ties each to its source element by the ids Mermaid writes
  (`<render id>-flowchart-<id>-<n>`, `data-id="L_<from>_<to>_<n>"` or the arrow's own id, the subgraph's
  id). Mermaid's names can be ambiguous (`_` and `-` in ids) and it invents one for a subgraph without id
  (`subGraph2`): an element that cannot be tied to exactly one source element is not offered. The
  geometry is read only for a diagram the pointer enters or a thread targets, and kept with the drawing,
  so other pages do no more work than today.
- **Hover.** In a flowchart that takes comments, the element under the pointer gets a dotted outline
  (mock, tab A): a box or a subgraph around its area, an arrow along its path. A box wins over an arrow,
  an arrow over a subgraph, the innermost subgraph over the one around it. An arrow is under the pointer
  within 6 CSS pixels of its path as shown, or on its label. No outline elsewhere.
- **Click.** A click (no movement beyond the 3 pixels of a drag) on an element keeps the outline and shows
  **Comment** beside it; the shortcut Cmd/Ctrl+Alt+M then opens the box too. Another click elsewhere,
  Escape, a text selection, a new drawing or a new render removes both. In reading mode the click still
  reveals the source line in the text editor, as today. Edit mode is question 1.
- **Comment box.** As for a selection (`commentCompose.ts`): it quotes the element as the source writes it
  (`B[Review]`, `B -->|yes| C`, `subgraph sg1 [Group one]`), follows the element on scroll and keeps its
  text. The outline stays until the box closes. A reload brings a typed text back on its element
  (REVIEW-085).
- **Highlight.** A found element is highlighted in the colour of the other comments (mock, tab B): a box
  and a subgraph with the border of a frame, an arrow with a wide stroke along its path; dotted when
  resolved. A click, or Tab then Enter, opens the thread. It follows the zoom, the width and a new drawing
  (theme, edit), and shows in reading and edit mode. While the diagram is being drawn, nothing shows.
  Where highlights overlap, the smaller is on top. When two threads name one element, the first takes
  the highlight and the other shows its badge beside the diagram, as for code.
- **Target not found.** The badge stands beside the diagram of the stored rank, else beside the first diagram
  between the markers, else on the block. The popover shows "Target not found: the commented element is no
  longer in this diagram." above the messages. The same badge and line show when the diagram fails to draw,
  or when the drawing holds no element for the one found in the source. The thread is not listed under
  Orphaned comments.
- **Set target.** With the popover of a thread open, or just closed by that click, a click on an element
  shows **Set target** beside **Comment** when the thread can take it (rule above). It works as for code: a
  typed reply is kept, the button waits for the answer, a refusal shows its reason beside it. An element
  that already has a thread is question 2.
- **Not offered**: every other Mermaid type and diagram kind, diagram files, a diagram that failed to draw,
  included content, the old side of a comparison card, comments hidden or turned off, a block editor open or
  blocks selected, a preview that cannot write. There is no keyboard way to pick an element.
- `commentPlan.ts` gets a `diagram` entry beside `code` and `image`; `commentPopoverView.ts` the new line;
  `reviewCommentStyles.ts` the outline and highlight styles.
- Size limit of 800 lines (constitution 2): `commentCompose.ts` (783), `commentThreads.ts` (776) and
  `comments.ts` (760) are close to it. The new behaviour goes in new modules, not in the size baseline.

### Review skill (`skills/review/`)

- `scripts/comment.py`: `list` shows a diagram target (`target: diagram 1, box B, 2:19 to 2:26` and the
  text; an arrow as `arrow B to C`), with every attribute under `--json`; `reply` keeps it byte for byte.
- `SKILL.md`: a paragraph on `kind="diagram"` beside those of code and image: what it names, never write or
  edit it, keep it as it is when changing the diagram.

## Requirements

Read `requirements/guidelines/requirements.guidelines.md` and `project.guidelines.md` ("During a change")
first.

- **Approved StRS, agreement recorded (answer 15, owner, 2026-12-25)**: in
  `StRS-MDOKFSTUDIO-REVIEW-002`, "Rationale and constraints", the line "Selections in diagrams, math, the
  properties table and open editors offer no comment; a selection inside one code block comments on that
  exact passage, the code left unchanged." becomes, word for word:

  > Selections in diagrams, math, the properties table and open editors offer no comment; picking a box, an
  > arrow or a subgraph of a Mermaid flowchart comments on that element, and a selection inside one code
  > block comments on that exact passage, the source left unchanged in both cases.

  `approved_by` and `approved_at` are set again, the PR body lists it under "Approved requirements changed",
  and the owner's review is requested. No other authored text of this StRS changes without question 3.
- **SwRS to update**: `REVIEW-010` (what opens a popover), `-012` and `-014` (a comment without selection,
  what is sent), `-015` (invalid messages, conflict), `-047` (posted, never orphaned), `-057` (S2, the known
  kinds), `-062` (Set target), `-063` (accepted targets), `-064` and `-075` (refused kinds), `-076` (create
  and retarget without a render), `-084` and `-085` (followed, kept). The text of `-012` S2, `-058` S4 and
  `-066` stays true. Check every SwRS whose `@implements_req` sits in a touched function.
- **New SwRS** (`okfreq new … --lifecycle proposed`, scope `review`, derived from
  `StRS-MDOKFSTUDIO-REVIEW-002`): the diagram target format; finding the element again; picking an element
  and commenting it; its highlight; target not found or not drawn; Set target on an element and its write.
- `just requirements-update`, and a dated entry in `requirements/tiers/log.md`.

## Documentation

- `docs/user/review-comments.md`: a section "Comment on an element of a flowchart" (how, the example above,
  how it is found again, Set target, what takes none), and the two sentences that say diagrams take no
  comment.
- Writing skill `skills/writing-for-markdown-okf-schema-studio/` (constitution 6): the Review row and
  "Review threads" of `SKILL.md`, one example in `references/examples.md`.
- `.agents/glossary/common.md`: "Comment target", "Comment target not found" and "Set target" gain the
  diagram element; new term "Diagram element".
- `CHANGELOG.md`, `## Unreleased`: one `feat` line. The CFM specification is question 4.

## Out of scope

- Other Mermaid types, PlantUML, charts, draw.io, Excalidraw and diagram files (follow-up, answer 16).
- Several elements in one thread; a comment on a part of a label.
- Changing the source, the drawing or the source panel of a diagram.
- Showing the element in VS Code's text editor; a feature clip.

## Evidence

Checks on shipped files read them at the head under test, never a copy. A prepared text is used only for a
broken input, and named as such.

- **C1** Format (`test/core/comments/diagramTarget.test.ts`): a box, an arrow with and without its own id, and
  a subgraph with and without id read back as written, with LF and CRLF, and with `-->`, `</target>`, `&`,
  `"` and an emoji in labels; each broken form of "The format" (prepared texts) makes the block not valid.
- **C2** Source reader: the elements, texts and positions of samples covering each syntax named for
  `flowchartSource.ts`; in Chromium, the boxes, arrows and subgraphs it lists are those the locked Mermaid (12.4.1 today) draws
  for the same samples and for every flowchart of `test/visual/fixtures/`; a syntax it cannot read gives no
  element.
- **C3** Time: the reader stays proportional on long hostile sources (`test/core/render/linearScans.test.ts`).
- **C4** Finding: moved line, changed label with the same id, renamed box with the same label, two identical
  labels (nearest, then the one after), parallel arrows told apart by text then position, parallel arrows
  whose text changed (not found), renamed arrow end (not found), deleted element, diagram turned into a
  sequence diagram, same element in another diagram (never taken), and rank 2 in a list holding a code
  block and two diagrams of different kinds.
- **C5** Create (`test/session/`): a fence, a directive with options, and a diagram inside a list item and a
  note; markers around the top-level block, every byte of the diagram unchanged, one undo step, no render
  queued; each refusal with its text; an element followed after lines were added above and after another
  line of the diagram changed; a conflict when its own text changed.
- **C6** Messages (`test/core/protocol/`): each malformed diagram target drops the create and the retarget.
- **C7** Picking, in Chromium on the real page (`test/page/diagramElementsInChromium.test.ts`): the outline
  is within 1.5 CSS pixels of the drawn box, arrow and subgraph at 70 %, 100 % and 200 % zoom and with a
  `:width:`; the order box, arrow, subgraph; click, **Comment**, Save posts the right target; a drag, a text
  selection and each "Not offered" case show no outline and no button; Escape and a click elsewhere drop it.
- **C8** Highlight (same file): the three elements, resolved, overlapping, two threads on one element; Tab
  then Enter; still in place after a theme change, an edit of the diagram and a zoom; the content, the
  Markdown copy and the HTML export are the same as without the thread's target.
- **C9** Not found (`test/page/modules/`, `test/session/`): badge place, popover line, no Orphaned entry, for
  a deleted element, a missing diagram, a diagram that fails to draw, and an element absent from the drawing.
- **C10** Set target: moves a found target, replaces a lost one, narrows a thread on the whole diagram; not
  offered on a code, picture or text thread, or a diagram outside the markers; reply draft kept; refusal and
  missing answer shown; only the `<target>` bytes change.
- **C11** Writes keep the target byte for byte: Reply, Resolve, Reopen and marker repair; Delete removes it.
- **C12** Review skill (`test/build/test_review_skill.py`): `list`, `list --json` and `reply` on a diagram
  target.
- **C13** Shipped examples: the diagram examples of `docs/user/review-comments.md` and
  `references/examples.md` are valid threads whose element is found (`test/core/render/writingSkill.test.ts`
  for the skill).
- **C14** Real VS Code (`test/integration/realInput/`): comment a box with the mouse, the file holds the
  markers, the target and the unchanged source, one undo removes it; rename the label in the text editor,
  the highlight stays; delete the box, the badge and the line show; Set target on another box ends it.
  These jobs run on `main` or with `gh workflow run ci.yml --ref <branch> -f heavy=true`, before the PR is
  ready.
- **C15** Visual (`test/visual/fixtures/45-review-threads.md` and its scenarios): hover outline with
  **Comment**, highlighted box, arrow and subgraph, not found, **Set target**, in light and dark. The result
  is compared with `prototypes/01-pick-element/index.html`, tabs A and B, and differences are named in the PR.
- **C16** No cost elsewhere: a page of flowcharts with no diagram target and no pointer over them reads no
  geometry and lays out no SVG more than before (counted in Chromium); REVIEW-043, -044 and -051 still pass.
- **C17** Requirements: `just requirements-lint` passes, the approved line is word for word the one above,
  and each new or changed SwRS has its source and test markers.
- **C18** `just check` before the push, then green CI at the same commit (or `just preflight`).

## Questions for the Chief of Staff

1. **Edit mode.** A click on a diagram there opens its block editor today, so "click on the element" cannot
   mean both. Proposed: picking and Set target work in reading mode only; edit mode keeps its click, shows no
   hover outline, and saved highlights still open their thread. The other choice: in edit mode a click on an
   element picks it, and only a click beside the elements opens the editor.
2. **An element that already has a thread.** A click on its highlight opens that thread. Proposed: that is
   all it does, so a second thread on the same element, or Set target onto it, is not offered (reply in the
   thread instead). The other choice: the click also shows **Comment**, and **Set target** for an open thread.
3. **`StRS-MDOKFSTUDIO-REVIEW-002`, for the owner.** Answer 15 approves one line. Its normative sentence
   still says "saves a comment on text or image frames". Proposed: "saves a comment on text, image frames or a
   diagram element" (60 words, the limit), in the description too, and one option in path S1 for picking an
   element, beside the one for frames. Without approval, both stay as they are.
4. **CFM specification.** Version 0.1 shipped with 1.18.0 and lists "a target on an element of a diagram"
   among what it does not define. Proposed: leave 0.1 as it is, which stays true, and file a follow-up for a
   version 0.2. The other choice: write 0.2 in this change, with one more example and its picture.
5. **Text of a box (reading of answer 13, to confirm).** The stored text leaves the id out (`[Review]`, with
   `id="B"`), so a box whose id is renamed is still found by its label. With the id in the text, that fallback
   could never match.
