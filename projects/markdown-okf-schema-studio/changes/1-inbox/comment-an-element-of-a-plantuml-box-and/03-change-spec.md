# Comment an element of a PlantUML box-and-arrow diagram

Short name: `plantuml-elements`. Repository: `markdown-okf-schema-studio`. Destination: batch-16, release 1.19.0.
Order: stacked on `comment-an-element-of-the-other-diagram-` (short name `diagram-elements`, "the Mermaid change"
below), itself after CR-717. The branch of the Mermaid change is the base of this one.
Code read at `origin/main` `1b846272`, before both. What the Mermaid change delivers is taken from its
specification, not from its code: read that code first.

Requirement ids are shortened: `REVIEW-NNN` is `SwRS-MDOKFSTUDIO-REVIEW-NNN`, `DIAG-NNN` is
`SwRS-MDOKFSTUDIO-DIAG-NNN`. Q1 to Q13 are the answers `diagram-elements-Q1` to `-Q13`, listed in "Decisions".
"(question N)" marks a point that is not decided: see the last section.

## Goal

After the Mermaid change, a reviewer can comment one box, arrow or group of the Mermaid box-and-arrow diagrams. On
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
8. Q8: the owner approved the new sentence of `StRS-MDOKFSTUDIO-REVIEW-002` on 2026-12-27. The Mermaid change writes
   it; it already names PlantUML ("Requirements").
9. Q9: two stacked changes, Mermaid after CR-717, then PlantUML.
10. Q10: in reading mode, a click on an element of a diagram file picks it. A click beside every element, or a Ctrl
    or Cmd click, still opens the file.
11. Q11: a reworded message among several between the same two ends is "Target not found". The reviewer uses
    **Set target**.
12. Q12: the owner approved the option of REVIEW-091 that names "a Mermaid or PlantUML box-and-arrow diagram". The
    Mermaid change writes it too.
13. Q13: a diagram file counts in the rank. The stored text of an arrow is its label, else its link; the one of a
    box is its label, else its id.

From the intent:

- The targets, gestures, states and stored format are those of Mermaid.
- A PlantUML JAR of the user's own works when its drawing carries the element information. Otherwise the comment is
  on the whole diagram.
- draw.io and Excalidraw are not concerned.
- CFM 0.2 is not published yet, and it and the user documentation name PlantUML too.

## What an element is, by type

The stored words stay `box`, `arrow` and `subgraph`, and `<target kind="diagram">` gets no new attribute.

| Type | `box` | `arrow` | `subgraph` |
| --- | --- | --- | --- |
| Sequence | a participant of any keyword (`participant`, `actor`, `database`...), declared or only named by a message | a message, to oneself or inside an `alt`, `loop` or `opt` block included | a `box` frame; it has no id |
| Class | a class, an interface, an enum...; a click on a member picks the class | a relation | a `package` or a `namespace` |
| State | a simple state | a transition | a composite state, which is not also a box |
| Component, use case, deployment | a component, an interface, an actor, a use case, a node... without braces | a link | a frame with braces: `package`, `node`, `cloud`, `database`, `folder`, `frame`, `rectangle`, `component`... |

**The source says what an element is, not the drawing.** The engine draws a composite state, or a `node N { }` with
nothing inside, with the markup of a simple box. Both are groups.

**Id.** The name the engine gives to the element, without the signs around it: `First step` for `[First step]`,
`Pay` for `(Pay)`, `User` for `:User:`, `A b` for `"A b"`, and `fc` for `[First step] as fc`. It is the name as it is
written, without the names of the frames around it. Two classes `X` in two packages have the same id; the rule of
"Finding it again" tells them apart.

**Stored text** (Q13). It is one run of the source, as for Mermaid:

- a box: the text that gives its drawn label, when it is written apart from its id (`"Long name"` in
  `class "Long name" as L`, `[First step]` in `[First step] as fc`); else its id, at its first mention;
- an arrow: its label with the colon (`: Hello`); without a label, the link between its ends (`-->`, `<|--`,
  `"1" *-- "many"`), cardinalities included. `from` and `to` are the ends in the order the source writes them, also
  for `A <- B`;
- a group: its title when it is written apart from its id, else what follows its keyword.

For `Alice -> Bob : Hello` on line 2 of the source:

```text
<target kind="diagram" diagram="1" element="arrow" from="Alice" to="Bob" start="2:14" end="2:20">
: Hello
</target>
```

**Finding it again** follows the shipped rule (REVIEW-088), as in the Mermaid change: id or ends, then exact text,
then nearest position. A message whose text changed is found when it is alone between its two ends, and is "Target
not found" when these ends carry several messages (Q11).

**Never an element:**

- notes, those with a name (`note "x" as N1`) and links to them included (Q6);
- `alt` / `loop` / `opt` and the other blocks of a sequence (Q5), `ref`, separators, activation bars, lifelines,
  titles, headers, footers and legends;
- the start and end points `[*]`, the regions of a concurrent state, and a `box` without title or colour, as in the
  Mermaid change. A transition from or to `[*]` is an arrow, with `[*]` as its end;
- a hidden link (`-[hidden]->`), which is not drawn;
- an element of an included file or of a macro (Q7).

**Not written in the source** (Q7) covers what `!include` and its variants bring, what is written in the body of a
`!procedure`, a `!function`, a `!definelong`, a `!while` or a `!foreach`, and an element whose name, end or label
comes from a variable, a `!define` or a call (`class $name`). The rest of the same diagram stays pickable.

## What the engine draws

Probed on 2026-12-27 with the built-in engine, `@plantuml/core` 1.2026.10, in Chromium, light theme. These facts
guide the work; the tests of "Evidence" prove them on the version locked at the head.

- All six types carry the information, use case and deployment included.
- A box is a `g.entity`, a group a `g.cluster`, with `data-qualified-name` (the names of the frames, a dot, the
  name) and `data-source-line`. A composite state is a `g.entity` that holds its inner states.
- `data-source-line` counts from 0 in the text given to the engine, which is trimmed (`plantumlDiagram.ts`,
  `plantUmlRenderer.ts`). Stored positions count from 1 in the source shown by the panel. Blank lines at the start
  make the two differ.
- An element of an included file carries its line **in that file**. The line alone therefore proves nothing.
- A link is a `g.link` with `data-entity-1` and `data-entity-2`, and **no line**. The ends are swapped for some
  directions (`-up-`, `-left-`). The numbers of the ids (`lnk3`, `lnk6`) follow the order of the source.
- A sequence message is a `g.message` with its two ends and its line; an empty `g.message` with the same id is also
  there. A participant is drawn twice, `participant-head` and `participant-tail`, once with `hide footbox`.
- A `box` frame of a sequence carries **no information**: a bare rectangle, then its title, first in the drawing.
- Notes are `g.entity` too, with a made-up name (`GMN13`) or their own. `[*]` is a `g.start_entity` or a
  `g.end_entity`.
- `namespace N.sub` draws two frames, `N` and `N.sub`. An association class, `(A, B) .. C`, cuts the drawn relation
  between A and B in two.
- With `newpage`, or two `@startuml` blocks, only the first page is drawn.
- **Not probed**: the drawing of a JAR (no JAR on this machine) and the dark theme.

## What changes, by area

### Reading the source (`src/core/comments/`)

- New pure modules read PlantUML and return the shape the readers of the Mermaid change return. The entry point of
  that change, used by the host and by the page, is given the kind of the diagram and chooses them.
- **The type.** PlantUML has no word that names it, and `A -> B : x` alone is a sequence. The reader follows the
  order in which the engine tries its types; that order is checked on the engine before any code. A source of
  another type (activity, mind map, Gantt, `@startjson`...) gives no element. Object diagrams: question 4.
- It knows the comments (`'` and `/' '/`), `@startuml` with or without a name and its absence, quoted names, `as`,
  stereotypes, colours, arrow styles (`-[#red]>`, `-up->`), members in braces, `skinparam`, `!theme`, `scale`,
  `title`, `hide` and `show`. These statements make no element and do not make a source unreadable.
- Only the first page of the first `@startuml` block is read.
- A source the reader cannot read in full gives no element at all, never a guess. A preprocessor line is not a
  reason to give up: its own content is left out, as said under "Not written in the source".
- Reading costs a time that grows with the length of the source, not faster, also on hostile sources. The limit on
  the number of links is the one the Mermaid change keeps.
- The checks `kind === "mermaid"` in `inFileSource.ts` (`findElements`) and `diagramPassage.ts` (`placedDiagrams`)
  accept `plantuml` too.
- `plantUmlIncludes.ts` already knows comments and `!define`: what fits is used from it, not written twice.

### Diagrams in a file

The Mermaid change builds everything for `.mmd` files: the thread in the Markdown document, positions in the text of
the file, the rank, the file read by the host under the rules of the render, threads posted again when the file
changes, the conflict while the box is open, whole-diagram threads. The same applies to `.puml` files, by each of
their forms: `{uml} path`, `{plantuml} path`, an image link alone in its paragraph, and the picture of `{figure}` or
`{image}`. A file named by an `!include` is never read for elements.

### Page (`src/page/modules/`)

- **`diagramElements.ts`** ties each drawn element to one source element. PlantUML goes in its own module. An element
  that cannot be tied to exactly one is not picked:
  - a box or a group: same name, and the line of the drawing is the line of its first mention;
  - a message: same line and same ends;
  - another link: same two ends in either order, then the order of the links between these ends. When the drawing
    and the source do not hold the same number of links between them, or a label differs, none of them is picked;
  - a `box` frame: its order among the frames and its title. If this does not hold on the engine, stop and tell the
    Chief of Staff: Q5 makes it a target;
  - of `namespace N.sub`, the frame `N.sub`. The outer frame `N` is not written alone, so it is not picked. The
    relation cut by an association class, and the association itself, are not picked either.
- **Participants drawn twice**: as for Mermaid, either drawing can be clicked and both are highlighted.
- **`diagramHit.ts`** accepts a drawn PlantUML diagram (`data-diagram-kind="plantuml"`). The comment box quotes the
  element as its source writes it, for example `Alice -> Bob : Hello` or `package "Some Group"`.
- **`DIAGRAM`** (picking, highlights, badges) includes PlantUML, in the document and in a file. A picture that shows
  an error of the engine offers nothing.
- The click on a `.puml` diagram follows the rules the Mermaid change sets for a `.mmd` one (Q10).
- The priority order, the 6-pixel reach, the outline, **Comment**, **Set target**, the badge and every text are
  unchanged. No new message is added.
- Size limit of 800 lines: `commentCompose.ts` (792), `commentThreads.ts` (788), `src/session/features/comments.ts`
  (762) and `plantUmlRenderer.ts` (602) get no new behaviour; the size baseline does not grow.

### A JAR of the user's own

By default the built-in engine draws. With `markdownOkfSchemaStudio.plantuml.useJar`, the JAR or the `plantuml`
command does, in a trusted workspace. Its SVG reaches the page as the same kind of picture, so it is read the same
way.

- The drawing carries the information: elements are picked as with the built-in engine.
- It does not, or its elements tie to none: no outline and no button. The comment on the whole diagram stays.
- A thread on an element, seen with a JAR whose drawing does not carry the information: no highlight, and the shipped
  badge "Target not found" (REVIEW-090, S3). The stored thread is not changed.
- No version number is tested in the code: only what the drawing holds counts. If a JAR writes the names or counts
  the lines in another way, it is supported when the tie stays exact, else it counts as "does not carry".

### Still not offered

Every other PlantUML type, draw.io, Excalidraw and charts, included content, the old side of a comparison, edit mode,
a diagram that failed to draw, a preview that cannot write.

## Requirements

Read `requirements/guidelines/requirements.guidelines.md` and `project.guidelines.md` ("During a change") first.

- **Approved StRS**: none changes here. The two texts of `StRS-MDOKFSTUDIO-REVIEW-002` approved in Q8 and Q12 are
  written by the Mermaid change and already name PlantUML; this change makes them true. The first one reads:

  > Selections in diagrams, math, the properties table and open editors offer no comment; picking a box, an arrow or
  > a group of a Mermaid or PlantUML box-and-arrow diagram comments on that element, and a selection inside one code
  > block comments on that exact passage, the source left unchanged in both cases.

- **`StRS-MDOKFSTUDIO-DIAG-007`** (proposed, not approved), path S3, step 1: the case the Mermaid change adds for a
  Mermaid file also names a PlantUML file.
- **SwRS to update**: REVIEW-087 to REVIEW-092 (types, `.puml` files, what is never an element, the JAR) and DIAG-036
  (the click on a `.puml` diagram). Also each SwRS that the Mermaid change made say "Mermaid": search for it. A new
  SwRS is made with `okfreq new` only where none fits, for example to read the elements of a PlantUML source.
- `just requirements-update`, and a dated entry in `requirements/tiers/log.md`.

## Documentation

- `docs/cfm/0.2/index.md`, section "An element of a diagram" and its table row: PlantUML, its six types, what is an
  element in each, ids and texts, what an include or a macro brings. One new example on a PlantUML diagram, with its
  result in `test/core/render/cfm-spec-examples/0.2.json`. The version stays "0.2, draft"; `docs/cfm/0.1/` does not
  change.
- `docs/user/review-comments.md`, the section on elements of a diagram: PlantUML, what is not a target, the JAR.
- `docs/user/plantuml.md`: the line "a click opens the file", and one sentence that links to the section above.
- `skills/writing-for-markdown-okf-schema-studio/`: the Review row and the paragraph on targets of `SKILL.md`, and
  `references/examples.md`. `skills/review/SKILL.md`: the paragraph on `<target kind="diagram">`; the file is at its
  limit of 160 lines, so it is reworded, not extended.
- `.agents/glossary/common.md`: "Diagram element".
- `CHANGELOG.md`, `## Unreleased`: one `feat` line.

## Out of scope

- Other PlantUML types; notes and `alt` / `loop` / `opt` blocks; one member of a class.
- Elements of an included file or of a macro; commenting inside the included file.
- draw.io, Excalidraw, charts, and any change to the Mermaid types.
- Several elements in one thread, a second thread on one element, picking in edit mode or with the keyboard.
- Writing in a `.puml` file, or showing threads when that file is opened alone.
- Changing how a diagram is drawn, a setting or the version of the engine; shipping a JAR; a new CFM version; a
  feature clip.

## Evidence

Checks on shipped files read them at the head under test, never a copy. "Chromium" is the real page bundle and the
real built-in engine in the headless browser of `test/page/`.

- **C1**: Chromium, for each of the six types, on samples of every written form and on the PlantUML visual fixtures:
  the boxes, arrows and groups listed from the source are those the engine draws, one for one, apart from the parts
  this specification says are never an element or cannot be tied. The test fails when a sample lists no element.
- **C2**: `test/core/comments/`: for each type, the element, id, ends, text and positions of each form: quoted names,
  `as`, `[ ]`, `( )`, `: :`, reversed and styled arrows, cardinalities, frames with and without content. Comments and
  statements that make no element. Another type, another `@start` word and an unreadable source give no element.
  Nothing of "Never an element" is listed, and a transition from or to `[*]` is.
- **C3**: `test/core/comments/`: finding again, for each type: a renamed label, a renamed id, a renamed end with and
  without a label, a deleted element, the same id in two packages, a reworded message alone between its ends (found)
  and among several between the same ends (not found).
- **C4**: cost: the characters read per character of source do not grow with the source, on hostile shapes too
  (model: `flowchartSourceCost.test.ts`).
- **C5**: Chromium, for each type: a box, an arrow, an arrow label and a group (the `box` frame of a sequence
  included) are outlined within 1.5 CSS pixels of the drawn element, picked, commented by the button and by the
  shortcut, and highlighted once saved. A message inside `alt` is picked; a click on the `alt` frame, on a note or on
  `[*]` offers nothing. Either drawing of a participant picks it and both are highlighted. The box quotes the source.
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
  with Ctrl or Cmd, in reading and edit mode, with comments on, hidden and off. Each does what a `.mmd` diagram does.
- **C13**: who draws, and what is checked:

  | Drawn by | Check |
  | --- | --- |
  | the built-in engine (default) | C1 to C12 |
  | a real JAR (`useJar`, `jarPath`) | its SVG of one sample per type, given to the page: a box, an arrow and a group are picked on the right element, or nothing is offered. The PR states the version and the result (question 5) |
  | the `plantuml` command (`useJar`, no path) | same code after the start of the program: one test that its SVG takes the same way as the JAR's |
  | a program whose SVG has no element information | Chromium: no outline, no button, the whole-diagram comment works, a stored thread shows its badge and its bytes do not change |

- **C14**: Chromium: every case of "Still not offered" shows no outline and no button, an activity diagram, a mind map
  and an error picture included. The Markdown copy and the HTML export hold no overlay.
- **C15**: real VS Code (`test/integration/realInput/`, called from `run.ts`), built-in engine: with the mouse, comment
  a message of a PlantUML sequence and a box in a `.puml` file; the file does not open; the document holds the target;
  one undo removes it. `gh workflow run ci.yml --ref <branch> -f heavy=true` is green before the PR is ready.
- **C16**: visual, light and dark: a highlighted and a picked element for each type, and one in a `.puml` file. The
  pictures are in the PR, next to those of Mermaid, which they must match in look.
- **C17**: `cfmSpecExamples.test.ts` and `writingSkill.test.ts` pass with the new example and texts; `docs/cfm/0.1/`
  has no change.
- **C18**: `just requirements-lint` passes; no authored text of `StRS-MDOKFSTUDIO-REVIEW-002` changed; each changed
  SwRS has its source and test markers.
- **C19**: the tests of the Mermaid change and of CR-696 and CR-698 pass. Only an assertion that PlantUML offers
  nothing may change, and the PR says why.
- **C20**: `just check` before the push, then green CI at the same commit, or `just preflight`.

## Questions for the Chief of Staff

The answers do not settle these points. Each has a recommendation, not a decision.

1. **A box that an include defines and that the diagram's own source names.** The included file holds `class Foo`; the
   diagram writes `Foo --> Bar`. Is `Foo` pickable? Recommended: no, since it comes from the include (Q7). `Bar` and
   the arrow, written here, are.
2. **Messages without two written ends.** `[-> A : in`, `A ->] : out` and `?-> A` come from outside; `return done`
   writes no end at all. The stored format needs `from` and `to`. Recommended: the outside sign is the end (`from="["`),
   as `[*]` is for a transition; `return` is not pickable.
3. **Small marks**: `<<choice>>`, `<<fork>>`, `<<join>>` and `<<end>>` of a state diagram, and the ports of a component
   (`portin`, `portout`). Recommended: not pickable, like `[*]`. An arrow to one of them is, with its name as the end.
   The Mermaid specification does not name its `<<choice>>`, `<<fork>>` and `<<join>>`: the same answer should hold for
   both engines.
4. **Object diagrams.** The engine draws `object`, `map` and `json` like classes, with the information, but Q3 does not
   list this type. Recommended: a source that declares one of them keeps the whole-diagram comment.
5. **The real JAR for C13.** None was found on this machine, and the tests use fakes. Recommended: the Driver downloads
   one official JAR outside the repository, draws one sample per type, and commits only the SVG files as test samples.
   May it download it, or does the owner give a path?
