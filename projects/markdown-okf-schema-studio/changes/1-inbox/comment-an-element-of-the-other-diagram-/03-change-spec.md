# Comment an element of Mermaid sequence, class, state and ER diagrams

Short name: `diagram-elements`. Repository: `markdown-okf-schema-studio`. Destination: batch-16, release 1.19.0.
Order: after CR-717 (`upgrade-mermaid-13-and-test-electron-4`), whose branch is the base of this one. Two changes are
stacked on this one, in this order: `comment-an-element-of-a-mermaid-diagram-` (diagrams kept in a `.mmd` file), then
`comment-an-element-of-a-plantuml-box-and` (PlantUML).
Code read at `origin/main` `f341e193`, before CR-717. Drawings read with the command line of Mermaid 13.0.0.

Requirement ids are shortened: `REVIEW-NNN` is `SwRS-MDOKFSTUDIO-REVIEW-NNN`. Q1 to Q18 are the answers
`diagram-elements-Q1` to `-Q18`, listed in "Decisions".

## Goal

Today a reviewer can comment one box, arrow or subgraph of a Mermaid flowchart written in the document (CR-696,
CR-698). On a sequence, class, state or ER diagram, only the whole diagram can be commented.

After this change, the reviewer points at a participant, a message, a class, a relation, a state, a transition, an
entity or a group, clicks it, presses **Comment** and saves, exactly as on a flowchart. It works for a diagram
written in the document, in a fence or in a directive. The source of the diagram is never altered.

## Decisions

1. Q1: the elements of Mermaid and PlantUML diagrams can be commented. This change delivers Mermaid.
2. Q2: diagrams kept in their own file are included. Q17 moves them to the next change.
3. Q3: the box-and-arrow types only. Here: sequence, class, state and ER. Every other Mermaid type keeps the comment
   on the whole diagram. PlantUML sequence, class, state, component, use case and deployment belong to the PlantUML
   change.
4. Q4: both engines ship in 1.19.0.
5. Q5: the `alt`, `loop` and `opt` blocks of a sequence diagram are not targets. The messages inside them are. Groups
   are frames such as `box`, `namespace` and a composite state (`package` is PlantUML's).
6. Q6: notes are not targets.
7. Q7: an element that is not written in the diagram's own source (`!include`, a PlantUML macro) is not pickable; the
   comment goes on the whole diagram. This concerns the PlantUML change; nothing to do here.
8. Q8 and Q14: the new sentence of `StRS-MDOKFSTUDIO-REVIEW-002`, approved by the owner, is written here with "a
   Mermaid box-and-arrow diagram" ("Requirements"). The PlantUML change puts in "a Mermaid or PlantUML
   box-and-arrow diagram".
9. Q9: stacked changes, Mermaid after CR-717, then PlantUML. Q17 puts the diagram files between the two.
10. Q10: a click on an element of a `.mmd` diagram picks it. It leaves this change with the diagram files (Q17).
11. Q11: a reworded message among several between the same two ends is "Target not found". The reviewer uses **Set
    target**.
12. Q12 and Q14: the new option of REVIEW-091 in path S1, step 1 of `StRS-MDOKFSTUDIO-REVIEW-002`, approved by the
    owner, is written here with "a Mermaid box-and-arrow diagram" ("Requirements").
13. Q13: the stored text is the one of "Stored text". `[*]`, the regions of a concurrent state and a `box` without
    title or colour are not pickable. Both drawings of a participant can be clicked and are highlighted. The part of
    Q13 on the rank of a diagram file leaves with the files (Q17).
14. Q15: an element that cannot be tied to its source on Mermaid 13 (a sequence `box` frame, an ER `subgraph`) is
    not pickable in that type. The table below, the documentation and the evidence then say so, the coder reports it
    before coding the rest, and the rest ships.
15. Q16: 1.19.0 waits for Mermaid 13, then for these changes. Splitting test-electron out of CR-717 does not move
    them.
16. Q17: this change keeps the four new types written in the document. Diagram files, their rank and the click on a
    file are the next change's.
17. From the PlantUML grill (`plantuml-elements-Q2`): the `<<choice>>`, `<<fork>>` and `<<join>>` points of a state
    diagram are not pickable. The arrows to them are.
18. Spec critic, finding 6: a diagram of any type with more than 500 arrows offers no element, as flowcharts today.
19. Q18: the interface circle of a class diagram (`bar` in `bar ()-- foo`) is not pickable. Its link to `foo` is.

From the intent: the targets, gestures and states are those of flowcharts (`box`, `arrow`, `subgraph` for any group,
one element per thread, picking in reading mode only, **Set target**, "Target not found"). CFM 0.2 is not published
yet, so the types are added to it, without a new version.

## What an element is, by type

The words stored in a thread stay `box`, `arrow` and `subgraph`, and `<target kind="diagram">` gets no new
attribute. `flowchart`, `graph` and `flowchart-elk` keep their shipped rules.

| Type (first statement) | `box` | `arrow` | `subgraph` |
| --- | --- | --- | --- |
| `sequenceDiagram` | a participant or an actor, declared or only named by a message | a message, to oneself or inside an `alt`, `loop` or `opt` block included | a `box` frame with a title or a colour; it has no id (Q15) |
| `classDiagram`, `classDiagram-v2` | a class; a click on one of its members picks the class | a relation, the link of an interface circle included (Q18) | a `namespace` |
| `stateDiagram`, `stateDiagram-v2` | a simple state | a transition | a composite state, which is not also a box |
| `erDiagram` | an entity; a click on one of its attributes picks the entity | a relationship | a `subgraph` (Q15) |

**Stored text** (Q13). It must be one run of the source, since `start` and `end` are its first and last characters:

- a box: the text that gives its drawn label, without its id (`as Alice`, `["Living being"]`, `: Waiting for a
  reply`); without such a text, its id at its first mention;
- an arrow: its label with the colon (`: Hello`); without a label, the link between its ends (`-->`, `||--o{`),
  cardinalities included. `from` and `to` are the ends in the order the source writes them;
- a group: its title when it is written apart from its id, else what follows its keyword.

The kind of a labelled arrow (`->>` or `-->>`) is therefore not stored.

For `Alice->>Bob: Hello`, indented by two spaces, on line 4 of the source:

```text
<target kind="diagram" diagram="1" element="arrow" from="Alice" to="Bob" start="4:14" end="4:20">
: Hello
</target>
```

**Finding it again** follows the shipped rule (REVIEW-088): id or ends, then exact text, then nearest position. "An
arrow carries a label" is said by each type: in the four new ones, its stored text starts with a colon. A message
whose text changed is found when it is the only one between its two ends. It is "Target not found" when these ends
carry several messages (Q11): the nearest message is never taken instead.

**Never an element**: notes and the links that tie them; `alt` / `loop` / `opt` and the other blocks of a sequence;
activation bars, lifelines and titles; in a state diagram, the start and end points `[*]`, the `<<choice>>`,
`<<fork>>` and `<<join>>` points and the regions of a concurrent state; a `box` without colour or title; the
interface circle of a class diagram.

The arrows of these points are elements. A transition from or to `[*]` or a choice, fork or join point has `[*]` or
the id of the point as its end. The link of an interface circle has the name the source writes as its end:
`bar ()-- foo` goes from `bar` to `foo`. That name alone does not make a class: `bar` is a box only when the source
also declares or uses it as a class.

## What changes, by area

### Reading the sources (`src/core/comments/`)

- One entry point chooses the reader from the first statement and returns the shape `readFlowchart` returns today. It
  replaces the direct calls of `inFileSource.ts` (`findElements`), `diagramPassage.ts` (`placedDiagrams`) and
  `diagramHit.ts` (`elementsOf`). The host and the page use the same one.
- One new pure module per type. `flowchartSource.ts` (544 lines) keeps flowcharts; what the readers share (front
  matter, `%%` comments and `%%{...}%%` blanked with their offsets kept, positions) is not written twice.
- A source that a reader cannot read in full gives no element at all, never a guess. Valid statements that make no
  element (`note`, `title`, `style`, `classDef`, `direction`, `autonumber`, `accTitle`...) do not make a source
  unreadable.
- Above 500 arrows, a source of any type gives no element. It is the limit `MAX_LINKS` sets for flowcharts, which
  CR-717 keeps; the readers share one constant.
- Reading costs a time that grows with the length of the source, not faster, also on hostile sources.
- `diagramTarget.ts`: `linkHasLabel` is flowchart syntax; the label test comes from the type of the diagram.

### Page (`src/page/modules/`)

- **`diagramElements.ts`** finds the elements of the four types in the drawings of Mermaid 13, on top of what CR-717
  writes there for flowcharts (`data-id` instead of the ids of 12.4.1). An element that cannot be tied to one source
  element is not picked.
- **First step, before the rest of the code**: read the names and the markup of each type in Chromium, on the
  Studio's own page (its layout and settings), with the version CR-717 locks. The table below comes from Mermaid's
  command line, with its default layout: it is a start, not a proof. In it, the two elements of Q15 do carry a name
  that ties to the source. If the page says otherwise for one of them, Q15 applies.

  | Type | What Mermaid 13.0.0 draws |
  | --- | --- |
  | Sequence | `g.participant[data-id="A"]` holds the lifeline and both drawings, `g.actor-top` and `g.actor-bottom`, with the same `data-id`. A message is `g.message[data-id="m:A>B"]`, then `m:A>B#2`, with its line and its text inside. A frame is `g.box[data-id="box:N"]`, numbered in source order; an untitled, colourless one takes a number too. |
  | Class | `g.node[data-id="Animal"]`; `Duck~T~` is named `Duck`. A relation is `g.edge.relation[data-id="id_Animal_Duck_1"]`, with one counter for all relations, from 1. A namespace is `g.cluster.namespace[data-id="Shapes"]`; `namespace A.B` draws `A` and `A.B`. A note is a `g.node.note`, tied by an edge `edgeNote0`. An interface circle is named `interface0`, not `bar`. |
  | State | A state is `g.node.statediagram-state`, and so are the choice, fork and join points. A composite state is `g.statediagram-cluster[data-id="Comp"]`, its regions `Comp:region1`, `Comp:region2`. A transition is `g.transition[data-id="edge0"]`, numbered in source order from 0, those of `[*]` included. A note is tied by a `g.transition.note-edge`. |
  | ER | `g.node[data-id="CUSTOMER"]`. A relationship is `g.edge.relationshipLine[data-id="id_CUSTOMER_ORDER_0"]`, with one counter from 0. A group is `g.cluster[data-id="G1"]`; a `subgraph` without a name is a syntax error. |

- **Participants are drawn twice**, above and below the lifelines. Today a name carried by two drawn elements ties to
  none (`byName`), so no participant could be picked. Both drawings are the same element (Q13): either one can be
  clicked, and the highlight is on both. The area is that of the two drawings, not of the group that also holds the
  lifeline.
- **The link of an interface circle.** In the code of Mermaid 12.4.1, the relation too carries `interface0` in place
  of `bar`, numbered in source order. The first step reads the name version 13 gives it, and the page ties the link
  to its source from that name.
- **The outer namespace** `A` that Mermaid draws for `namespace A.B` is not written alone in the source, so it is
  not an element.
- **`diagramHit.ts`**: `elementQuote` writes flowchart words (`subgraph`). The comment box must quote each type as its
  source writes it, for example `Alice->>Bob: Hello` or `namespace Shapes`.
- The priority order (box, arrow, innermost subgraph), the 6-pixel reach, the outline, **Comment**, **Set target**,
  the badge and every text stay those of flowcharts.
- `DIAGRAM` (`diagramElements.ts`) still excludes diagram files, and the rank of a diagram is counted as today.

### Host (`src/session/features/`)

The create, **Set target** and the check of a changed document (`diagramPassage.ts`) work for the four types through
the entry point above, with the shipped outcomes and texts.

File size limit of 800 lines: `commentCompose.ts` (792), `commentThreads.ts` (788) and
`src/session/features/comments.ts` (762) are close to it. New behaviour goes in other modules and the size baseline
does not grow.

### Still not offered

Every other Mermaid type, every other diagram kind, a diagram kept in a file (flowcharts included, until the next
change), included content, the old side of a comparison, edit mode, a diagram that failed to draw, a preview that
cannot write.

## Requirements

Read `requirements/guidelines/requirements.guidelines.md` and `project.guidelines.md` ("During a change") first.

- **Approved StRS**, `StRS-MDOKFSTUDIO-REVIEW-002`. Two authored texts change, word for word, and no other:
  - in "Rationale and constraints", the line that starts with "Selections in diagrams" (Q8, Q14):

    > Selections in diagrams, math, the properties table and open editors offer no comment; picking a box, an arrow or
    > a group of a Mermaid box-and-arrow diagram comments on that element, and a selection inside one code block
    > comments on that exact passage, the source left unchanged in both cases.

  - in "Main paths", path S1, step 1, the text of the option `SwRS-MDOKFSTUDIO-REVIEW-091 (nominal)` (Q12, Q14):

    > the reader clicks a box, an arrow or a group of a Mermaid box-and-arrow diagram, and a Comment button appears
    > beside it

  `approved_by` and `approved_at` are set again, and the PR lists both texts under "Approved requirements changed".
- **SwRS to update**: REVIEW-088 (normative sentence and `description`, types, label, S4, S5, S6 with the limit of
  500 arrows, S7), -089 (S1: types, participants drawn twice), -090 (S3, the name two elements carry: a participant
  drawn twice is not that case), -091 (title, normative sentence, S1, and S4, which refuses "another Mermaid diagram
  type") and -092. Where they say "flowchart", also REVIEW-010, -012, -014, -015, -027, -062, -064, -076, -084 and
  -085. A new SwRS is made with `okfreq new` only where none of these fits.
- `just requirements-update`, and a dated entry in `requirements/tiers/log.md`.

## Documentation

- `docs/cfm/0.2/index.md`: the table row "A box, an arrow or a subgraph of a Mermaid flowchart"; the section "An
  element of a diagram" (the types and what is an element in each, the label and the text by type, step 4 of the
  finding rule, and the sentence that limits this version to flowcharts); the sentence that names "a target on an
  element of any other diagram"; one new example on a message of a sequence diagram, with its result in
  `test/core/render/cfm-spec-examples/0.2.json`. What it says of diagram files and of the rank stays. The version
  stays "0.2, draft". `docs/cfm/0.1/` does not change.
- `docs/user/review-comments.md`: the section "Comments on an element of a flowchart" and the mentions of flowcharts
  elsewhere in the page. A link to a changed heading is corrected. What it says of diagram files stays.
- `skills/writing-for-markdown-okf-schema-studio/`: in `SKILL.md`, the Review row and the "Review threads" sentence
  that names a Mermaid flowchart; in `references/examples.md`, the element example. `skills/review/SKILL.md`: the
  paragraph on `<target kind="diagram">`; the file is at its limit of 160 lines, so it is reworded, not extended.
- `.agents/glossary/common.md`: "Diagram element".
- `CHANGELOG.md`, `## Unreleased`: one `feat` line.

## Out of scope

- Diagrams kept in a `.mmd` file, for any type: their elements, their rank and the click on them (next change).
- PlantUML, and `!include` or macros (the change after); draw.io, Excalidraw, charts and every other Mermaid type.
- Notes and `alt` / `loop` / `opt` blocks as targets; one member of a class or one attribute of an entity.
- Several elements in one thread, a second thread on one element, picking in edit mode or with the keyboard.
- Changing how a diagram is drawn; a new CFM version; a feature clip.

## Evidence

Checks on shipped files read them at the head under test, never a copy. "Chromium" is the real page bundle in the
headless browser of `test/page/`, with the Mermaid version that CR-717 locks. C7 to C10 of an earlier version were on
diagram files; they left with them, and these ids are not used again.

- **C1**: Chromium, for each of the four types, on samples of every written form and on the visual fixtures: the
  boxes, arrows and groups listed from the source are those Mermaid draws, one for one, apart from the parts that
  "Never an element" and "The outer namespace" name. The class samples hold an interface circle on each side of its
  link (`bar ()-- foo`, `foo --() bar`). The test fails when a sample lists no element. The flowchart samples still
  pass, unchanged (`test/page/flowchartElementsInChromium.test.ts`).
- **C2**: `test/core/comments/`: for each type, the element, id, ends, text and positions of each form of the table;
  front matter, comments and statements that make no element; a source of another type or an unreadable one gives no
  element; what "Never an element" names is not listed, and a transition from or to `[*]`, a choice, a fork or a
  join is, as is the link of an interface circle. A name written only as an interface circle gives no box; the same
  name also declared as a class gives one.
- **C3**: `test/core/comments/`: finding again, for each type: a renamed label, a renamed id, a renamed end with and
  without a label, a deleted element, repeated messages with the same text, a reworded message alone between its ends
  (found), and a reworded message among several between the same ends (not found).
- **C4**: cost: for each type, the characters read per character of source do not grow with the source, on hostile
  shapes too (model: `test/core/comments/flowchartSourceCost.test.ts`).
- **C5**: Chromium: for each type, a box, an arrow, an arrow label and a group are outlined within 1.5 CSS pixels of
  the drawn element, picked, commented by the button and by the shortcut, and highlighted once saved. A message
  inside `alt` is picked, and so is the link of an interface circle; a click on the `alt` frame, on a note, on `[*]`,
  on a choice, fork or join point or on an interface circle offers nothing of its own. Either drawing of a
  participant picks it, and once saved both are highlighted and each opens the thread. The box quotes the source of
  the element.
- **C6**: `test/session/`: create and **Set target** for each type: only the markers and the thread block are written,
  no byte of the diagram changes, one undo removes it, and each refusal leaves the document byte for byte with its
  shipped text.
- **C11**: Chromium: every case of "Still not offered" shows no outline and no button, for another Mermaid type and
  for a diagram kept in a `.mmd` file too. The Markdown copy and the HTML export hold no overlay.
- **C12**: real VS Code (`test/integration/realInput/`, called from `run.ts`): with the mouse, comment a message of a
  sequence diagram; the document holds the target, the highlight shows, and one undo removes it.
  `gh workflow run ci.yml --ref <branch> -f heavy=true` is green before the PR is ready.
- **C13**: visual, light and dark: a highlighted and a picked element for each type. The pictures are in the PR, next
  to those of the flowchart, which they must match in look.
- **C14**: `cfmSpecExamples.test.ts` and `writingSkill.test.ts` (`test/core/render/`) pass with the new example and
  texts; `docs/cfm/0.1/` has no change; no page listed in "Documentation" still says that only a flowchart's elements
  can be commented.
- **C15**: `just requirements-lint` passes; the two texts of `StRS-MDOKFSTUDIO-REVIEW-002` are word for word the ones
  above, and no other authored text of it changed; each changed SwRS has its source and test markers.
- **C16**: threads on flowcharts stored before this change still find their element: the shipped tests of CR-696 and
  CR-698 pass. Only an assertion that uses a sequence diagram as the refused type may change, to a type that stays
  refused, and the PR says why. Known ones: `diagramTarget.test.ts`, `flowchartElementsInChromium.test.ts`,
  `diagramPickInChromium.test.ts` and `diagramCreate.test.ts`.
- **C17**: `just check` before the push, then green CI at the same commit, or `just preflight`.
- **C18**: `test/session/`: the document changed while the comment box was open, for each new type (REVIEW-084): an
  element that only moved is saved at its new place; a changed text, id or end is a conflict that writes nothing,
  keeps the typed text and shows the shipped alert.
- **C19**: `test/core/comments/`: for each type, a source of 500 arrows lists its elements and one of 501 lists none.
- **C20**: the PR states, for the sequence `box` frame and the ER `subgraph`, what the first step found in Chromium.
  If one is not pickable (Q15), the table, the documentation and C1, C2 and C5 say so, and a click on it offers
  nothing.

## Questions for the Chief of Staff

None: the last one, on the interface circle of a class diagram, is answered by Q18.
