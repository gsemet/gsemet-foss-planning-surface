# Comment an element of a diagram

Short name: `diagram-comments`. Repository: `markdown-okf-schema-studio`, base `origin/main`.
Destination: batch-14 (answer 7). Third of the three change requests of answer 4 (code, then image,
then diagram). It stacks on `comments-on-a-passage-of-a-code-block` (CR-588), which defines the
`<target>` element of a thread block, and comes after `comments-on-frames-of-an-image`; it adds its
own target kind to that format.

This specification leaves several behaviour points open; they are listed at the end as questions.
Where a section depends on one, it names the question and says what each answer changes. Nothing
under a question is decided.

## Goal

Today a reviewer cannot comment on a diagram: a selection inside a drawn diagram offers no Comment
button (`SKIP` of `src/page/modules/commentCompose.ts` lists `.myst-mermaid-figure`,
`.myst-plantuml-figure`, `.myst-vega-figure`, `.myst-diagram-figure` and `svg`), and the approved
`StRS-MDOKFSTUDIO-REVIEW-003` says "Selections in code, diagrams, math, the properties table and open
editors offer no comment" (CR-588 removes "code" from that list). A selection that crosses a
diagram widens to the whole block. The reviewer cannot say "this box" or "this arrow".

After this change a reviewer points at one element of a drawn diagram (a box, an arrow) and
comments on it. The diagram's source is never altered: the thread's two markers stay around the
whole diagram block, and the thread block carries a target that names the element (answer 2, by
answer 1's principle). The preview highlights that element in the drawing. The element is found
again by its id, its text or its position in the diagram's source (answer 2). When it can no longer
be found, the thread stays on the whole diagram with a "target not found" mention (answer 6).

## Decisions of the grill (02-answers.md)

1. visuals-Q1 (code, the principle the diagram reuses): the commented content is not altered; the
   thread sits on the whole block and metadata in the thread points at the precise target.
2. visuals-Q2, diagram: the same; the target is found by id, text or position in the source. The
   user: "Pareil il faut que l'on recherche par id ou texte ou position dans le code".
3. visuals-Q3, image: the same with frames. Not in this change (answer 4).
4. visuals-Q4: three change requests, code, then image, then diagram. This one adds the diagram
   kind of target to the format CR-588 defines.
5. visuals-Q5, code granularity (the exact passage): code only. It does not say whether a diagram
   thread points at one element or several (question 3).
6. visuals-Q6: a target that can no longer be found leaves the thread on the whole block with a
   "target not found" mention, and the user can move or resize the target afterwards. Whether this
   change delivers the moving half or a following one does, as the code split did with
   `move-a-code-comment-target`, is question 7.
7. visuals-Q7: the change request joins batch-14.

What CR-543 (`comment-threads-in-file`) and CR-588 settled still holds unless this specification
says otherwise: the `COMMENT` format and its markers, the states and orphan reasons, the writes
through the editor buffer as one undo step, the refusals and their texts ("The document changed
meanwhile. Try again." included), `preview.showComments`, the rule that a thread is never
re-attached to another block by a guess, the `<target>` element and its reading rules (one per
thread, after the header line and before the first `<comment>`, an unreadable or unknown one makes
the block "not valid" and never rewritten, repair and move keep it byte for byte), a read never
rewriting a stored target, and "Target not found" shown as the badge on the block and a line in the
popover, not in the Orphaned comments box (CR-588's answers 9 and 12; this change applies them to
diagrams by answer 6, "Pareil").

## The format: a diagram target in the thread block

The diagram block keeps today's block markers on their own lines (`WHOLE_BLOCKS` of
`src/core/comments/inFilePlacement.ts` already holds `directive:mermaid`; the other diagram fences
and directives widen to the whole block). The thread block gains one `<target>` of kind `diagram`,
in the place CR-588 defines:

````markdown
<!-- COMMENT:t_9c8d7e6f:start -->

```mermaid
flowchart LR
  A[Request] --> B[Review]
  B --> C[Merge]
```

<!-- COMMENT:t_9c8d7e6f:end -->

<!-- COMMENT:t_9c8d7e6f:thread
<target kind="diagram" block="1" id="B" start="2:18" end="2:26">
B[Review]
</target>
<comment id="c_1f2e3d4c" name="Ada" date="2026-12-10T13:00:00.000Z">
Who reviews here?
</comment>
-->
````

The attributes below follow answer 2 (id, text, position in the source). Their exact list waits on
questions 4 and 5; the shape is CR-588's.

- **`kind`**: `diagram`. A Studio version that knows only `code` (CR-588) reads this thread block
  as "not valid", shows the thread orphaned and never rewrites it, as CR-588's answer 9 accepts for
  older versions.
- **`block`**: the 1-based rank, in source order, of the diagram among the blocks between the
  thread's two markers that can take a diagram target (question 1 names them). `1` when the markers
  wrap one diagram; it matters when they widen to a container (a list, an admonition) that holds
  several. Code blocks are not counted, as diagram fences are not counted by the code rank.
- **`id`**: the element's id as written in the diagram's source (a Mermaid node id, a PlantUML
  alias, a draw.io cell `id`, an Excalidraw element `id`), when the element has one. Absent for an
  element whose source gives it none (an arrow of most kinds, a sequence message): question 5.
- **`start`** and **`end`**: the position in the diagram's source of the text that defines the
  element, `line:column` of its first and last character, both included, 1-based, counted in the
  source as the source panel shows it (the lines between the fences, or the directive's body,
  without the fence, the option lines, the container's indentation or `>` prefixes), columns in
  Unicode code points, as CR-588's `start` and `end`.
- **Body**: the source text between `start` and `end`, escaped as a message body, length 1 to
  10 000 in the unit of `MAX_BODY_LENGTH`, as CR-588's body. It is the text half of answer 2.
- Serialization and reading extend CR-588's code in `src/core/comments/inFileFormat.ts`
  (`serializeThreadBlock`) and `src/core/comments/inFileThreads.ts` (`readThreadBlock`); the
  unreadable forms are CR-588's, plus an `id` that is empty or holds a line break, and a `kind`
  `diagram` target in a block that is not a diagram.

## Finding the target again

On every read of the document (the debounced path of `src/session/features/comments.ts`), for an
anchored thread with a diagram target, the host resolves the target in the source of the diagram
named by `block`, without drawing it, and gives the thread one of CR-588's two states:

- **found**: the element is found in that diagram's source by its id, its text or its position
  (answer 2). The order in which the three are tried, and what wins when they disagree (the id
  found on one line and the text on another; the text found twice) is question 4.
- **not found**: the block named by `block` is missing or is no longer a diagram, or none of the
  three finds the element.

The search stays inside the thread's own diagram: an element is never looked for in another block.
A thread whose markers are broken stays orphaned with its reason, as today; its target is not
resolved.

The page then maps the found source element to the drawn element (an SVG group for Mermaid and
PlantUML, a cell for draw.io, an element for Excalidraw). What happens when the source finds the
element but the drawing has no element for it, or the diagram fails to draw or its renderer is not
available, is question 6.

## What the reviewer sees and does

### Page (`src/page/modules/`)

- `commentCompose.ts`: in a drawn diagram of a kind of question 1, the reviewer picks an element and
  gets the Comment button (and Cmd/Ctrl+Alt+M). How the element is picked (a click, a hover outline,
  a mode) and whether several can be picked is questions 2 and 3. The page sends the block's rank
  and what identifies the drawn element; the host turns it into the source target (id, position,
  text) before writing.
- Each kind's drawer gives the page the link from a drawn element to its source element:
  `src/page/modules/mermaidPreview.ts`, `plantumlDiagram.ts` (built-in renderer),
  `drawioPreview.ts`, `excalidrawPreview.ts`, and `vegaPreview.ts` / `vegaView.ts` if charts are in
  question 1. A kind or a diagram for which that link cannot be made offers no Comment button, as
  today.
- Not offered: with `preview.showComments` off, in an open block editor, in a diagram whose source
  is another file (a `.mmd`, `.puml`, `.drawio` or `.excalidraw` file, a `{figure}` picture) unless
  question 1 includes them, in included content. The page has no read-only state; the host refuses
  a write to a read-only file as today.
- `commentPlan.ts` and `commentPlacements.ts`: a thread with a found target highlights the drawn
  element (the look is question 8) and the highlight opens the popover like any other
  (`SwRS-MDOKFSTUDIO-REVIEW-021`). The drawing itself, its source panel and its cache key
  (`diagramRuntime.ts`) are unchanged: the highlight is added after the drawer, and a redraw (theme
  change, live update) brings it back.
- A thread with a target not found shows today's badge, after the diagram named by `block` (on the
  whole block when that diagram is missing), and its popover shows the line "Target not found: the
  commented element is no longer in this diagram." above the messages. It is not listed in the
  Orphaned comments box.

### Host (`src/session/features/comments.ts`, `documentComments.ts`, `src/core/comments/`)

- The create message carries the diagram target; `src/core/protocol/pageToHost.ts` validates it
  and drops a malformed one (`SwRS-MDOKFSTUDIO-REVIEW-054`).
- Create writes the block markers around the top-level block that holds the diagram (today's
  widening), the thread block with its `<target>` and the first message, in one edit list, one undo
  step. Before writing, the host checks that the open buffer's diagram source still holds the
  element at the sent place; otherwise it refuses with "The document changed meanwhile. Try again."
  The other refusals and their texts are today's.
- Reply, Resolve, Reopen and Delete are unchanged and keep the `<target>`.
- `previewComments` carries, per thread, its target (`kind`, the found element) and
  `targetNotFound` when not found, as CR-588 defines it.
- One source reader per kind in `src/core/` (with the kinds of `src/core/render/diagramKinds.ts`)
  lists a diagram source's elements with their id, their text and their position; it is shared by
  the host (finding, create check) and the page (mapping drawn elements).

### Render (`src/core/render/`)

- The rendered HTML of the document is unchanged: markers and thread block render as today, the
  diagram figure as today.

### Review skill (`skills/review/`)

- `scripts/comment.py`: `list` shows a diagram target (its `kind`, `id`, `block`, `start`, `end` and
  text) as CR-588 shows a code target; `reply` keeps it byte for byte. `SKILL.md` names the
  `diagram` kind beside `code`.

## Out of scope

- Moving or resizing a diagram target, and setting one on a thread that has none, unless question 7
  brings it here.
- Targets in code (CR-588, `move-a-code-comment-target`) and in images (`comments-on-frames-of-an-image`).
- Changing a diagram's source, its drawing or its source panel to make room for comments.
- Showing the target in VS Code's text editor.
- Kinds and forms question 1 leaves out.

## Requirements (`requirements/`)

Read `requirements/guidelines/requirements.guidelines.md` and `project.guidelines.md` ("During a
change") first.

- Approved StRS: `StRS-MDOKFSTUDIO-REVIEW-003`, "Rationale and constraints", still says that
  selections in diagrams offer no comment after CR-588. Its new text needs the owner's approval
  (question 9); `approved_by` and `approved_at` are set as the rule "Approved requirements" says,
  the PR body lists it under "Approved requirements changed", and the owner's review is requested.
- SwRS to update, markers moved with the code: `REVIEW-038` (where the Comment button is offered),
  `-049` (the target sent), `-054` (validation), `-021` (a diagram highlight opens the popover),
  `-225`, `-226`, `-227`, `-228` (format, placement, target states, create), `-233` (the comment
  CLI); the SwRS CR-588 adds for the code target, where they name the kinds; every SwRS whose
  `@implements_req` sits in a touched function is checked.
- New SwRS (`okfreq new … --lifecycle proposed`, scope review-annotations): the diagram target
  format and its validation; finding the element again by id, text and position (question 4);
  the highlight of the drawn element; "Target not found" for a diagram.
- `just requirements-update`, and a dated entry in `requirements/tiers/log.md`.

## Documentation, skill, glossary, changelog

- `docs/user/review-comments.md`: commenting an element of a diagram, the `<target kind="diagram">`
  example above, how the element is found again, "Target not found".
- Writing skill `skills/writing-for-markdown-okf-schema-studio/` (constitution 6): the Review row
  of `SKILL.md` and an example in `references/examples.md` with a diagram target.
- `.agents/glossary/common.md`: "Comment target" (added by CR-588) gains the diagram element; a new
  term "Diagram element" (a box, an arrow or a label of a drawn diagram, named in its source by an
  id, a text and a position).
- `CHANGELOG.md` `## Unreleased`: one `feat` line ending with the CR reference
  (`CR-<number> diagram-comments`) and the PR.

## Evidence

Every check reads the shipped files at the head under test (`references/examples.md`,
`docs/user/review-comments.md`, `skills/review/scripts/comment.py`), never a copy. A prepared text is
used only for a broken input, named as such.

- **Format** (`test/core/comments/`): round trip of a thread block with a diagram target; each
  unreadable form makes the block not valid; a code-only reader (CR-588's) of a diagram target reads
  it as not valid.
- **Source readers** (`test/core/`): for each kind of question 1, the elements, ids, texts and
  positions of a sample source; an element with no id.
- **Finding again** (core): found by id after the element's line moved; found by text when the id
  changed; found by position when id and text changed (each as question 4 settles); not found when
  the element is deleted and when `block` names no diagram; the same element in another diagram is
  never used; `block="2"` in a list holding two diagrams and a code block.
- **Shipped examples**: a check reads the `<target kind="diagram">` example of each shipped file at
  the head under test and asserts that its thread block is valid and its element found.
- **Edit plans** (core): create writes the markers and the thread block with its target, the
  diagram source bytes unchanged, the rest of the document byte for byte the same.
- **Page** (`test/page/modules/`): picking an element of each kind offers the Comment button and
  posts the rank and the element; a file diagram and a kind left out offer none; the found target
  highlights the drawn element and opens the popover; a not-found thread shows the badge and the
  line, not an Orphaned entry; the highlight comes back after a redraw.
- **Host** (`test/session/`, `src/host-memory/`): create with a diagram target and its refusals,
  one undo step; Reply, Resolve and Delete keep the target.
- **Review skill** (`test/build/test_review_skill.py`): `comment.py list` shows a diagram target;
  `reply` keeps it.
- **Real VS Code** (`test/integration/`): comment a Mermaid box, save: the file holds the markers
  around the fence, the target, the source unchanged; rename the box's label in the text editor,
  the highlight follows; delete the box, the badge and the line show. These run in CI on `main` or
  by `gh workflow run ci.yml --ref <branch> -f heavy=true` before the PR is ready.
- **Visual**: `test/visual/fixtures/45-review-threads.md` gains a diagram-target thread and a
  not-found one; the visual jobs run because `src/page/` changes.
- **Performance**: `REVIEW-223`, `-224` and `-231` still pass; a page with diagrams and no diagram
  target draws them as fast as before.
- `just requirements-lint`, `just requirements-update`, the writing skill test, and `just preflight`.

## Questions for the Chief of Staff

1. **Which diagrams take an element target?** The shipped kinds are Mermaid, PlantUML, Vega-Lite and
   Vega charts, Excalidraw and draw.io (`diagramKinds.ts`), plus SVG pictures. Which of them, and
   which forms: fences and directives with the source in the document only, or also diagram files
   (`.mmd`, `.puml`, `.drawio`, `.excalidraw`, the source in another file, like `{literalinclude}`
   for code)? PlantUML drawn by the local or server renderer (not the built-in one)? A first
   delivery limited to Mermaid flowcharts is possible. (The owner named "code, diagramme image Vega"
   in `move-a-code-comment-target`'s answer 27.)
2. **How does the reviewer pick an element?** A click on a box or an arrow (with an outline on
   hover), then the Comment button? Only while some mode is on? A keyboard way?
3. **One element or several per thread?** Answer 5 (one exact passage) is for code; answer 3 allows
   several frames for an image; the request says "an element (box, arrow)".
4. **Id, text and position: in which order, and which wins?** For example: the id first, then the
   text, then the position; an id found wins over a text found elsewhere; a text found twice takes
   the occurrence nearest to the stored position, the one after on a tie, as CR-588 does for code?
5. **Elements with no id in their source** (an arrow `A --> B`, a sequence message, a PlantUML
   arrow): are they offered, found by text and position only? Is an arrow's identity its two ends
   (`A`, `B`)?
6. **Found in the source but not in the drawing** (the diagram fails to draw, its renderer is not
   available, the drawing has no group for the element): the badge with "Target not found", or the
   badge with another line, or the thread on the whole diagram with no mention?
7. **Moving the target afterwards** (answer 6, second half): in this change, or in a following one
   as `move-a-code-comment-target` is for code? If here, by picking another element with the popover
   open ("Set target", as for code)?
8. **The highlight's look on a drawn element**: an outline around the box, a thicker coloured
   stroke on an arrow, the same mark colour as text highlights?
9. **`StRS-MDOKFSTUDIO-REVIEW-003`**: the owner's approval of the new text, proposed as: "Selections
   in math, the properties table and open editors offer no comment; a selection inside one code
   block comments on that exact passage, and picking an element of a diagram comments on that
   element, the source left unchanged" (to be merged with what CR-588 and
   `move-a-code-comment-target` write there).
