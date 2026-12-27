# Pick an element of a Mermaid flowchart to comment it

Short name: `pick-element`. Repository: `markdown-okf-schema-studio`. Destination: batch-16, stacked on
CR-696, `comments-on-an-element-of-a-diagram` (the **read side** below): its branch is the base of this one.
Checked against `origin/main` at `c1884361`, before the read side, and against the read side's specification.

"Answer N" is entry N of the read side's `02-answers.md`; its decisions hold here. Requirement ids are
shortened: `REVIEW-NNN` is `SwRS-MDOKFSTUDIO-REVIEW-NNN`.

## Goal

With the read side alone, a thread can name a box, an arrow or a subgraph of a Mermaid flowchart, and the
preview highlights it, but the preview cannot create one: a reviewer can only comment on the whole diagram.

After this change, a reviewer in reading mode points at a box, an arrow or a subgraph (a dotted outline shows
it), clicks it and presses **Comment**. The comment is saved on that element and highlights it. With a thread
open, a click on another element and **Set target** move the thread there, also when its first element is gone.
The source of the diagram is never altered.

Visual reference: `prototypes/01-pick-element/index.html` (tab A: outline, click, **Comment**; tab B: the saved
highlight, from the read side). Its colours are approximate; its French texts are not shipped.

## Decisions

1. Answers 1 and 2: the commented content is not altered. The markers stand around the whole block, and the
   thread block names the element.
2. Answer 10: Mermaid flowcharts only, in a fence or a directive of the document. No diagram file. Every other
   diagram keeps the comment on the whole diagram (answer 16: a follow-up is filed).
3. Answer 11: hover outline, click on the element, then the **Comment** button. No mode.
4. Answer 12: boxes, arrows and subgraphs. An arrow is identified by its two ends.
5. Answer 24: a subgraph written without an id (`subgraph Two words`) is picked like any other.
6. diagram-comments-Q3: one element per thread.
7. Answers 6 and 14: the target can be moved: with the popover open, click another element, then **Set
   target**, as for a passage of code.
8. Answer 18: picking in reading mode only. In edit mode a click on a diagram opens its block editor as today,
   and a saved highlight still opens its thread.
9. Answer 19: a click on an element that already has a thread opens that thread, nothing else: no second
   thread, no **Set target** onto it.
10. Answers 15 and 20: the owner approved the new texts of `StRS-MDOKFSTUDIO-REVIEW-002` ("Requirements").
11. Answer 25: the words `box`, `arrow` and `subgraph` serve every diagram type, but elements are offered on
    flowcharts only.
12. Answer 26: this change is the write side, after the read side. Answers 13, 21, 22 and 23 (finding an
    element again, CFM 0.2, a renamed arrow end) belong to the read side and are not changed here.
13. pick-element-Q2: an element renamed while its comment is being written makes Save a conflict that keeps the
    typed text, the shipped rule of REVIEW-084.
14. pick-element-Q3: on an element, the screen-reader name of the **Comment** button is "Add a comment on this
    element".
15. pick-element-Q1: the read side brings every piece of the left column of "What the read side brings".
16. The other answers concern shipped work (3, 4, 5: code and image frames) or are replaced by later ones (7
    and the two of 2026-12-10 on "no element picking" and arrows).

## Words

- **Flowchart**: a `mermaid` fence or `{mermaid}` directive with its source in the document, whose first
  statement is `flowchart`, `graph` or `flowchart-elk`.
- **Element**: a box (node), an arrow (link between two ends) or a subgraph. An invisible link (`~~~`) is none.
- **Diagram target**: what the thread block stores, defined by the read side. For the box `B[Review]` on line 2
  of the source:

  ```text
  <target kind="diagram" diagram="1" element="box" id="B" start="2:19" end="2:26">
  [Review]
  </target>
  ```

  `diagram` is the rank of the diagram between the two markers; an arrow has `from` and `to`; `start` and `end`
  are the positions of the text in the source of the diagram.

## What the read side brings, and what is added here

| Found ready on the base branch | Added here |
| --- | --- |
| `src/core/comments/diagramTarget.ts`: type, check, reader, finding | the target accepted in the page's messages |
| `src/core/comments/flowchartSource.ts`: elements of a source, with id or ends, text and positions | |
| the diagram target read from a thread block and written as text (`inFileBlockRead.ts`, `inFileFormat.ts`) | `planRetarget` for a diagram target |
| the count of the diagrams between two markers (`walk` in `inFileSource.ts`), and the element posted to the page | the number of diagrams before a start marker (`shownCode.ts`); whether the markers wrap one diagram and nothing else |
| `src/page/modules/diagramElements.ts`: where each element is drawn, tied to its source element | the element under the pointer |
| the highlight, its click in both modes, the badge, "Target not found" | hover, click, **Comment**, **Set target** |
| a thread with a diagram target takes no code passage and no frame, on the page and in the host | a thread with a code or picture target takes no diagram target |
| review skill, writing skill, CFM 0.2, the format in the user guide | picking and **Set target** in the user guide |

Nothing of the left column is written a second time. A piece missing there at the head of the base branch is
reported before the first round, not rebuilt here.

## What changes, by area

### Messages (`src/core/protocol/`)

- `pageToHost.ts`, `pageToHostMessages.ts` and `commentMessages.ts` accept a diagram target in
  `previewCommentCreate`, `previewCommentRetarget`, `previewCommentBoxLocate` and the `place` of its answer. The
  check is the read side's, in `diagramTarget.ts`; a malformed target drops the message, as for code. The read
  side drops every message with a diagram target and tests it (its C24): that assertion changes here, and the PR
  says why.
- A posted thread without a target says when its markers wrap one diagram and nothing else, on the model of
  `wrapsOnePicture`; `commentThreadData.ts` reads it.

### Host (`src/session/features/`, `src/core/comments/`)

- **Create** (`commentPassage.ts`, `documentComments.ts`): the markers go around the whole top-level block, as
  for a passage of code. The page counts the rank inside one of its blocks, so the host takes off the diagrams
  that block shows before the start marker, as `placedTargetBlock` does for code. The element of that kind, id
  or ends must stand at its sent positions in that diagram, which must be a flowchart. Otherwise the create is
  a conflict with the shipped alert "The document changed and this passage can no longer be found for sure.
  Your text is kept."
- **The document changed while the box was open**: the element's source text is followed with the rules of a
  passage of code (REVIEW-084), with their two alerts. The element found there must still have the id, or the two
  ends, it was picked with. If it was renamed meanwhile (`B[Review]` became `X[Review]`, or an end of the arrow
  changed), Save is a conflict: nothing is written and the typed text is kept. The read side's search by text
  does not apply to Save, so an arrow with a label is a conflict too.
- **Set target** (`handleRetarget` of `comments.ts`): writes the `<target>` element alone, as one undo step. The
  element must stand at its positions in a flowchart between the markers. The thread must either have a diagram
  target, found or not, or have no target and markers that wrap that diagram and nothing else. Every refusal
  has its shipped text (REVIEW-064), "The document changed meanwhile. Try again." first.
- **Kinds never mix.** A thread with a code or picture target takes no diagram target: the page does not offer it
  and the host refuses it. The reverse is the read side's work (`findRetargetable`, `planCodeRetarget`,
  `planImageRetarget`, `imageRetarget.ts`) and stays as it is. `findRetargetable` skips a thread with a diagram
  target, so its `retarget` field cannot tell whether such a thread takes another element: the rule above
  decides.
- A create or a retarget on an element updates the shown page without a render (REVIEW-076).

### Page (`src/page/modules/`)

A drawn flowchart is an `<img>`: the outline and the buttons are overlays after the content. The picture, the
Markdown copy and the HTML export do not change.

- **Element under the pointer.** A box wins over an arrow, an arrow over a subgraph, the innermost subgraph over
  the one around it. An arrow is under the pointer within 6 CSS pixels of its path as shown, or on its label.
  In reading mode this rule decides every click, on a highlight too: a click on a box without a thread inside
  a highlighted subgraph picks the box and does not open the thread of the subgraph.
- **Hover.** The element under the pointer gets a dotted outline: a box or a subgraph around its area, an arrow
  along its path. None on an element that already has a thread, which shows its highlight. The places of the
  elements are read only for the diagram the pointer enters.
- **Click.** A click (no movement beyond the 3 pixels of a drag, `DRAG` in `imagePictures.ts`) on an element
  without a thread keeps the outline and shows **Comment** beside it. Cmd/Ctrl+Alt+M then opens the box too. A
  click elsewhere, Escape, a text selection, a new drawing, a new render or a switch to edit mode removes the
  outline and the button. The click still reveals the source line in the text editor, as today.
- **Name of the button.** On an element, **Comment** is announced "Add a comment on this element". On a text
  selection it keeps "Add a comment on the selected text", which `showButton` (`commentCompose.ts`) sets only when
  it creates the button: a button that goes from one to the other must change its name.
- **An element that already has a thread**, open or resolved: a click opens that thread and shows neither
  **Comment** nor **Set target**, also while another thread is open. With two threads on one element (written
  by another tool), it opens the one that has the highlight. A thread on the whole diagram is not the thread of
  an element: it keeps its badge, and the elements of its diagram can be picked.
- **Comment box** (`commentCompose.ts`). It quotes the element as the source writes it (`B[Review]`,
  `B -->|yes| C`, `subgraph sg1 [Group one]`), follows the element on scroll, and keeps its text on a refusal.
  The outline stays until the box closes. After a reload, a typed text comes back on its element (REVIEW-085).
- **Set target.** With the popover of a thread open, or just closed by that click, a click on an element without
  a thread shows **Set target** beside **Comment** when that thread can take it (the host's rule above). As for
  code (REVIEW-062): a typed reply is kept, the button is disabled while the answer is awaited, and a refusal or
  a missing answer after 15 seconds shows its reason beside it.
- **Not offered**: edit mode; every other Mermaid type and diagram kind; diagram files; a diagram that failed to
  draw; an element the read side could not tie to one source element; included content; the old side of a
  comparison card; comments hidden or turned off (`preview.showComments`); a block editor open or blocks
  selected; a preview that cannot write. There is no keyboard way to pick an element.
- The outline style goes in `src/core/preview/styles/reviewCommentStyles.ts`.
- Size limit of 800 lines (constitution, section 2): `commentCompose.ts` (783), `commentThreads.ts` (776) and
  `src/session/features/comments.ts` (760) are close to it before the read side. The new behaviour goes in new
  modules (for example `diagramPick.ts`), and the size baseline does not grow.

## Requirements

Read `requirements/guidelines/requirements.guidelines.md` and `project.guidelines.md` ("During a change") first.

- **Approved StRS, agreement recorded (answers 15 and 20, the owner, 2026-12-25)**: three places of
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
  with the text of the option, and the owner's review is requested on the PR.
- **SwRS to update**: `REVIEW-010` (which click opens a thread when an element without one lies on a highlight),
  `-012` (a button without a selection), `-014` (what is sent), `-015` (invalid messages, conflict), `-062`
  (**Set target** on an element, and not for another kind), `-063` (accepted targets), `-064` (the write and the
  refusals of a diagram target), `-076` (create and retarget without a render), `-084` (an element followed, or
  renamed and refused) and `-085` (its text kept). The rows of `-012` S2 and `-062` S3 on a **selection** in a
  diagram stay true. Check every SwRS whose `@implements_req` sits in a touched function.
- **New SwRS** (`okfreq new … --lifecycle proposed`, scope `review`, derived from
  `StRS-MDOKFSTUDIO-REVIEW-002`): picking an element and commenting it; **Set target** on an element and its write.
- `just requirements-update`, and a dated entry in `requirements/tiers/log.md`.

## Documentation

- `docs/user/review-comments.md`: how to pick an element, comment it and use **Set target**, in reading mode
  only, and what takes none, beside the read side's description of the thread. The sentence "The Comment button
  is not shown … over diagrams" gains the exception, and the one on what takes no comment on a passage links to
  this part.
- `.agents/glossary/common.md`: "Set target" gains the diagram element.
- `CHANGELOG.md`, `## Unreleased`: one `feat` line on picking an element.
- No rendered syntax changes here: neither the writing skill nor the review skill changes.

## Out of scope

- The format, finding an element again, the highlight, "Target not found", both skills and CFM 0.2 (read side).
- Other Mermaid types, PlantUML, charts, draw.io, Excalidraw and diagram files (follow-up, answer 16).
- Several elements in one thread; a second thread on one element; a comment on a part of a label.
- Picking an element, or **Set target** on one, in edit mode or with the keyboard.
- Changing the source, the drawing or the source panel of a diagram.
- Showing the element in VS Code's text editor; a feature clip.

## Evidence

The ids are those of the specification before the split; the missing numbers belong to the read side. Checks on
shipped files read them at the head under test, never a copy.

- **C5** Create (`test/session/`): a fence, a directive with options, and a diagram inside a list item and a
  note; the second of two diagrams of one block; markers around the top-level block, every byte of the diagram
  unchanged, one undo step, no render queued; each refusal with its text; an element followed after lines were
  added above and after another line of the diagram changed; a conflict when its own text changed, and when only
  its id, or an end of an arrow with or without a label, changed. Each conflict leaves the document byte for byte.
- **C6** Messages (`test/core/protocol/`): each malformed diagram target drops the create, the retarget and the
  locate; a valid box, arrow and subgraph, with and without id, are accepted.
- **C7** Picking, in Chromium on the real page (new file in `test/page/`): the outline is within 1.5 CSS pixels
  of the drawn box, arrow and subgraph at 70 %, 100 % and 200 % zoom and with a `:width:`; a subgraph without an
  id (`subgraph Two words`), alone and beside others, is picked and posts its own title; the order box, arrow,
  subgraph; click, **Comment**, Save posts the right target, by the button and by the shortcut; a drag, a text
  selection and each "Not offered" case, `preview.showComments` off included, show no outline and no button;
  Escape and a click elsewhere drop it; the Markdown copy and the HTML export hold no outline and no button; a
  reload brings a typed text back on its element; a conflict on Save shows its alert and keeps the typed text. The
  button is named "Add a comment on this element" on an element and "Add a comment on the selected text" on a
  selection, also when one follows the other. A flowchart that the pointer never enters and no thread targets has
  none of its places read (counted).
- **C10** Set target (`test/session/`, `test/page/`): moves a found target, replaces a lost one, narrows a thread
  on the whole diagram; not offered, and refused by the host, on a code, picture or text thread or for a diagram
  outside the markers; a diagram thread around a note that also holds code takes another element but still no code
  passage, on the page and in the host; the reply draft is kept; a refusal and a missing answer are shown; only the
  `<target>` bytes change.
- **C14** Real VS Code (new scenario in `test/integration/realInput/`, called from `run.ts`): comment a box with
  the mouse, the file holds the markers, the target and the unchanged source, one undo removes it; rename the
  label in the text editor, the highlight stays; delete the box, the badge and the line show; **Set target** on
  another box ends it. These jobs run on `main` or with `gh workflow run ci.yml --ref <branch> -f heavy=true`,
  and are green before the PR is ready.
- **C15** Visual (`test/visual/fixtures/45-review-threads.md` and its scenarios): the hover outline, the picked
  element with **Comment**, and **Set target** beside it, in light and dark. The result is compared with
  `prototypes/01-pick-element/index.html`, tabs A and B, and the differences are named in the PR.
- **C17** Requirements: `just requirements-lint` passes; the approved line, sentence, description and option of
  `StRS-MDOKFSTUDIO-REVIEW-002` are word for word those above, and its diff holds no other authored change; each
  new or changed SwRS has its source and test markers.
- **C18** `just check` before the push, then green CI at the same commit (or `just preflight`).
- **C19** Modes, in Chromium on the real page: in edit mode, no outline, no **Comment** and no **Set target**
  over a flowchart, a click on an element without a thread opens the block editor, and a click on a highlight
  opens its thread; a switch to edit mode drops a pending outline and its button.
- **C20** An element with a thread, in reading mode, for a box, an arrow and a subgraph, open and resolved: a
  click opens its thread and shows no **Comment** and no **Set target**, also with another thread open. A click
  on a box without a thread inside a highlighted subgraph, or in a diagram with a whole-diagram thread, picks
  the box.

## Questions for the Chief of Staff

None. pick-element-Q1 to -Q3 are settled in `02-answers.md` (decisions 13 to 15).
