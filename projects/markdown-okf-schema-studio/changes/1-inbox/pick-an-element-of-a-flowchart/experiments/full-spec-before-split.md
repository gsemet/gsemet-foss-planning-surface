# Comment a box, an arrow or a subgraph of a Mermaid flowchart

Short name: `diagram-comments`. Repository: `markdown-okf-schema-studio`, base `origin/main` (written
against `ac9561e8`). Destination: batch-16.

"Answer N" is entry N of `02-answers.md`. "As for code" and "as for frames" name shipped behaviour: comments on a passage of a code block
(SwRS-MDOKFSTUDIO-REVIEW-057 to -064) and on frames of a picture (-065 to -075). Requirement ids are
shortened to `REVIEW-NNN`.

## Goal

Today a reviewer can comment on a whole diagram only, through **Thread** in its block editor. They cannot
say "this box" or "this arrow".

After this change, a reviewer who reads a Mermaid flowchart in reading mode points at a box, an arrow or a
subgraph (a dotted outline shows it), clicks it and presses **Comment**. The comment highlights that element in the
drawing. The source of the diagram is never altered: the two markers stand around the whole block, and
the hidden thread block names the element. The element is found again when the diagram changes; when it is
gone, the thread stays on the diagram with "Target not found", and the reviewer can give it another
element with **Set target**. Version 0.2 of the Collaborative Flavored Markdown (CFM) specification gives the
form and the way an element is found again, so another tool reads the same thread on the same element.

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
    The stored text leaves the id out: this reading of answer 13 is accepted (closing note of
    `02-answers.md`).
13. Answer 14: with the popover open, click another element, then **Set target**, as for code.
14. Answer 15: the owner approved the new text of `StRS-MDOKFSTUDIO-REVIEW-002` ("Requirements" below).
15. Answer 16: the other diagrams are a follow-up, already filed in the inbox
    (`comment-an-element-of-the-other-diagram-`).
16. Closing note of the grill: the highlight look, the popover line and "not listed as orphaned" follow
    the shipped precedent; a diagram that fails to draw keeps its thread on the block with the same
    "Target not found" badge.
17. Answer 18: picking in reading mode only. In edit mode a click on a diagram opens its block editor as
    today; saved highlights still open their thread.
18. Answer 19: a click on an element that already has a thread opens that thread, nothing else: no second
    thread, no **Set target** onto it.
19. Answer 20: the owner approved "text, image frames or a diagram element" in the description and the
    normative sentence of `StRS-MDOKFSTUDIO-REVIEW-002`, and one more option in its path S1.
20. Answer 21: CFM version 0.2 is written in this change, with one more example and its picture.
21. Answer 22: CFM 0.2 states the search for a diagram element as a rule for every tool: identity, then exact
    text, then position to break ties, else not found. For diagram elements only: how a passage of code is
    found again stays undefined, as in 0.1.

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
| Body | The source text of the element without what its attributes already name, escaped as a message, 1 to 10 000 UTF-16 code units once the escapes are undone, as for code. |

The body, per element:

- **box**: what follows its id (`[Review]`, `{q}`, `@{ shape: circle }`), where the source gives the label
  Mermaid draws, which is the last such place. A box that is only named has its id as text, at its first
  mention;
- **arrow**: the link between its ends (`-->`, `-->|yes|`, `-- yes -->`), without `e1@`. In
  `A & D --> E`, both arrows have the same link text and differ by `from`;
- **subgraph**: its title as written after its id (`[Group one]`), else what follows the word `subgraph`.

Leaving the id out of the body is what lets answer 13's fallback work: a text that held the id could never
be found once the id is gone.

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

The four steps are also a rule of CFM 0.2 (answer 22). The code, the new SwRS on finding the element and the
text of CFM 0.2 therefore say the same thing; once 0.2 is published, changing a step makes a new version of CFM.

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
- **Element under the pointer.** A box wins over an arrow, an arrow over a subgraph, the innermost subgraph
  over the one around it. An arrow is under the pointer within 6 CSS pixels of its path as shown, or on its
  label. In reading mode this rule decides every click, highlighted or not: a click on a box without a
  thread inside a highlighted subgraph picks the box, and does not open the thread of the subgraph.
- **Hover** (reading mode). In a flowchart that takes comments, the element under the pointer gets a dotted
  outline (mock, tab A): a box or a subgraph around its area, an arrow along its path. No outline
  elsewhere, nor on an element that already has a thread, which shows its highlight.
- **Click** (reading mode). A click (no movement beyond the 3 pixels of a drag) on an element without a
  thread keeps the outline and shows **Comment** beside it; the shortcut Cmd/Ctrl+Alt+M then opens the box
  too. Another click elsewhere, Escape, a text selection, a new drawing or a new render removes both. The
  click still reveals the source line in the text editor, as today.
- **An element that already has a thread**, open or resolved: a click opens that thread as any highlight
  does (REVIEW-010) and shows neither **Comment** nor **Set target**, also while another thread is open. A
  whole-diagram thread is not the thread of an element: it keeps its badge, and the elements of its diagram
  can be picked.
- **Edit mode.** No hover outline, no **Comment** and no **Set target** on an element. A click on a saved
  highlight opens its thread (the smallest one under the pointer); any other click on the diagram opens its
  block editor, as today. A switch to edit mode removes a pending outline and its button.
- **Comment box.** As for a selection (`commentCompose.ts`): it quotes the element as the source writes it
  (`B[Review]`, `B -->|yes| C`, `subgraph sg1 [Group one]`), follows the element on scroll and keeps its
  text. The outline stays until the box closes. A reload brings a typed text back on its element
  (REVIEW-085).
- **Highlight.** A found element is highlighted in the colour of the other comments (mock, tab B): a box
  and a subgraph with the border of a frame, an arrow with a wide stroke along its path; dotted when
  resolved. A click, or Tab then Enter, opens the thread. It follows the zoom, the width and a new drawing
  (theme, edit), and shows in reading and edit mode. While the diagram is being drawn, nothing shows.
  Where highlights overlap, the smaller is on top. The page never offers a second thread on an element, but
  a file can hold one (written by another tool, or after an edit of the diagram): the first takes the
  highlight and the other shows its badge beside the diagram, as for code. The highlight carries
  `data-okf-comment-thread`, as the others do: the page and the CFM pictures find it by this attribute.
- **Target not found.** The badge stands beside the diagram of the stored rank, else beside the first diagram
  between the markers, else on the block. The popover shows "Target not found: the commented element is no
  longer in this diagram." above the messages. The same badge and line show when the diagram fails to draw,
  or when the drawing holds no element for the one found in the source. The thread is not listed under
  Orphaned comments.
- **Set target** (reading mode). With the popover of a thread open, or just closed by that click, a click on
  an element without a thread shows **Set target** beside **Comment** when the open thread can take it (rule
  above). It works as for code: a typed reply is kept, the button waits for the answer, a refusal shows its
  reason beside it.
- **Not offered**: edit mode, every other Mermaid type and diagram kind, diagram files, a diagram that failed to draw,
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

### CFM specification, version 0.2 (`docs/cfm/`, `test/site/`)

Version 0.1 was published with 1.18.0 and says that it does not define a target on an element of a diagram.
By the version rule of `CONTRIBUTING.md` ("The CFM specification"), a new rule makes a new version and the old
folder stays.

- `docs/cfm/0.1/` and `test/core/render/cfm-spec-examples/0.1.json` do not change, not by one byte.
- New `docs/cfm/0.2/`: a copy of 0.1 as it stands on the base (its edits made after 1.18.0 included: the owner
  kept them in 0.1, CR-653), with its `files/` and `_schema/`, then:
  - every "0.1" that names the version becomes "0.2": the version line, "Where CFM 0.1 differs from GFM" (the
    heading, its mention and the table header), "CFM 0.1" and "CFM 0.1, Annotations module", and the list of
    what the version does not define;
  - "What a thread can be attached to" gains the row "A box, an arrow or a subgraph of a Mermaid flowchart":
    "The markers around the diagram, and a `target` of kind `diagram`";
  - after the example of a whole diagram (25), a part "An element of a diagram" gives the rules of "The
    format" above, without the names of the Studio's files: what a flowchart and an element are ("Words"), the
    attributes, the rank and what counts in it, the body per element, the positions and the limits. The
    `target` stands before the first message, at most once, as the other targets;
  - the same part then states, as a rule for every tool, how the element is found: the four steps of "Finding
    the element again", in that order, in the source of the diagram of that rank only and among the elements
    of the same kind, with the arrow's own case (its ends, never its link text alone), the distance in code
    points and the tie that goes to the one after. An element that is not found leaves the thread valid, on the
    whole diagram. What a tool shows then is its own behaviour, as 0.1 already says for invalid threads: the
    badge, the words "Target not found" and **Set target** are not in CFM. The rule says that it is for
    diagram elements only;
  - a new example 26 follows it: the box of "The format" above, with the result "the box "Review" of the
    diagram is highlighted, with an open thread from Ada." The examples after it move by one, to 64;
  - the list of what the version does not define ("The first three things that version …") loses the element
    of a flowchart and keeps three entries: a target on an element of any other diagram; a thread on an image
    from the web; and how a tool finds a passage of code again once the code above it has changed.
- New `test/core/render/cfm-spec-examples/0.2.json`: the results of 0.1 renumbered, plus example 26 with its
  diagram target. `cfmSpecExamples.test.ts` compares that target (rank, element, id, start, end, text) and
  checks that the element is found.
- `test/site/cfmSource.ts` holds the heading "Where CFM 0.1 differs from GFM" as a constant: it must accept the
  heading of each version, or the differences of 0.2 are no longer read and their check passes on nothing.
- `test/site/cfmCapture.ts`: the picture of example 26 is taken once the highlight is over the drawn box, with
  its thread open; the build stops, naming the example, when the element has no highlight.
- `test/site/cfmSpec.browser.test.ts`: its last example (`#example-63`) follows the number of examples, and
  it also checks that `cfm/0.1/` is still written and names `cfm/` as the latest.
- The site then publishes 0.2 at `cfm/` and `cfm/0.2/`, and keeps `cfm/0.1/`. The build takes the pictures of
  both versions: about one more minute in the job `viewer-graph` (5 minutes 26 on `main` on 2026-12-25, of
  which 61 seconds for the pages of 0.1; its limit is 15 minutes). No CI job is added or changed.

## Requirements

Read `requirements/guidelines/requirements.guidelines.md` and `project.guidelines.md` ("During a change")
first.

- **Approved StRS, agreement recorded (answers 15 and 20, owner, 2026-12-25)**: three places of
  `StRS-MDOKFSTUDIO-REVIEW-002` change, and no other authored text of it.
  - "Rationale and constraints": the line "Selections in diagrams, math, the properties table and open editors
    offer no comment; a selection inside one code block comments on that exact passage, the code left
    unchanged." becomes, word for word:

    > Selections in diagrams, math, the properties table and open editors offer no comment; picking a box, an
    > arrow or a subgraph of a Mermaid flowchart comments on that element, and a selection inside one code
    > block comments on that exact passage, the source left unchanged in both cases.

  - The description and the normative sentence: "saves a comment on text or image frames" becomes "saves a
    comment on text, image frames or a diagram element" (60 words in all, the limit).
  - Path S1, step 1, after the option of REVIEW-069: one option (nominal) with the id of the new SwRS on
    picking: "the reader clicks a box, an arrow or a subgraph of a Mermaid flowchart, and a Comment button
    appears beside it".

  `approved_by` and `approved_at` are set again, the PR body lists it under "Approved requirements changed"
  with the text of the option, and the owner's review is requested.
- **SwRS to update**: `REVIEW-010` (what opens a popover), `-012` and `-014` (a comment without selection,
  what is sent), `-015` (invalid messages, conflict), `-047` (posted, never orphaned), `-057` (S2, the known
  kinds), `-062` (Set target), `-063` (accepted targets), `-064` and `-075` (refused kinds), `-076` (create
  and retarget without a render), `-084` and `-085` (followed, kept). The text of `-012` S2, `-058` S4 and
  `-066` stays true. Check every SwRS whose `@implements_req` sits in a touched function.
- **SwRS of the CFM pages**: `SwRS-MDOKFSTUDIO-DELIV-013` S1 names `cfm/0.2/` beside `cfm/0.1/`;
  `SwRS-MDOKFSTUDIO-DELIV-040` S1 adds the element of a diagram to what stops the build. The text of
  `DELIV-038`, `-039` and `-041` stays true with two versions.
- **New SwRS** (`okfreq new … --lifecycle proposed`, scope `review`, derived from
  `StRS-MDOKFSTUDIO-REVIEW-002`): the diagram target format; finding the element again; picking an element
  and commenting it; its highlight; target not found or not drawn; Set target on an element and its write.
- `just requirements-update`, and a dated entry in `requirements/tiers/log.md`.

## Documentation

- `docs/user/review-comments.md`: a section "Comment on an element of a flowchart" (how, the example above,
  how it is found again, Set target, reading mode only, what takes none), and the sentences that say
  diagrams take no comment or no target.
- Writing skill `skills/writing-for-markdown-okf-schema-studio/` (constitution 6): the Review row and
  "Review threads" of `SKILL.md`, one example in `references/examples.md`.
- `.agents/glossary/common.md`: "Comment target", "Comment target not found" and "Set target" gain the
  diagram element; new term "Diagram element".
- `CHANGELOG.md`, `## Unreleased`: one `feat` line, which also names CFM 0.2.

## Out of scope

- Other Mermaid types, PlantUML, charts, draw.io, Excalidraw and diagram files (follow-up, answer 16).
- Several elements in one thread; a second thread on one element; a comment on a part of a label.
- Picking an element, or **Set target** on one, in edit mode.
- Any other change of CFM between 0.1 and 0.2, a rule for finding a passage of code again included.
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
  block and two diagrams of different kinds. Every step and every "not found" case of the rule in
  `docs/cfm/0.2/index.md` has its case here.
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
- **C17** Requirements: `just requirements-lint` passes, the approved line, sentence and description of
  `StRS-MDOKFSTUDIO-REVIEW-002` are word for word those above, its diff holds no other authored change, and
  each new or changed SwRS has its source and test markers.
- **C18** `just check` before the push, then green CI at the same commit (or `just preflight`).
- **C19** Modes, in Chromium on the real page: in edit mode, no outline, no **Comment** and no **Set target**
  over a flowchart, a click on an element without a thread opens the block editor, and a click on a
  highlight opens its thread; a switch to edit mode drops a pending outline.
- **C20** An element with a thread, in reading mode, for a box, an arrow and a subgraph, open and resolved: a
  click opens its thread and shows no **Comment** and no **Set target**, also with another thread open. A
  click on a box without a thread inside a highlighted subgraph, or in a diagram with a whole-diagram
  thread, picks the box.
- **C21** CFM 0.2 (`cfmSpecExamples.test.ts`): every example of 0.1 and of 0.2 gives its stated result, the
  target of example 26 is the stated one and is found, and each of the three differences from GFM is read
  from the table of both versions. `git diff origin/main -- docs/cfm/0.1
  test/core/render/cfm-spec-examples/0.1.json` is empty, and the diff between the two `index.md` holds only
  the changes listed above. Read side by side, the rule of `docs/cfm/0.2/index.md` on finding an element, the
  new SwRS and the code give the same steps in the same order, and the list of what 0.2 does not define still
  names finding a passage of code again.
- **C22** CFM pages (`test/site/cfmSpec.browser.test.ts`, job `viewer-graph`): `cfm/` and `cfm/0.2/` show 0.2,
  `cfm/0.1/` is kept and names the latest; the picture of example 26 shows the box "Review" highlighted and
  its thread open, looked at by eye and joined to the evidence; a stated element that is not highlighted
  fails, naming the example.

## Questions for the Chief of Staff

None. The questions of the earlier versions are settled by answers 18 to 22 and the closing note of
`02-answers.md`.
