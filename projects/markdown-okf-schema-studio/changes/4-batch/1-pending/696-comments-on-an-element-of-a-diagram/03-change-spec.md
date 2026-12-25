# Read and show a comment on an element of a Mermaid flowchart

Short name: `diagram-comments`. Repository: `markdown-okf-schema-studio`, base `origin/main` (written against
`c1884361`). Destination: batch-16, after CR-689, and before `pick-an-element-of-a-flowchart`, which is stacked on
this change.

"Answer N" is entry N of `02-answers.md`. "As for code" and "as for frames" name shipped behaviour: comments on a
passage of a code block (SwRS-MDOKFSTUDIO-REVIEW-057 to -064) and on frames of a picture (-065 to -075).
Requirement ids are shortened to `REVIEW-NNN` and `DELIV-NNN`.

## Goal

Today a comment can be about a whole diagram only. A review thread cannot say "this box" or "this arrow".

After this change, a thread of the document can name one box, arrow or subgraph of a Mermaid flowchart. The
source of the diagram is never altered: the two markers stand around the whole block, and the hidden thread
block names the element. The preview highlights that element in the drawing, and a click on the highlight opens
the thread. The element is found again when the diagram changes. When it is gone, the thread stays on the
diagram with "Target not found". Version 0.2 of the Collaborative Flavored Markdown (CFM) specification gives
the form and the way an element is found again, so another tool reads the same thread on the same element.

This is the read side (answer 26). The page does not write such a thread yet: it comes from a file written by
hand, by another tool, or by the next change, `1-inbox/pick-an-element-of-a-flowchart`, which lets a reviewer
point at an element.

Visual reference: `prototypes/01-pick-element/index.html`, tab B (the saved highlight). Its colours are
approximate; its texts are in French and are not shipped. Tab A belongs to the next change.

## Decisions

Delivered here:

1. Answers 1 and 2: the commented content is not altered; the thread sits on the whole block and metadata names
   the element, found by id, text or position in the source.
2. Answer 6, first half: a lost target leaves the thread on the whole block with a mention.
3. diagram-comments-Q3: one element per thread.
4. Answer 10: Mermaid flowcharts only, written in a fence or a directive of the document; no diagram file. Every
   other diagram keeps the whole-diagram comment.
5. Answer 12: boxes, arrows and subgraphs. An arrow is identified by its two ends.
6. Answer 13: the id when the source gives one; otherwise, or when the id is gone, the exact text of the
   element's source; the stored position only breaks a tie (the nearest, the one after at equal distance);
   otherwise "Target not found". It reads the source only, no drawing. The stored text leaves the id out (note
   after answer 21).
7. Closing note of the grill: the highlight look, the popover line and "not listed as orphaned" follow the shipped
   precedent. A diagram that fails to draw keeps its thread on the block with the same badge.
8. Answer 18, second half: a saved highlight opens its thread in edit mode too.
9. Answer 21: CFM version 0.2 is written in this change, with one more example and its picture.
10. Answer 22: CFM 0.2 states the search as a rule for every tool: identity, then exact text, then position to
    break ties, else not found. For diagram elements only: how a passage of code is found again stays undefined.
11. Answer 23: an arrow whose end was renamed is found by its link text when it carries a label (`-->|yes|`,
    `-- yes -->`), the nearest stored position on a tie; a bare link (`-->`) stays not found. Same rule in CFM 0.2.
12. Answer 24: a subgraph written without an id (`subgraph Two words`) is an element like any other, tied to its
    source although Mermaid invents its name. Here it is found and highlighted; picking it is the next change.
13. Answer 25: `box`, `arrow` and `subgraph` serve every diagram type. This text and CFM 0.2 say so. Targets are
    still defined on flowcharts only.
14. Answer 26: the split in two stacked changes.
15. The critic's fixes that concern this part, listed after answer 26, are applied below.

Delivered by `pick-an-element-of-a-flowchart`: answers 11, 14, 15, 18 (first half), 19 and 20, and the second half
of answer 6 (moving the target).

Settled elsewhere or replaced: answers 3 and 5 (frames and code passages) have shipped. Answer 4 (code, then
image, then diagram): this is the third. Answer 7 (batch-14), "out of batch-14, backlog P2" and
diagram-comments-Q1/Q2 are replaced by batch-16 and answers 10 and 11. diagram-comments-Q5 was asked again as
answer 12. Answer 16: the other diagrams are already filed (`1-inbox/comment-an-element-of-the-other-diagram-`).

## Words

- **Flowchart**: a `mermaid` fence or a `{mermaid}` directive whose source is in the document and whose first
  statement, after front matter, `%%` comments and `%%{…}%%` directives, is `flowchart`, `graph` or
  `flowchart-elk`.
- **Element**: a box (a node), an arrow (a link between two ends, whatever its line and heads) or a subgraph. An
  invisible link (`~~~`) is not an element.
- The three words serve every diagram type: a participant or a class is a box, a message or a relation an arrow, a
  group a subgraph. Only the elements of a flowchart can be named today.
- **Source of the diagram**: the text its "Diagram source" panel shows (no fence, option line or container
  indentation). `mermaidPreview.ts` trims it before drawing: positions count in the untrimmed text.
- **Label of an arrow**: the text its link carries, not blank, in either form (`-->|yes|`, `-- yes -->`, and the same
  with `==` and `-.`).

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

The arrow of line 3 is `<target kind="diagram" diagram="1" element="arrow" from="B" to="C" start="3:5" end="3:12">`
with the text `-->|yes|`, written `--&gt;|yes|` in the file.

| Part | Meaning |
| --- | --- |
| `diagram` | The 1-based rank of the diagram among the diagrams between the two markers, in page order. Every registered kind of `src/core/render/diagramKinds.ts` written as a fence or a directive with its source counts, so a rank keeps its meaning when other kinds take targets. A diagram file (link, picture of a figure, directive with a path) and an empty directive do not count. |
| `element` | `box`, `arrow` or `subgraph`. |
| `id` | The id the source writes. Always there for a box; for a subgraph, only when it has one (`subgraph Two words` has none); for an arrow, only when it is named (`e1@-->`). |
| `from`, `to` | An arrow only, both required: the ids of its two ends as written, a subgraph id included. |
| `start`, `end` | `line:column` of the first and last character of the text below, in the source of the diagram, counted as for code: from 1, both included, in Unicode code points. |
| Body | The source text of the element without what its attributes already name, escaped as a message, 1 to 10 000 UTF-16 code units once the escapes are undone, as for code. |

The body, per element:

- **box**: what follows its id (`[Review]`, `{q}`, `@{ shape: circle }`), where the source gives the label Mermaid
  draws, which is the last such place. A box that is only named has its id as text, at its first mention;
- **arrow**: the link between its ends (`-->`, `-->|yes|`, `-- yes -->`), without `e1@`. In `A & D --> E`, both
  arrows have the same link text and differ by `from`;
- **subgraph**: its title as written after its id (`[Group one]`), else what follows the word `subgraph`.

Leaving the id out of the body is what lets the search by text work: a text that held the id could never be found
once the id is gone.

A thread block is not valid, so it is listed as orphaned and never rewritten, when its diagram target has an
unknown, repeated or missing attribute, an unknown `element`, `from` or `to` on something else than an arrow, an
empty id, a rank or a position below 1, an end before the start, or an empty or too long text. Versions of the
Studio before this change read every diagram target that way, as they do for each kind they do not know. Reply,
Resolve, Reopen, marker repair and moves keep the element byte for byte; Delete removes it with its block.

## Finding the element again

On every read of the document, for an anchored thread with a diagram target, the host looks in the source of the
diagram of that rank between the markers, and nowhere else, among the elements of the same kind (`element`):

1. **By identity.** The element with the stored `id`; for an arrow without one, or whose id is gone, the arrows with
   the stored `from` and `to`. One match is the element, whatever its text and place now.
2. **By text.**
   - Several matches (parallel arrows) keep those with exactly the stored text. When none has it, the target is
     not found.
   - No match, or no stored id: a box or a subgraph is looked for by its exact text among all those of the diagram.
     An arrow is looked for the same way only when its stored text carries a label. A bare link (`-->`) names no
     arrow, so an arrow without a label whose end was renamed is not found.
3. **By position.** Among several with that text, the nearest to the stored start, in code points; of two at the same
   distance, the one after.
4. Otherwise the target is **not found**: also when the rank names no diagram, or one that is not a flowchart.

Nothing is drawn for this, and a read never rewrites the stored target. A thread with broken markers stays
orphaned with its reason, and its target is not looked for.

The four steps are also a rule of CFM 0.2. The code, the new SwRS on finding the element and the text of CFM 0.2 say
the same thing; once 0.2 is published, changing a step makes a new version of CFM.

## What changes, by area

### Core (`src/core/comments/`, pure)

- New `diagramTarget.ts`: the type `DiagramTarget`, its check, its reader and `findDiagramTarget`, on the model of
  `codeTarget.ts` and `imageTarget.ts`.
- New `flowchartSource.ts`: lists the elements of a flowchart source with kind, id or ends, text and position. It
  covers node shapes, quoted and Markdown labels, `@{…}`, `:::class`, `&`, chains, link labels in both forms, link
  ids, nested subgraphs and `;`. It skips `style`, `classDef`, `class`, `click`, `linkStyle`, `direction`,
  `accTitle` and `accDescr`. What it cannot read for certain gives no element, never a guess. Its work stays
  proportional to the source, also on hostile input. The host and the page share it. No dependency is added, and
  Mermaid is not loaded in the host.
- `inFileFormat.ts` (`serializeTarget`) and `inFileBlockRead.ts` (`readTarget`): the new kind, written and read.
- `inFileSource.ts`: `walk` counts the diagrams as it counts code blocks, only when a thread block holds a target.
  A new step beside `findTargets` finds each element, and lists the elements of one diagram once per read,
  however many threads name it.
- `findRetargetable` skips a thread with a diagram target, as it skips a picture target. Its markers may also hold
  a code block, and **Set target** on code would otherwise replace the diagram target.

### Host (`src/core/protocol/`, `src/session/features/`)

- `commentMessages.ts` (`PostedCommentThread`) and `documentComments.ts` (`postedTarget`): the page gets the rank and
  the element as found today, or `targetNotFound`. A lost element never makes a thread orphaned.
- `imageComments.ts` (`planImageRetarget`) refuses a stored target only when its kind is `code`, then reads it as a
  picture. It must refuse a diagram target too, with the shipped reason. `planCodeRetarget` refuses it as well.
- `comments.ts` (760 lines, limit 800) should need no change in this part.
- The messages from the page keep refusing a diagram target: create and Set target are the next change.

### Page (`src/page/modules/`)

A drawn flowchart is an `<img>` with an SVG data address: the page holds no box to highlight. The highlight is
therefore an overlay after the content, as for frames. The picture, its cache, the copy and the export do not
change.

- **Where the elements are.** New module `diagramElements.ts`: from the SVG Mermaid produced, it reads the area of
  each box and subgraph and the path of each arrow (its label included), in the units of the `viewBox`, whose origin
  is not 0. It ties each to its source element by the names Mermaid 12.4.1 writes in `data-id`:
  - a box: its id;
  - an arrow: its own id, else `L_<from>_<to>_<n>`, where `n` is 0 for the first arrow between the two ends, then 2,
    3 and so on;
  - a subgraph: its id, else `subGraph<n>`, where `n` is the number of subgraphs of the source closed by their `end`
    before it, those with an id included.

  An element that cannot be tied to exactly one source element (`_` in ids can make two names equal) counts as absent
  from the drawing. The geometry is read only for a diagram a thread targets, and kept with the drawing, so other
  pages do no more work than today.
- **Highlight.** A found element is highlighted in the colour of the other comments (mock, tab B): a box and a
  subgraph with the border of a frame, an arrow with a wide stroke along its path; dotted when resolved. It
  carries `data-okf-comment-thread`, as the others do: the page and the CFM pictures find it by this attribute. It
  follows the zoom, the width and a new drawing (theme, edit). While the diagram is being drawn, nothing shows.
- **Opening.** A click on the highlight, or Tab then Enter or Space, opens the thread, in reading and in edit mode. A
  box and a subgraph take the click on their whole area, an arrow on its stroke and its label. Where highlights
  overlap, the smaller is on top. A click elsewhere on the diagram does what it does today (reading mode: the
  source line; edit mode: the block editor).
- **Two threads on one element** (a file can hold them): the first takes the highlight and the other shows its badge
  beside the diagram, as for code.
- **Target not found.** The badge stands beside the diagram of the stored rank, else beside the first diagram between
  the markers, else on the block. The popover shows "Target not found: the commented element is no longer in this
  diagram." above the messages. The same badge and line show when the diagram fails to draw, or when the drawing
  holds no element for the one found in the source. The thread is not listed under Orphaned comments.
- **No highlight**: with comments hidden or turned off (REVIEW-027), and on the old side of a comparison card.
- `commentThreadData.ts` (`sanitize`) keeps a well-formed diagram target; `commentPlan.ts` gets a `diagram` entry
  beside `code` and `image`; `commentPopoverView.ts` the new line;
  `src/core/preview/styles/reviewCommentStyles.ts` the highlight styles.
- `imageRetarget.ts`: `editable` refuses a thread only when its target is of kind `code`, and `framable` then casts the
  target to a picture. A thread with a diagram target must take no frame, found or not. Check every other place
  that tests for one kind and assumes the other.
- Size limit of 800 lines (constitution 2): `commentCompose.ts` (783) and `commentThreads.ts` (776) are close to it.
  The new behaviour goes in new modules, not in the size baseline.

### Review skill (`skills/review/`)

- `scripts/comment.py`: `list` shows a diagram target (`target: diagram 1, box B, 2:19 to 2:26` and the text; an arrow
  as `arrow B to C`; a subgraph without an id as `subgraph`), with every attribute under `--json`. `reply` keeps
  it byte for byte.
- `SKILL.md`: CR-689 fills the file to its limit of 160 lines, and the limit is not raised. The part of "Comment
  syntax" from "A thread on a passage of a code block also holds" to the end of the picture paragraph is 29 lines.
  It is rewritten in 29 lines or fewer, with the diagram at its end, just before "Each message is a `<comment>`
  element":
  - what the three kinds share is said once, first: one `<target>` before the first message, it is not a message, never
    write or edit it even when you change what it names, the Studio finds the part again or tells the writer, and
    `comment.py list` shows it. The code and picture paragraphs each say this today;
  - the two examples stay as they are: tests look for their opening lines;
  - the picture sentence keeps the condition CR-689 gives it ("if the rule above allows it");
  - the diagram takes three or four lines and no fence: a `<target kind="diagram" …>` opening line in code style, then
    that it names a `box`, an `arrow` (its ends in `from` and `to`) or a `subgraph` of a Mermaid flowchart, the rank of
    the diagram between the markers, and the place and text of the element in its source.

  A draft of this wording took 28 lines, two of them slightly over 100 columns, so it fits.

### CFM specification, version 0.2 (`docs/cfm/`, `test/site/`)

Version 0.1 was published with 1.18.0 and says that it does not define a target on an element of a diagram. By the
version rule of `CONTRIBUTING.md` ("The CFM specification"), a new rule makes a new version and the old folder stays.

- `docs/cfm/0.1/` and `test/core/render/cfm-spec-examples/0.1.json` do not change, not by one byte.
- New `docs/cfm/0.2/`: a copy of 0.1 as it stands on the base, with its `files/` and `_schema/`, then:
  - every "0.1" that names the version becomes "0.2": the version line, "Where CFM 0.1 differs from GFM" (the heading,
    its mention and the table header), "CFM 0.1" and "CFM 0.1, Annotations module", and the list of what the version
    does not define;
  - "What a thread can be attached to" gains the row "A box, an arrow or a subgraph of a Mermaid flowchart": "The
    markers around the diagram, and a `target` of kind `diagram`";
  - after the example of a whole diagram (25), a part "An element of a diagram" gives the rules of "The format"
    above, without the names of the Studio's files: what a flowchart, an element and the label of an arrow are, the
    attributes, the rank and what counts in it, the body per element, the positions and the limits. It says that the
    three words serve every diagram type, with the examples of "Words", and that 0.2 defines targets on Mermaid
    flowcharts only. The `target` stands before the first message, at most once, as the other targets;
  - the same part states, as a rule for every tool, how the element is found: the four steps of "Finding the element
    again", in that order, in the source of the diagram of that rank only and among the elements of the same kind,
    with the case of an arrow (its ends, then its link text only when it carries a label), the distance in code points
    and the tie that goes to the one after. An element that is not found leaves the thread valid, on the whole
    diagram. What a tool shows then is its own behaviour: the badge and the words "Target not found" are not in CFM.
    The rule says that it is for diagram elements only;
  - a new example 26 follows: the box of "The format" above, with the result "the box "Review" of the diagram is
    highlighted, with an open thread from Ada." The examples after it move by one, to 64;
  - the list of what the version does not define ("The first three things that version …") keeps three entries: a
    target on an element of any other diagram; a thread on an image from the web; and how a tool finds a passage of
    code again once the code above it has changed.
- New `test/core/render/cfm-spec-examples/0.2.json`: the results of 0.1 renumbered, plus example 26 with its diagram
  target. `cfmSpecExamples.test.ts` compares that target (rank, element, id, start, end, text) and checks that the
  element is found.
- `test/site/cfmSource.ts` holds the heading "Where CFM 0.1 differs from GFM" as a constant. It must accept the heading
  of each version, or the differences of 0.2 are no longer read and their check passes on nothing.
- `test/site/cfmCapture.ts`: the picture of example 26 is taken once the highlight is over the drawn box, with its
  thread open. The build stops, naming the example, when the element has no highlight; a badge does not count.
- `test/site/cfmSpec.browser.test.ts`: its last example (`#example-63`) follows the number of examples, and it also
  checks that `cfm/0.1/` is still written and names `cfm/` as the latest.
- The site then publishes 0.2 at `cfm/` and `cfm/0.2/`, and keeps `cfm/0.1/`. The build takes the pictures of both
  versions: about one more minute in the job `viewer-graph` (5 minutes 26 on `main` on 2026-12-25, of which 61 seconds
  for the pages of 0.1; its limit is 15 minutes). No CI job is added or changed.

## Requirements

Read `requirements/guidelines/requirements.guidelines.md` and `project.guidelines.md` ("During a change") first.

- **No approved requirement changes.** The new SwRS derive from `StRS-MDOKFSTUDIO-REVIEW-002`, and only its generated
  fields and links move. The text the owner approved for it (answers 15 and 20) belongs to the next change: do not
  write it here.
- **New SwRS** (`okfreq new … --lifecycle proposed`, scope `review`): the diagram target format; finding the element
  again; its highlight, which opens the thread; target not found or not drawn. The first two also derive from
  `StRS-MDOKFSTUDIO-REVIEW-005`, as `REVIEW-057` and `-058` do.
- **SwRS to update**:
  - `REVIEW-010` (what opens a popover, and the not-found line of S3), `-027` (the marks that hide), `-047` (posted,
    never orphaned), `-057` S2 (the known kinds), `-064` and `-075` (a thread with a diagram target takes no code
    passage and no frame);
  - `REVIEW-080`: a scenario for a diagram target, and its title and statement, which say "code or picture target". The
    two lines that quote that title change with it: the "Detail" of `REVIEW-053` and the step of
    `StRS-MDOKFSTUDIO-REVIEW-008` (`proposed`, so no approval is needed);
  - `DELIV-013` S1 names `cfm/0.2/` beside `cfm/0.1/`;
  - `DELIV-038`: its statement and S1 say "the latest version", while the tests render the examples of every version.
    They become "every version";
  - `DELIV-040` S1 adds the element of a diagram without a highlight to what stops the build.

  `REVIEW-058` S4, `-066`, `DELIV-039` and `DELIV-041` stay true. Check every SwRS whose `@implements_req` sits in a
  touched function.
- `just requirements-update`, and a dated entry in `requirements/tiers/log.md`.

## Documentation

- `docs/user/review-comments.md`: a section on a thread about an element of a flowchart (the example above, how the
  element is found again, "Target not found", an older Studio lists it as orphaned), and the sentence that says a
  diagram only gets a badge. It does not say how to pick an element, which the next change adds.
- Writing skill `skills/writing-for-markdown-okf-schema-studio/` (constitution 6): `SKILL.md` has 178 lines and its test
  accepts 179. The Review row and the paragraph of "Review threads" name the diagram element inside their present lines,
  so no line is added and the limit is not raised. The example goes in `references/examples.md`, after the picture one.
- `.agents/glossary/common.md`: "Comment target" and "Comment target not found" gain the diagram element; new term
  "Diagram element".
- `CHANGELOG.md`, `## Unreleased`: one `feat` line: the preview shows a thread on an element of a Mermaid flowchart,
  and CFM 0.2 defines it. It does not promise picking.

## Out of scope

- For `pick-an-element-of-a-flowchart`: the hover outline, the click that picks, **Comment**, creating the thread, **Set
  target**, following an element while the box is open, the rule that picking is for reading mode only, the approved
  change of `StRS-MDOKFSTUDIO-REVIEW-002`, the user documentation of picking, the visual scenarios and the real VS Code
  tests.
- Other Mermaid types, PlantUML, charts, draw.io, Excalidraw and diagram files (follow-up, answer 16).
- Several elements in one thread; a comment on a part of a label.
- Any other change of CFM between 0.1 and 0.2, a rule for finding a passage of code again included.
- Changing the source, the drawing or the source panel of a diagram.

## Evidence

Checks on shipped files read them at the head under test, never a copy. A prepared text is used only for a broken
input, and named as such. The ids are those of the specification before the split: C5 to C7, C10, C14, C15, C17, C19
and C20 went to the next change and are not reused here.

- **C1** Format (`test/core/comments/diagramTarget.test.ts`): a box, an arrow with and without its own id, and a
  subgraph with and without id read back as written, with LF and CRLF, and with `-->`, `</target>`, `&`, `"` and an
  emoji in labels. Each broken form of "The format" (prepared texts) makes the block not valid.
- **C2** Source reader: the elements, texts and positions of samples covering each syntax named for
  `flowchartSource.ts`. In Chromium, the boxes, arrows and subgraphs it lists are those the locked Mermaid (12.4.1
  today) draws, for the same samples and for every flowchart of `test/visual/fixtures/`. The samples hold subgraphs
  without an id, alone, nested and beside named ones, each tied to its own source element. A syntax the reader cannot
  read gives no element.
- **C3** Cost (a new file, `test/core/comments/flowchartSourceCost.test.ts`, on the model of
  `test/core/comments/inFileReadCost.test.ts`): counted, with no clock. On long hostile sources, the characters read
  per character of source do not grow when the source doubles, and a read lists the elements of one diagram as often
  for 40 threads as for 2. Each test also asserts the result and that something was counted.
- **C4** Finding, one case each:
  - moved line; changed label with the same id; renamed box with the same label; two identical labels (nearest, then
    the one after); a subgraph without id whose line moved;
  - parallel arrows told apart by text, then by position; parallel arrows whose text changed (not found);
  - renamed arrow end: with a label in each form (found), with two arrows of that label (nearest, then the one after),
    and with a bare link (not found);
  - deleted element; diagram turned into a sequence diagram; the same element in another diagram (never taken); rank 2 in
    a list holding a code block and two diagrams of different kinds.

  Every step and every "not found" case of the rule in `docs/cfm/0.2/index.md` has its case here.
- **C8** Highlight, in Chromium on the real page (`test/page/diagramElementsInChromium.test.ts`):
  - the highlight is within 1.5 CSS pixels of the drawn box, arrow and subgraph, at 70 %, 100 % and 200 % zoom and with a
    `:width:`, a subgraph without id included;
  - open and resolved, overlapping (the smaller on top), two threads on one element;
  - a click, and Tab then Enter, open the thread in reading and in edit mode; in edit mode a click beside the highlight
    still opens the block editor;
  - it is still in place after a theme change, an edit of the diagram and a zoom, and gone with comments hidden;
  - the content, the Markdown copy and the HTML export are the same as without the thread's target;
  - a picture of a highlighted box, arrow and subgraph, in light and dark, is compared with
    `prototypes/01-pick-element/index.html`, tab B, and differences are named in the PR.
- **C9** Not found (`test/page/modules/`, `test/session/`): badge place, popover line and no Orphaned entry, for a deleted
  element, a missing diagram, a diagram that fails to draw, and an element absent from the drawing.
- **C11** Writes keep the target byte for byte: Reply, Resolve, Reopen and marker repair; Delete removes it.
- **C12** Review skill (`test/build/test_review_skill.py`): `list`, `list --json` and `reply` on a diagram target, for a
  box, an arrow and a subgraph without id. `SKILL.md` names the diagram target and says never to write or edit it; it
  has at most 160 lines, and the limit in the test and in `REVIEW-054` is still 160.
- **C13** Shipped examples: the diagram examples of `docs/user/review-comments.md` and `references/examples.md` are valid
  threads whose element is found (`test/core/render/writingSkill.test.ts`). `MAX_SKILL_LINES` does not change.
- **C16** No cost elsewhere: a page of flowcharts with no diagram target reads no geometry and lays out no SVG more than
  before (counted in Chromium); the tests of `REVIEW-043`, `-044` and `-051` still pass.
- **C18** `just check` before the push, then green CI at the same commit (or `just preflight`).
- **C21** CFM 0.2 (`cfmSpecExamples.test.ts`): every example of 0.1 and of 0.2 gives its stated result, the target of
  example 26 is the stated one and is found, and each of the three differences from GFM is read from the table of both
  versions. `git diff origin/main -- docs/cfm/0.1 test/core/render/cfm-spec-examples/0.1.json` is empty, and the diff
  between the two `index.md` holds only the changes listed above. Read side by side, the rule of
  `docs/cfm/0.2/index.md`, the new SwRS and the code give the same steps in the same order, the labelled arrow
  included. The list of what 0.2 does not define still names finding a passage of code again.
- **C22** CFM pages (`test/site/cfmSpec.browser.test.ts`, job `viewer-graph`): `cfm/` and `cfm/0.2/` show 0.2, `cfm/0.1/`
  is kept and names the latest. The picture of example 26 shows the box "Review" highlighted and its thread open; it is
  looked at by eye and joined to the evidence. A stated element that is not highlighted fails, naming the example.
- **C23** Requirements: `just requirements-lint` passes, each new or changed SwRS has its source and test markers, no text
  still quotes the old title of `REVIEW-080`, and the diff of `StRS-MDOKFSTUDIO-REVIEW-002` and `-005` holds generated
  fields and links only.
- **C24** A thread with a diagram target is not taken for another kind: with a code block and a picture also between its
  markers, target found and not found, the page offers no **Set target**, no grip and no frame, and the host refuses a
  code and a picture retarget with the document unchanged. A create or retarget message that carries a diagram target
  is still dropped.

## Questions for the Chief of Staff

None. Answers 23 to 26 settle the critic's points.
