# Comment an element of a PlantUML box-and-arrow diagram

Short name: `plantuml-elements`. Repository: `markdown-okf-schema-studio`. Destination: batch-16, release 1.19.0.

Order, each change stacked on the one before:

1. CR-717 (`upgrade-mermaid-13-and-test-electron-4`): Mermaid 13. Release 1.19.0 waits for it.
2. `comment-an-element-of-the-other-diagram-` (`diagram-elements`), "the Mermaid types change" below: sequence, class,
   state and ER diagrams written in the document.
3. `comment-an-element-of-a-mermaid-diagram-` (`mmd-elements`), "the `.mmd` change" below: the same, and flowcharts,
   in a `.mmd` file. Its branch is the base of this change.
4. This change.

CR-728 (`comment-threads-off-the-host-thread`) moves the listing and planning of comments to a worker. It goes before
the `.mmd` change, so before this one. The `.mmd` change says how the worker gets the diagram files; the same holds
here for `.puml` files.

Code read at `origin/main` `f341e193`, before all of them. What the two Mermaid changes deliver is taken from their
grill and specifications, not from their code: **read that code first**, and use its names where this text differs.

Requirement ids are shortened: `REVIEW-NNN` is `SwRS-MDOKFSTUDIO-REVIEW-NNN`, `DIAG-NNN` is
`SwRS-MDOKFSTUDIO-DIAG-NNN`. Q1 to Q18 are the answers `diagram-elements-Q1` to `-Q18`; P1 to P4 are
`plantuml-elements-Q1` to `-Q4`; F1 and F2 are `mmd-elements-Q1` and `-Q2`, answers of the `.mmd` change. All that
concern this change are in "Decisions".

## Goal

After the Mermaid changes, a reviewer can comment one box, arrow or group of the Mermaid box-and-arrow diagrams. On
a PlantUML diagram, only the whole diagram can be commented.

After this change, the reviewer points at a participant, a message, a class, a component, a use case, a server, a
state, a link or a frame of a PlantUML diagram, clicks it, presses **Comment** and saves, exactly as on a Mermaid
diagram. It works for a diagram in a fence, in a directive or in a `.puml` file. The source of the diagram is never
altered, and a `.puml` file is never written.

## Decisions

1. Q1: the elements of Mermaid and PlantUML diagrams can be commented. This change delivers PlantUML.
2. Q2: diagrams kept in their own file are included. Here: `.puml` files.
3. Q3: the box-and-arrow types only. Here: sequence, class, state, component, use case and deployment. Every other
   PlantUML type keeps the comment on the whole diagram. ER is Mermaid's.
4. Q4: both engines ship in 1.19.0.
5. Q5: the `alt`, `loop` and `opt` blocks of a sequence diagram are not targets. The messages inside them are.
   Groups are frames such as `box`, `package`, `namespace` and a composite state.
6. Q6: notes are not targets.
7. Q7: an element that is not written in the diagram's own source (it comes from `!include` or from a macro) is not
   pickable; the comment goes on the whole diagram.
8. Q8 and Q12: the owner approved on 2026-12-27 two texts of `StRS-MDOKFSTUDIO-REVIEW-002` that name "a Mermaid or
   PlantUML box-and-arrow diagram".
9. Q14: the Mermaid types change writes these two texts with "a Mermaid box-and-arrow diagram" only. **This change
   puts in the approved wording** ("Requirements").
10. Q9 and Q17: stacked changes, in the order given above.
11. Q10: in reading mode, a click on an element of a diagram file picks it. A click beside every element, or a Ctrl
    or Cmd click, still opens the file.
12. Q11: a reworded message among several between the same two ends is "Target not found". The reviewer uses
    **Set target**.
13. Q13: a diagram file counts in the rank, also when it cannot be read. The stored text of an arrow is its label,
    else its link; the one of a box is its label, else its id. Both drawings of a participant can be clicked and are
    highlighted. `[*]`, the regions of a concurrent state and a `box` without title or colour are not pickable.
14. Q16: 1.19.0 waits for Mermaid 13, then for these changes.
15. P1: a box that an include defines and that the diagram also names is not pickable. The other boxes and the
    arrow are. Decision 18 is the one exception.
16. P2, five points:
    - a message from or to the outside is pickable, and the outside sign is stored as its end;
    - `return` is not pickable;
    - `<<choice>>`, `<<fork>>`, `<<join>>`, `<<end>>` and ports are not pickable, the arrows to them are (the Mermaid
      types change applies the same rule to its state diagrams);
    - object diagrams keep the comment on the whole diagram;
    - a sequence `box` frame that cannot be tied to its source is not pickable. The coder reports it, and the rest
      ships.
17. P3: there is no check with a real PlantUML JAR. Only the built-in engine is proven, and this specification and the
    documentation say so. Nothing is downloaded.
18. P4: with a JAR of the user's own and an `!include`, a box from the included file may be pickable. This is
    accepted: the comment lands on the box of that name.
19. F1: CR-728 goes first, then the `.mmd` change, then this one.
20. F2: a plain click on an element that has a thread opens the thread, also when no new comment can be offered. A
    Ctrl or Cmd click opens the file. The same holds for a `.puml` diagram.
21. Q18, answered for Mermaid under the rule of P2: the interface circle of a class diagram (`bar ()-- foo`) is not
    pickable, its link to `foo` is. It holds here too, as the intent gives PlantUML the targets of Mermaid.

From the intent:

- The targets, gestures, states and stored format are those of Mermaid.
- A PlantUML JAR of the user's own works when its drawing carries the element information. Otherwise the comment is
  on the whole diagram.
- draw.io and Excalidraw are not concerned.
- CFM 0.2 is not published yet, and it and the user documentation name PlantUML too.

From the critic of the Mermaid grill: a diagram with more than 500 arrows offers no element, whatever its type.

## What an element is, by type

The stored words stay `box`, `arrow` and `subgraph`, and `<target kind="diagram">` gets no new attribute.

| Type | `box` | `arrow` | `subgraph` |
| --- | --- | --- | --- |
| Sequence | a participant of any keyword (`participant`, `actor`, `database`...), declared or only named by a message | a message, to oneself, from or to the outside, or inside an `alt`, `loop` or `opt` block included | a `box` frame with a title or a colour; it has no id |
| Class | a class, an interface, an enum...; a click on a member picks the class | a relation | a `package` or a `namespace` |
| State | a simple state | a transition | a composite state, which is not also a box |
| Component, use case, deployment | a component, an interface, an actor, a use case, a node... without braces | a link | a frame with braces: `package`, `node`, `cloud`, `database`, `folder`, `frame`, `rectangle`, `component`... |

**The source says what an element is, not the drawing.** The engine draws a composite state, or a `node N { }` with
nothing inside, with the markup of a simple box. Both are groups.

**Id.** The name the engine gives to the element, without the signs around it: `First step` for `[First step]`,
`Pay` for `(Pay)`, `User` for `:User:`, `A b` for `"A b"`, and `fc` for `[First step] as fc`. It is the name as it is
written, without the names of the frames around it. Two classes `X` in two packages have the same id; the rule of
"Finding it again" tells them apart.

**Ends of an arrow.** `from` and `to` are the ids of the two ends, in the order the source writes them, also for
`A <- B`. An end that is not an element keeps the name the source gives it:

- `[*]` for the start or the end of a state diagram;
- the name of a `<<choice>>`, `<<fork>>`, `<<join>>`, `<<end>>` or port;
- the name of an interface circle: `bar ()-- foo` has `from="bar"` and `to="foo"`;
- the outside sign of a message (P2): `[-> A : in` has `from="["` and `to="A"`; `A ->] : out` has `to="]"`;
  `?-> A` has `from="?"`.

**Stored text** (Q13). It is one run of the source, as for Mermaid:

- a box: the text that gives its drawn label, when it is written apart from its id (`"Long name"` in
  `class "Long name" as L`, `[First step]` in `[First step] as fc`); else its id, at its first mention;
- an arrow: its label with the colon (`: Hello`); without a label, the link between its ends (`-->`, `<|--`,
  `"1" *-- "many"`), cardinalities included. For a message from or to the outside, the link is the arrow without the
  outside sign;
- a group: its title when it is written apart from its id, else what follows its keyword.

For `Alice -> Bob : Hello` on line 2 of the source:

```text
<target kind="diagram" diagram="1" element="arrow" from="Alice" to="Bob" start="2:14" end="2:20">
: Hello
</target>
```

**Finding it again** follows the shipped rule (REVIEW-088), as in the Mermaid changes: id or ends, then exact text,
then nearest position. A message whose text changed is found when it is alone between its two ends, and is "Target
not found" when these ends carry several messages (Q11).

**Never an element:**

- notes, those with a name (`note "x" as N1`) and links to them included (Q6);
- `alt` / `loop` / `opt` and the other blocks of a sequence (Q5), `ref`, separators, activation bars, lifelines,
  titles, headers, footers and legends;
- `return`, with or without a text (P2);
- the start and end points `[*]`, the regions of a concurrent state, and a `box` without title or colour (Q13);
- `<<choice>>`, `<<fork>>`, `<<join>>` and `<<end>>`, and the ports of a component (`port`, `portin`, `portout`) (P2);
- the interface circle that a link of a class diagram makes, `bar ()-- foo` or `foo --() bar` (Q18). An interface
  that is declared, `() bar` or `interface bar`, is a box;
- a hidden link (`-[hidden]->`), which is not drawn;
- an element of an included file or of a macro (Q7).

**Object diagrams** (P2): a source that declares an `object`, a `map` or a `json` gives no element at all, also when it
declares classes too. The engine draws these like classes, with the same information: only the source tells them apart.

**Not written in the source** (Q7) covers what `!include` and its variants bring, what is written in the body of a
`!procedure`, a `!function`, a `!definelong`, a `!while` or a `!foreach`, and an element whose name, end or label
comes from a variable, a `!define` or a call (`class $name`). The rest of the same diagram stays pickable.

**A box that the include defines and the diagram names** (P1). The included file holds `class Foo`, and the diagram
writes `Foo --> Bar`. `Foo` is not pickable; `Bar` and the arrow are. The same holds when the diagram writes
`class Foo` again after the include, and when a macro of the diagram or of the included file makes `Foo`. When the
diagram makes `Foo` first and the include comes after, `Foo` is the diagram's own and is pickable. With a JAR, `Foo`
may be pickable (P4): see "A JAR of the user's own".

## What the engine draws

Probed on 2026-12-27 and 2026-12-28 with the built-in engine, `@plantuml/core` 1.2026.10, in Chromium, light theme.
These facts guide the work; the tests of "Evidence" prove them on the version locked at the head.

- All six types carry the information, use case and deployment included.
- A box is a `g.entity`, a group a `g.cluster`, with `data-qualified-name` (the names of the frames, a dot, the
  name) and `data-source-line`. A composite state is a `g.entity` that holds its inner states.
- `data-source-line` counts from 0 in the text given to the engine, which is trimmed (`plantumlDiagram.ts`,
  `plantUmlRenderer.ts`). Stored positions count from 1 in the source shown by the panel. Blank lines at the start
  make the two differ.
- An element carries the line where it was **made**: for an included one, its line in the included file; for one a
  macro makes, its line in the body of the macro, in whichever file that is. Nothing says which file it is.
- **A wrong match is easy.** In the diagram below, with `class Foo` on the third line of `inc.puml`, the included `Foo`
  is drawn with line 2, and line 2 is also where the diagram names `Foo` first. Name and line agree, and `Foo` is
  still the include's:

  ```text
  @startuml
  !include inc.puml
  Foo --> Bar
  @enduml
  ```

- A link is a `g.link` with `data-entity-1` and `data-entity-2`, and **no line**. The ends are swapped for some
  directions (`-up-`, `-left-`). The numbers of the ids (`lnk3`, `lnk6`) follow the order of the source.
- A `<<fork>>` or a `<<join>>` has **no markup at all**: a link to it names an entity id (`ent0002`) that no drawn
  element has. A `<<choice>>` is a `g.entity` with its name and no line; an `<<end>>` is a `g.end_entity` with its name.
- A port is a `g.entity` with the name of its component (`C.p1`) and its line.
- The interface circle of `bar ()-- foo` is a `g.entity` with a **made-up name** (`foolol2`, from the name of the
  class) and its line. Its link names that entity, and the word `bar` is drawn outside of it. The interface declared
  with `() bar` is a plain `g.entity` named `bar`.
- The `diamond d` of a class diagram is a `g.entity` with its name and no line.
- A sequence message is a `g.message` with its two ends and its line; an empty `g.message` with the same id is also
  there. A participant is drawn twice, `participant-head` and `participant-tail`, once with `hide footbox`.
- **A message from or to the outside is drawn with the inner participant at both ends**, like a message to oneself:
  `[-> A`, `A ->]`, `?-> A` and `A -> A` differ by their line only.
- `return` is a `g.message` with its line and two ends.
- A `box` frame of a sequence carries **no information**: a bare rectangle, then its title when it has one, first in the
  drawing. A `box` without title or colour also draws a rectangle.
- Notes are `g.entity` too, with a made-up name (`GMN13`) or their own. `[*]` is a `g.start_entity` or a
  `g.end_entity`.
- `object` and `map` are `g.entity`, like classes.
- `namespace N.sub` draws two frames, `N` and `N.sub`. An association class, `(A, B) .. C`, cuts the drawn relation
  between A and B in two.
- With `newpage`, or two `@startuml` blocks, only the first page is drawn.
- **Not probed**: the drawing of a JAR (P3) and the dark theme.

## What changes, by area

### Reading the source (`src/core/comments/`)

- New pure modules read PlantUML and return the shape the readers of the Mermaid types change return. The entry point
  of that change, used by the host and by the page, is given the kind of the diagram and chooses them.
- **The type.** PlantUML has no word that names it, and `A -> B : x` alone is a sequence. The reader follows the
  order in which the engine tries its types; that order is checked on the engine before any code. A source of
  another type (object, activity, mind map, Gantt, `@startjson`...) gives no element.
- It knows the comments (`'` and `/' '/`), `@startuml` with or without a name and its absence, quoted names, `as`,
  stereotypes, colours, arrow styles (`-[#red]>`, `-up->`), members in braces, `skinparam`, `!theme`, `scale`,
  `title`, `hide` and `show`. These statements, `return` and the small marks of P2 and Q18 make no element and do not
  make a source unreadable.
- Only the first page of the first `@startuml` block is read.
- A source the reader cannot read in full gives no element at all, never a guess. A preprocessor line is not a
  reason to give up: its own content is left out, as said under "Not written in the source".
- Reading costs a time that grows with the length of the source, not faster, also on hostile sources. The limit of 500
  arrows (`MAX_LINKS` in `flowchartSource.ts`) is the one of every type.
- The checks `kind === "mermaid"` in `inFileSource.ts` (`findElements`) and `diagramPassage.ts` (`placedDiagrams`)
  accept `plantuml` too.
- `plantUmlIncludes.ts` already knows comments and `!define`: what fits is used from it, not written twice.

### Diagrams in a file

The `.mmd` change builds everything for `.mmd` files: the thread in the Markdown document, positions in the text of
the file, the rank, the file read by the host under the rules of the render, threads posted again when the file
changes, the conflict while the box is open, whole-diagram threads. The same applies to `.puml` files, by each of
their forms: `{uml} path`, `{plantuml} path`, an image link alone in its paragraph, and the picture of `{figure}` or
`{image}`. The elements of a file named by an `!include` are never listed.

### Page (`src/page/modules/`)

- **`diagramElements.ts`** ties each drawn element to one source element. PlantUML goes in its own module. An element
  that cannot be tied to exactly one is not picked. When two drawn elements fit one source element, none of them is.
  - **A box or a group**: same name, and the line of the drawing is the line of its first mention. This is not enough
    when the diagram has an include (see "A wrong match is easy"): the box is picked only when none of the texts the
    engine was given can have made it. An included text can have made it when its line of that number holds the
    name, a variable or a call; a doubt means not picked. The texts reach the page through `loadFile`
    (`plantumlDiagram.ts`), in the script of the engine, while the elements are read in the script of the page: they
    are kept with the drawing, for the time the drawing is kept.
  - **Who drew.** A drawing of the built-in engine has `data-plantuml-engine="builtin"`. For it, an included text that
    is missing is a doubt. The rule on the included texts is left out only for a drawing of a JAR, which has none
    (P4).
  - **A box drawn without a line** (`diamond d`) cannot be tied, so it is not picked. Its links are.
  - **A message**: same line and same ends. A message from or to the outside has its inner participant as both drawn
    ends. When two drawn messages share the line and the ends (one comes from an include), the label decides; the same
    label too means none is picked.
  - **Another link**: same two ends in either order, then the order of the links between these ends. When the drawing
    and the source do not hold the same number of links between them, or a label differs, none of them is picked.
  - **A link to a fork, a join or an interface circle**: its end has an id, and no drawn name or a made-up one. The id
    must stand for one and the same name of the source in all the links of the diagram, in the order of the links.
    When this does not hold, the links with this id are not picked.
  - **A `box` frame**: its order among all the rectangles of frames, those without title or colour counted, and its
    title. **Check this first, on the engine.** If it does not hold, the frame is not pickable in PlantUML sequences:
    the coder reports it to the Chief of Staff, the table above, the documentation and the evidence say so in the PR,
    and the rest ships (P2).
  - **Of `namespace N.sub`**, the frame `N.sub`. The outer frame `N` is not written alone, so it is not picked. The
    relation cut by an association class, and the association itself, are not picked either.
- **Participants drawn twice**: as for Mermaid, either drawing can be clicked and both are highlighted.
- **`diagramHit.ts`** accepts a drawn PlantUML diagram (`data-diagram-kind="plantuml"`). The comment box quotes the
  element as its source writes it, for example `Alice -> Bob : Hello` or `package "Some Group"`.
- **`DIAGRAM`** (picking, highlights, badges) includes PlantUML, in the document and in a file. A picture that shows
  an error of the engine offers nothing.
- The click on a `.puml` diagram follows the rules the `.mmd` change sets for a `.mmd` one (Q10, F2).
- The priority order, the 6-pixel reach, the outline, **Comment**, **Set target**, the badge and every text are
  unchanged. No new message is added.
- Size limit of 800 lines: `commentCompose.ts` (792), `commentThreads.ts` (788), `src/session/features/comments.ts`
  (762) and `plantUmlRenderer.ts` (602) get no new behaviour; the size baseline does not grow.

### A JAR of the user's own

By default the built-in engine draws. With `markdownOkfSchemaStudio.plantuml.useJar`, the JAR or the `plantuml`
command does, in a trusted workspace. Its SVG reaches the page as the same kind of picture, so it is read the same
way.

**No real JAR is checked in this change** (P3): the rules below are what the code does with what it receives, tested
with prepared drawings only. The PR and the documentation say that only the built-in engine is proven.

- The drawing carries the information: elements are picked as with the built-in engine.
- It does not, or its elements tie to none: no outline and no button. The comment on the whole diagram stays.
- A thread on an element, seen with a JAR whose drawing does not carry the information: no highlight, and the shipped
  badge "Target not found" (REVIEW-090, S3). The stored thread is not changed.
- No version number is tested in the code: only what the drawing holds counts. If a JAR writes the names or counts
  the lines in another way, it is supported when the tie stays exact, else it counts as "does not carry".
- **An `!include`** (P4). The page does not receive the included texts when a JAR draws, so it cannot apply P1 in full:
  it compares the name and the line only. A box that the include makes and that the diagram names is then pickable
  when its line in the included file is also the line of its first mention in the diagram. This is accepted. The
  comment is stored on the box of that name, at its first mention in the diagram. An `!include` does not stop the
  other boxes from being offered.

### Still not offered

Every other PlantUML type, object diagrams included, draw.io, Excalidraw and charts, included content (apart from
P4), the old side of a comparison, edit mode, a diagram that failed to draw, a preview that cannot write.

## Requirements

Read `requirements/guidelines/requirements.guidelines.md` and `project.guidelines.md` ("During a change") first.

- **Approved StRS**, `StRS-MDOKFSTUDIO-REVIEW-002`. Two authored texts change, word for word, and no other. In both,
  "a Mermaid box-and-arrow diagram" of the Mermaid types change becomes the wording the owner approved on 2026-12-27:
  - in "Rationale and constraints", the line that starts with "Selections in diagrams" (Q8):

    > Selections in diagrams, math, the properties table and open editors offer no comment; picking a box, an arrow
    > or a group of a Mermaid or PlantUML box-and-arrow diagram comments on that element, and a selection inside one
    > code block comments on that exact passage, the source left unchanged in both cases.

  - in "Main paths", path S1, step 1, the text of the option `SwRS-MDOKFSTUDIO-REVIEW-091 (nominal)` (Q12):

    > the reader clicks a box, an arrow or a group of a Mermaid or PlantUML box-and-arrow diagram, and a Comment
    > button appears beside it

  `approved_by` and `approved_at` are set again, the PR lists both texts under "Approved requirements changed", and the
  owner's review is requested on the PR, as `project.guidelines.md` asks.
- **`StRS-MDOKFSTUDIO-DIAG-007`** (proposed, not approved), path S3, step 1: the case the `.mmd` change adds for a
  Mermaid file also names a PlantUML file.
- **SwRS to update**: REVIEW-087 to REVIEW-092 (types, `.puml` files, what is never an element, P1, the JAR with P4)
  and DIAG-036 (the click on a `.puml` diagram). Also each SwRS that the Mermaid changes made say "Mermaid": search for
  it. A new SwRS is made with `okfreq new` only where none fits, for example to read the elements of a PlantUML source.
- `just requirements-update`, and a dated entry in `requirements/tiers/log.md`.

## Documentation

- `docs/cfm/0.2/index.md`:
  - section "An element of a diagram" and its table row: PlantUML, its six types, what is an element in each, ids and
    texts, the ends that are not elements, what an include or a macro brings. The sentences that keep targets to
    Mermaid ("This version defines targets on...", step 4 of "Finding the element") name PlantUML too;
  - the list of what version 0.2 does not define ("a target on an element of any other diagram"), as the Mermaid types
    change leaves it;
  - one new example on a PlantUML diagram, with its result in `test/core/render/cfm-spec-examples/0.2.json`.

  The version stays "0.2, draft"; `docs/cfm/0.1/` does not change.
- `docs/user/review-comments.md`, the section on elements of a diagram: PlantUML, what is not a target, includes. One
  sentence on the JAR: comments on an element are checked with the built-in engine only; with a JAR of your own they
  work when its drawing carries the element information, else the comment is on the whole diagram.
- `docs/user/plantuml.md`: the line "a click opens the file", the same limit in the part on `useJar`, and one sentence
  that links to the section above.
- `skills/writing-for-markdown-okf-schema-studio/`: in `SKILL.md`, the Review row and the sentence of "Review threads"
  on one box, arrow or subgraph; and `references/examples.md`. `skills/review/SKILL.md`: the paragraph on
  `<target kind="diagram">`; the file is at its limit of 160 lines, so it is reworded, not extended.
- `.agents/glossary/common.md`: "Diagram element".
- `CHANGELOG.md`, `## Unreleased`: one `feat` line.

## Out of scope

- Other PlantUML types and object diagrams; notes and `alt` / `loop` / `opt` blocks; one member of a class.
- Elements of an included file or of a macro (P4 is a tolerance, not a feature); commenting inside the included file.
- Sending the included texts to the page when a JAR draws.
- draw.io, Excalidraw, charts, and any change to the Mermaid types.
- Several elements in one thread, a second thread on one element, picking in edit mode or with the keyboard.
- Writing in a `.puml` file, or showing threads when that file is opened alone.
- Changing how a diagram is drawn, a setting or the version of the engine; a new CFM version; a feature clip.
- Downloading, running or shipping a real PlantUML JAR (P3).

## Evidence

Checks on shipped files read them at the head under test, never a copy. "Chromium" is the real page bundle and the
real built-in engine in the headless browser of `test/page/`.

- **C1**: Chromium, for each of the six types, on samples of every written form and on the PlantUML visual fixtures:
  the boxes, arrows and groups listed from the source are those the engine draws, one for one, apart from the parts
  this specification says are never an element or cannot be tied. The test fails when a sample lists no element.
- **C2**: `test/core/comments/`: for each type, the element, id, ends, text and positions of each form: quoted names,
  `as`, `[ ]`, `( )`, `: :`, reversed and styled arrows, cardinalities, frames with and without content, messages from
  and to the outside. Comments and statements that make no element. Another type, another `@start` word, a source
  that declares an `object`, a `map` or a `json`, one with more than 500 arrows and an unreadable one give no element.
  Nothing of "Never an element" is listed, and an arrow from or to `[*]`, a small mark, a port or an interface circle
  is.
- **C3**: `test/core/comments/`: finding again, for each type: a renamed label, a renamed id, a renamed end with and
  without a label, a deleted element, the same id in two packages, a reworded message alone between its ends (found)
  and among several between the same ends (not found).
- **C4**: cost: the characters read per character of source do not grow with the source, on hostile shapes too
  (model: `flowchartSourceCost.test.ts`).
- **C5**: Chromium, for each type: a box, an arrow, an arrow label and a group are outlined within 1.5 CSS pixels of
  the drawn element, picked, commented by the button and by the shortcut, and highlighted once saved. A message inside
  `alt` is picked; a click on the `alt` frame, on a note or on `[*]` offers nothing. Either drawing of a participant
  picks it and both are highlighted. The box quotes the source. The group of a sequence is its `box` frame, or, when
  the coder reported that it cannot be tied, a test that it offers nothing.
- **C6**: Chromium, Q7: a diagram with an `!include`, a `!procedure`, a `!define` and a `$variable`. What they bring
  offers nothing, also when an element of the included file has the line number of an element of the diagram. The
  elements written in the diagram are picked, and each gets its own place.
- **C7**: Chromium: lines and positions stay right with blank lines at the start, a fence, a directive with options
  and a `.puml` file; `newpage`, two `@startuml` blocks, `!theme`, `scale` and `title`; light and dark.
- **C8**: Chromium: parallel links between the same two ends, written in both directions, each pick their own link;
  with an include that adds one between them, none is picked; the relation cut by an association class is not picked.
- **C9**: `test/session/`: create and **Set target** for each type: only the markers and the thread block are written,
  no byte of the diagram changes, and one undo removes it.
- **C10**: `test/session/`, a `.puml` file by each of its forms: the create writes in the Markdown document only and
  the file keeps its bytes; the file changed on disk posts the new place, then "Target not found" when the element is
  deleted; changed while the box was open, a moved element is saved and a changed one is a conflict that keeps the
  typed text; a missing or refused file gives "Target not found" and no error.
- **C11**: rank, with the same result on the page and in the host: Mermaid and PlantUML diagrams, written and in
  files, mixed between two markers.
- **C12**: Chromium, a click on a `.puml` diagram: on an element, on a highlight and beside every element, plain and
  with Ctrl or Cmd, in reading and edit mode, with comments on, hidden and off, and where no new comment can be
  offered (F2: a plain click on a highlight opens its thread). Each does what a `.mmd` diagram does.
- **C13**: who draws, and what is checked:

  | Drawn by | Check |
  | --- | --- |
  | the built-in engine (default) | C1 to C12, C21 to C24 |
  | a real JAR (`useJar`, `jarPath`) or a real `plantuml` command (`useJar`, no path) | **not checked** (P3); the PR and the user documentation say so |
  | a test program in the place of the JAR, then of the command, whose SVG has the element information (a prepared drawing of the built-in engine) | Chromium: a box, an arrow and a group are picked on the right element; C25 for an `!include` |
  | a test program whose SVG has no element information | Chromium: no outline, no button, the whole-diagram comment works, a stored thread shows its badge and its bytes do not change |

- **C14**: Chromium: every case of "Still not offered" shows no outline and no button, an object diagram, an activity
  diagram, a mind map and an error picture included. The Markdown copy and the HTML export hold no overlay.
- **C15**: real VS Code (`test/integration/realInput/`, called from `run.ts`), built-in engine: with the mouse, comment
  a message of a PlantUML sequence and a box in a `.puml` file; the file does not open; the document holds the target;
  one undo removes it. `gh workflow run ci.yml --ref <branch> -f heavy=true` is green before the PR is ready.
- **C16**: visual, light and dark: a highlighted and a picked element for each type, and one in a `.puml` file. The
  pictures are in the PR, next to those of Mermaid, which they must match in look.
- **C17**: `cfmSpecExamples.test.ts` and `writingSkill.test.ts` pass with the new example and texts; `docs/cfm/0.1/`
  has no change.
- **C18**: `just requirements-lint` passes; the two texts of `StRS-MDOKFSTUDIO-REVIEW-002` are word for word the ones
  above, and no other authored text of it changed; each changed SwRS has its source and test markers.
- **C19**: the tests of the two Mermaid changes and of CR-696 and CR-698 pass. Only an assertion that PlantUML offers
  nothing may change, and the PR says why.
- **C20**: `just check` before the push, then green CI at the same commit, or `just preflight`.
- **C21**: Chromium, P1, the included file and the diagram as in "A wrong match is easy": `Foo` offers nothing, `Bar`
  and the arrow are picked. The same result when the diagram also writes `class Foo` after the include, and when a
  macro of the included file makes `Foo` on the line number of its first mention. With the include after `class Foo`,
  `Foo` is picked. An included message with the line, the ends and another label than one of the diagram leaves that
  one pickable.
- **C22**: Chromium, P2, sequence: `[-> A : in`, `A ->] : out`, `?-> A` and `A -> A : self` in one diagram each pick
  their own message, and the stored ends are those of "Ends of an arrow"; a `return`, with and without a text, offers
  nothing.
- **C23**: Chromium, P2 and Q18, other marks: `<<choice>>`, `<<fork>>`, `<<join>>`, `<<end>>`, ports and the interface
  circles of `bar ()-- foo` and `foo --() baz` offer nothing, and each arrow to or from them is picked and stored with
  their name as its end; two arrows of one fork, a link between two forks and two circles on one class are included.
  A declared `() bar` is picked.
- **C24**: the path S3 of `StRS-MDOKFSTUDIO-DIAG-007` is walked with a `.puml` file too, where the walks of CR-704 are
  (`test/walks/diagrams.test.ts`, `test/integration/acceptance/diagrams.acceptance.ts`; they are not on `main` at
  `f341e193`, and are read at the head under test): a click on an element picks it and the file stays closed, a click
  beside it opens the file.
- **C25**: Chromium, P4: a test program in the place of the JAR returns the prepared drawing of the diagram of "A
  wrong match is easy". `Foo` is picked; the comment is stored with the id `Foo` at its first mention in the diagram,
  no byte of the diagram or of the included file changes, and the highlight stands on `Foo`. `Bar` and the arrow are
  picked too. With `class Foo` on another line of the included file, `Foo` offers nothing and `Bar` is still picked.

## Questions for the Chief of Staff

None.
