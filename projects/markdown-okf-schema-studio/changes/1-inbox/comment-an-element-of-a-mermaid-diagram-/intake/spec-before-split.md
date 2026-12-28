# Comment an element of Mermaid sequence, class, state and ER diagrams

Short name: `diagram-elements`. Repository: `markdown-okf-schema-studio`. Destination: batch-16, release 1.19.0.
Order: after CR-717 (`upgrade-mermaid-13-and-test-electron-4`), whose branch is the base of this one; the
PlantUML half, `comment-an-element-of-a-plantuml-box-and`, is stacked on this one.
Code read at `origin/main` `1b846272`, before CR-717, with Mermaid 12.4.1 installed.

Requirement ids are shortened: `REVIEW-NNN` is `SwRS-MDOKFSTUDIO-REVIEW-NNN`, `DIAG-NNN` is
`SwRS-MDOKFSTUDIO-DIAG-NNN`. Q1 to Q13 are the answers `diagram-elements-Q1` to `-Q13`, listed in "Decisions".

## Goal

Today a reviewer can comment one box, arrow or subgraph of a Mermaid flowchart written in the document (CR-696,
CR-698). On a sequence, class, state or ER diagram, and on any diagram kept in a `.mmd` file, only the whole
diagram can be commented.

After this change, the reviewer points at a participant, a message, a class, a relation, a state, a transition,
an entity or a group, clicks it, presses **Comment** and saves, exactly as on a flowchart. It works for a
diagram in a fence, in a directive or in a `.mmd` file, flowcharts in a `.mmd` file included. The source of the
diagram is never altered, and a `.mmd` file is never written.

## Decisions

1. Q1: the elements of Mermaid and PlantUML diagrams can be commented. This change delivers Mermaid.
2. Q2: diagrams kept in their own file are included. Here: `.mmd` files, for the four new types and flowcharts.
3. Q3: the box-and-arrow types only. Here: sequence, class, state and ER. Every other Mermaid type keeps the
   comment on the whole diagram. PlantUML sequence, class, state, component, use case and deployment belong to
   the next change.
4. Q4: both engines ship in 1.19.0.
5. Q5: the `alt`, `loop` and `opt` blocks of a sequence diagram are not targets. The messages inside them are.
   Groups are frames such as `box`, `namespace` and a composite state (`package` is PlantUML's).
6. Q6: notes are not targets.
7. Q7: an element that is not written in the diagram's own source (`!include`, a PlantUML macro) is not
   pickable; the comment goes on the whole diagram. This concerns the PlantUML change; nothing to do here.
8. Q8: the owner approved the new sentence of `StRS-MDOKFSTUDIO-REVIEW-002` on 2026-12-27 ("Requirements").
9. Q9: two stacked changes, Mermaid after CR-717, then PlantUML.
10. Q10: in reading mode, a click on an element of a `.mmd` diagram picks it. A click beside every element, or a
    Ctrl or Cmd click, still opens the file.
11. Q11: a reworded message among several between the same two ends is "Target not found". The reviewer uses
    **Set target**.
12. Q12: the owner approved the new option of REVIEW-091 in path S1, step 1 of `StRS-MDOKFSTUDIO-REVIEW-002` on
    2026-12-27 ("Requirements").
13. Q13: a diagram file counts in the rank, also when it cannot be read. The stored text is the one of "Stored
    text". `[*]`, the regions of a concurrent state and a `box` without title or colour are not pickable. Both
    drawings of a participant can be clicked and are highlighted.

From the intent: the targets, gestures and states are those of flowcharts (`box`, `arrow`, `subgraph` for any
group, one element per thread, picking in reading mode only, **Set target**, "Target not found"). CFM 0.2 is not
published yet, so the types are added to it, without a new version.

## What an element is, by type

The words stored in a thread stay `box`, `arrow` and `subgraph`, and `<target kind="diagram">` gets no new
attribute. `flowchart`, `graph` and `flowchart-elk` keep their shipped rules.

| Type (first statement) | `box` | `arrow` | `subgraph` |
| --- | --- | --- | --- |
| `sequenceDiagram` | a participant or an actor, declared or only named by a message | a message, to oneself or inside an `alt`, `loop` or `opt` block included | a `box` frame; it has no id |
| `classDiagram`, `classDiagram-v2` | a class; a click on one of its members picks the class | a relation | a `namespace` |
| `stateDiagram`, `stateDiagram-v2` | a simple state | a transition | a composite state, which is not also a box |
| `erDiagram` | an entity; a click on one of its attributes picks the entity | a relationship | a `subgraph`, which the parser of 12.4.1 accepts (to check on 13) |

**Stored text** (Q13). It must be one run of the source, since `start` and `end` are its first and last
characters:

- a box: the text that gives its drawn label, without its id (`as Alice`, `["Living being"]`, `: Waiting for a
  reply`); without such a text, its id at its first mention;
- an arrow: its label with the colon (`: Hello`); without a label, the link between its ends (`-->`,
  `||--o{`), cardinalities included. `from` and `to` are the ends in the order the source writes them;
- a group: its title when it is written apart from its id, else what follows its keyword.

The kind of a labelled arrow (`->>` or `-->>`) is therefore not stored.

For `Alice->>Bob: Hello`, indented by two spaces, on line 4 of the source:

```text
<target kind="diagram" diagram="1" element="arrow" from="Alice" to="Bob" start="4:14" end="4:20">
: Hello
</target>
```

**Finding it again** follows the shipped rule (REVIEW-088): id or ends, then exact text, then nearest position.
"An arrow carries a label" is said by each type: in the four new ones, its stored text starts with a colon. A
message whose text changed is found when it is the only one between its two ends. It is "Target not found" when
these ends carry several messages (Q11): the nearest message is never taken instead.

**Never an element** (Q5, Q6, Q13): notes, `alt` / `loop` / `opt` and the other blocks of a sequence, activation
bars, lifelines, titles, the start and end points `[*]` of a state diagram, the regions of a concurrent state, and
a `box` without colour or title. A transition from or to `[*]` is an arrow, with `[*]` as its end.

## What changes, by area

### Reading the sources (`src/core/comments/`)

- One entry point chooses the reader from the first statement and returns the shape `readFlowchart` returns today.
  It replaces the direct calls of `inFileSource.ts` (`findElements`), `diagramPassage.ts` and `diagramHit.ts`. The
  host and the page use the same one.
- One new pure module per type. `flowchartSource.ts` (544 lines) keeps flowcharts; what the readers share (front
  matter, `%%` comments and `%%{...}%%` blanked with their offsets kept, positions) is not written twice.
- A source that a reader cannot read in full gives no element at all, never a guess. Valid statements that make
  no element (`note`, `title`, `style`, `classDef`, `direction`, `autonumber`, `accTitle`...) do not make a source
  unreadable.
- Reading costs a time that grows with the length of the source, not faster, also on hostile sources. The limit
  on the number of links is the one that holds after CR-717.
- `diagramTarget.ts`: `linkHasLabel` is flowchart syntax; the label test comes from the type of the diagram.

### Diagrams in a file (host: `src/core/comments/`, `src/session/features/`)

The forms are those that draw a `.mmd` file today: `{mermaid} path`, an image link alone in its paragraph, and the
picture of `{figure}` or `{image}`.

- **The thread stays in the Markdown document**: markers around the block that names the file, and the thread
  block. Positions count in the text of the file, as its "Diagram source" panel shows it, from its first line.
- **Rank** (Q13). A diagram file now counts among the diagrams between the markers, whatever its kind and also when
  it cannot be read, so that a rank keeps its meaning. An empty directive still does not count. Every place that
  counts must agree: `writtenDiagram` and `walk` (`inFileSource.ts`), `diagramsBeforeMarker` (`shownCode.ts`),
  `diagramsIn` and `diagramsBetween` (`diagramElements.ts`). A refused file and an empty directive are both drawn
  as `.myst-diagram-file-error` (`diagramFigures.ts`): the page must be able to tell them apart. A thread written
  with an unreleased build around both a file and a diagram of the document can then point to another diagram; the
  PR says so.
- **Reading the file.** The host reads it under the rules of the render (`diagramFiles.ts`: allowed folders, size,
  include budget) and nowhere else. `postedDocumentThreads`, `standsOnElement` and `planDiagramRetarget`
  (`documentComments.ts`) are given the text of the document alone today, and need the files too. A file the
  render refuses gives no element: the thread stays on the diagram with "Target not found".
- **A changed file.** The preview already renders again when the file changes. The threads must then be posted
  again from the new text. `readThreadSource` keeps its results by the text of the document alone
  (`recentReads`): an unchanged document must not bring back the elements of the old file.
- **The file changed while the comment box was open.** Same outcomes as for a diagram of the document
  (REVIEW-084): an element that only moved is followed; one whose text, id or ends changed is a conflict,
  nothing is written, the typed text is kept and the shipped alert shows. `diagramPassage.ts` looks for the source
  in the lines of the old and the new document. A file needs its own way: the text the page was drawn from,
  against the text at the save.
- **Whole-diagram threads.** Markers around one diagram file and nothing else count as wrapping one diagram
  (`loneDiagram`), so **Set target** can narrow such a thread.

### Page (`src/page/modules/`)

- **`diagramElements.ts`**: finds the elements of the four types in the drawings of Mermaid 13. **Before any
  code**, the names and the markup are read on the version CR-717 locks, for each type. There are two hints, and
  they are hints only: the probe of 12.4.1 (participants with `data-id`; class, state and ER nodes with ids, their
  edges with `data-id`), and the markup of 13 in the specification of CR-717 (`g.node[data-id]`,
  `g.cluster[data-id]`, `g.edge[data-id]`, `g.edgeLabel[data-id]`), described there for boxes, subgraphs and
  arrows without saying that the four new types follow it. An element that cannot be tied to one source element is
  not picked.
- **Participants are drawn twice** in 12.4.1, above and below the lifelines (`mirrorActors`; to check on 13).
  Today a name carried by two drawn elements ties to none (`byName`), so no participant could be picked. Both
  drawings are the same element (Q13): either one can be clicked, and the highlight is on both.
- **`diagramHit.ts`**: `sourceOf` looks for the source panel among the siblings of the diagram. For a file, the
  panel follows the link around the diagram. `elementQuote` writes flowchart words (`subgraph`): the comment box
  must quote each type as its source writes it, for example `Alice->>Bob: Hello` or `namespace Shapes`.
- **`DIAGRAM`** (`diagramElements.ts`) excludes diagram files today; they are now included for picking,
  highlights, badges and the rank.
- **Click on a diagram file, in reading mode** (Q10; `press` in `diagramPick.ts`). The diagram is a link that opens
  its file.
  - A plain click on an element picks it, or opens its thread, and does not open the file. As on a flowchart, a
    pick still reveals the source line of the block.
  - A click beside every element, a Ctrl or Cmd click, and any click where no comment is offered (comments hidden
    or off, read-only) open the file.
  - Two things in the code go against this today: `press` treats a Ctrl or Cmd click as a plain one, and a
    highlight stands above the link, so a Ctrl or Cmd click on a highlight must be made to open the file.
  - Edit mode does not change: a plain click opens the block editor, and a saved highlight opens its thread.
- The priority order (box, arrow, innermost subgraph), the 6-pixel reach, the outline, **Comment**, **Set
  target**, the badge and every text stay those of flowcharts.
- Size limit of 800 lines: `commentCompose.ts` (792), `commentThreads.ts` (788) and
  `src/session/features/comments.ts` (762) are close to it. New behaviour goes in other modules and the size
  baseline does not grow.

### Still not offered

Every other Mermaid type, every other diagram kind, included content (a diagram file named by an included
document too), the old side of a comparison, edit mode, a diagram that failed to draw, a preview that cannot write.

## Requirements

Read `requirements/guidelines/requirements.guidelines.md` and `project.guidelines.md` ("During a change") first.

- **Approved StRS**, `StRS-MDOKFSTUDIO-REVIEW-002`. Two authored texts change, word for word, and no other:
  - in "Rationale and constraints", the line that starts with "Selections in diagrams" (Q8):

    > Selections in diagrams, math, the properties table and open editors offer no comment; picking a box, an arrow
    > or a group of a Mermaid or PlantUML box-and-arrow diagram comments on that element, and a selection inside one
    > code block comments on that exact passage, the source left unchanged in both cases.

  - in "Main paths", path S1, step 1, the text of the option `SwRS-MDOKFSTUDIO-REVIEW-091 (nominal)` (Q12):

    > the reader clicks a box, an arrow or a group of a Mermaid or PlantUML box-and-arrow diagram, and a Comment
    > button appears beside it

  `approved_by` and `approved_at` are set again, and the PR lists both texts under "Approved requirements
  changed". Both name PlantUML, which only the next change delivers: the PR says so.
- **`StRS-MDOKFSTUDIO-DIAG-007`** (proposed, not approved): path S3, step 1 says that the file opens when the
  writer clicks the diagram. It gets the case of an element of a Mermaid file.
- **SwRS to update**: REVIEW-087 (S4, rank; S5, line 1 in a file), -088 (types, label, S5, S6, S7), -089 and -090
  (types, files, participants drawn twice), -091 (S1, and S4, which refuses other types and files), -092, and
  DIAG-036 (its normative sentence, repeated in `description`, and S1: a click on a diagram file opens the file,
  in every case today). Where they say "flowchart", also REVIEW-010, -012, -014, -015, -027, -062, -064, -076,
  -084 and -085. A new SwRS is made with `okfreq new` only where none of these fits.
- `just requirements-update`, and a dated entry in `requirements/tiers/log.md`.

## Documentation

- `docs/cfm/0.2/index.md`: the table row "A box, an arrow or a subgraph of a Mermaid flowchart"; the section "An
  element of a diagram" (the types and what is an element in each, the source of a diagram file, the label and
  the text by type, the rank rule, step 4 of the finding rule); one new example on a message of a sequence
  diagram, with its result in `test/core/render/cfm-spec-examples/0.2.json`. The version stays "0.2, draft".
  `docs/cfm/0.1/` does not change.
- `docs/user/review-comments.md`: the section "Comments on an element of a flowchart" and the mentions of
  flowcharts and diagram files elsewhere in the page. A link to a changed heading is corrected.
- `docs/user/mermaid.md`, "Clicks": what a click does on an element of a diagram file.
- `skills/writing-for-markdown-okf-schema-studio/`: the Review row of `SKILL.md` and the element example of
  `references/examples.md`. `skills/review/SKILL.md`: the paragraph on `<target kind="diagram">`, with the
  positions that count in the file; it is at its limit of 160 lines, so it is reworded, not extended.
- `.agents/glossary/common.md`: "Diagram element".
- `CHANGELOG.md`, `## Unreleased`: one `feat` line.

## Out of scope

- PlantUML, and `!include` or macros (next change); draw.io, Excalidraw, charts and every other Mermaid type.
- Notes and `alt` / `loop` / `opt` blocks as targets; one member of a class or one attribute of an entity.
- Several elements in one thread, a second thread on one element, picking in edit mode or with the keyboard.
- Writing in a `.mmd` file, or showing threads when that file is opened alone.
- Changing how a diagram is drawn; a new CFM version; a feature clip.

## Evidence

Checks on shipped files read them at the head under test, never a copy. "Chromium" is the real page bundle in
the headless browser of `test/page/`, with the Mermaid version that CR-717 locks.

- **C1**: Chromium, for each of the four types, on samples of every written form and on the visual fixtures: the
  boxes, arrows and groups listed from the source are those Mermaid draws, one for one, apart from the parts that
  "Never an element" names. The test fails when a sample lists no element. The flowchart samples still pass,
  unchanged.
- **C2**: `test/core/comments/`: for each type, the element, id, ends, text and positions of each form of the
  table; front matter, comments and statements that make no element; a source of another type or an unreadable
  one gives no element; what "Never an element" names is not listed, and a transition from or to `[*]` is.
- **C3**: `test/core/comments/`: finding again, for each type: a renamed label, a renamed id, a renamed end with
  and without a label, a deleted element, repeated messages with the same text, a reworded message alone between
  its ends (found), and a reworded message among several between the same ends (not found).
- **C4**: cost: for each type, the characters read per character of source do not grow with the source, on
  hostile shapes too (model: `flowchartSourceCost.test.ts`).
- **C5**: Chromium: for each type, a box, an arrow, an arrow label and a group are outlined within 1.5 CSS pixels
  of the drawn element, picked, commented by the button and by the shortcut, and highlighted once saved. A
  message inside `alt` is picked; a click on the `alt` frame, on a note or on `[*]` offers nothing. Either drawing
  of a participant picks it, and once saved both are highlighted and each opens the thread. The box quotes the
  source of the element.
- **C6**: `test/session/`: create and **Set target** for each type: only the markers and the thread block are
  written, no byte of the diagram changes, one undo removes it, and each refusal leaves the document byte for
  byte with its shipped text.
- **C7**: `test/session/`, a `.mmd` file by each of its three forms, flowchart included: the create writes in the
  Markdown document only and the file keeps its bytes; a thread on the whole diagram takes a target; the file
  changed on disk with the document unchanged posts the new place of the element, then "Target not found" when it
  is deleted; a missing file, a refused one and one over the budget give "Target not found" and no error.
- **C8**: `test/session/`: the file changed while the box was open: an element that moved is saved at its new
  place; a changed text, id or end is a conflict that keeps the typed text.
- **C9**: rank, on the page and in the host, with the same result: a file before, between and after diagrams of
  the document, a file of another kind, a refused file and an empty directive, between the markers and before
  the start marker.
- **C10**: Chromium, a click on a `.mmd` diagram: on an element without a thread, on a highlight and beside every
  element, plain and with Ctrl or Cmd, in reading and edit mode, with comments on, hidden and off. Each click does
  the one thing that "Click on a diagram file" states. `test/page/diagramFileClick.test.ts` keeps its cases. The
  PR says why for any changed assertion; the test of `test/page/diagramPickInChromium.test.ts` that expects
  nothing on a diagram file is one.
- **C11**: Chromium: every case of "Still not offered" shows no outline and no button, for another Mermaid type
  and for included content that names a `.mmd` file too. The Markdown copy and the HTML export hold no overlay.
- **C12**: real VS Code (`test/integration/realInput/`, called from `run.ts`): with the mouse, comment a message
  of a sequence diagram and a box of a flowchart in a `.mmd` file; the file does not open; the document holds the
  target; one undo removes it; an edit of the `.mmd` file moves the highlight, and a deletion shows the badge.
  `gh workflow run ci.yml --ref <branch> -f heavy=true` is green before the PR is ready.
- **C13**: visual, light and dark: a highlighted and a picked element for each type, and one in a `.mmd` file. The
  pictures are in the PR, next to those of the flowchart, which they must match in look.
- **C14**: `cfmSpecExamples.test.ts` and `writingSkill.test.ts` pass with the new example and texts; `docs/cfm/0.1/`
  has no change.
- **C15**: `just requirements-lint` passes; the two texts of `StRS-MDOKFSTUDIO-REVIEW-002` are word for word the
  ones above, and no other authored text of it changed; each changed SwRS has its source and test markers.
- **C16**: threads on flowcharts written in the document, stored before this change, still find their element
  (the shipped tests of CR-696 and CR-698 pass; only an assertion on the rank or on a refused type may change,
  and the PR says why).
- **C17**: `just check` before the push, then green CI at the same commit, or `just preflight`.

## Questions for the Chief of Staff

None open. The seven questions of the first version are answered by Q10 to Q13.
