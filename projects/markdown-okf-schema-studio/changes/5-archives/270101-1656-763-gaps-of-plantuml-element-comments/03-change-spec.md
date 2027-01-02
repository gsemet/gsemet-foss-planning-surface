# Close the four known gaps of comments on PlantUML elements

Requirement ids are shortened: `REVIEW-NNN` is `SwRS-MDOKFSTUDIO-REVIEW-NNN`, `DIAG-NNN` is
`SwRS-MDOKFSTUDIO-DIAG-NNN`. Code read at `origin/main` `e1b587186` (after the release of 1.19.0).

A **row** is the line number the engine writes on what it draws (`data-source-line`), counted as
`src/core/comments/plantUmlLines.ts` counts it. A **branch** is what stands between `!if`, `!ifdef` or `!ifndef` and
its `!endif`, `!elseif` and `!else` parts included.

## Goal

Since 1.19.0 a reviewer can click a box, an arrow or a group of a PlantUML diagram and comment it. CR-733 (PR #906)
shipped this with four known gaps. After this change:

1. With your own PlantUML JAR or the `plantuml` command, a box that an included file makes is no longer offered in
   place of the box of the same name in the diagram.
2. A diagram is drawn as the same type whatever was drawn before it on the page, so its elements can be picked.
3. A link written in a false branch is no longer offered when a macro or an include draws the same link.
4. A participant that the first page of a sequence diagram draws, but that only a later page writes, can be picked.

The rule that ships today stays: in doubt, an element is not offered, so a click never comments another element.

## Decisions

From `02-answers.md` of this CR:

1. No grill question was asked. The owner's words: "Fini les CR, les dependabot etc fini tout". All four gaps are in
   this change.
2. Destination: the running batch, batch-16.
3. The behaviour follows what the shipped product already does elsewhere. A point that needs a product decision is
   in "Questions for the Site Manager", not decided here.

Earlier decisions of CR-733 that this change meets:

4. Its P4 accepted that, with a JAR and an `!include`, a box of the included file may be pickable. Gap 1 of the
   request asks to fix exactly this, so the request replaces P4.
5. Its P3 and P5 refused a check with a real PlantUML JAR, and accepted that a JAR which counts the lines in another
   way can shift a click to a neighbour. Nothing here changes that: no JAR is downloaded, and no evidence claims a
   real JAR was run.
6. Its Q7: what an include or a macro draws is not pickable. Unchanged.

## What was observed

Observed while writing this specification, on `@plantuml/core` 1.2026.10 in Chromium, each case on a fresh page. These
are probes of the engine alone, not of Studio; the tests of "Evidence" are still to be written.

| Case | Result |
| --- | --- |
| 12 lines `A0 -> B0 : m0`, first on the page | a sequence |
| the same after a class, a state or a component diagram | boxes and links: another type |
| a three-line diagram that includes those 12 lines, after a class diagram | boxes and links too: the included lines count |
| either one, with `@startjson`, `{}`, `@endjson` drawn in between | a sequence, as on a fresh page |
| that small drawing, once the engine is warm | 6 to 8 ms on the writer's machine |
| `A --> B` in a false branch (row 4), then a macro that draws it | one link, whose row is that of the call (7) |
| the same with a `!procedure` | one link, whose row is the line in the procedure (2) |
| the same with an include | one link, whose row is the line in the included file |
| `A --> B` in a true branch | one link, with its own row |
| links of class, state, component and use case diagrams | each has its own row |
| a sequence with `newpage` | the first page draws every participant of the later pages, at the row that first names it, and the `box` frames of the later pages; only its own messages |
| a class or component diagram with `newpage` | the first page draws nothing of the later ones |
| a state diagram with `newpage` | a syntax error |

CR-733's specification says that a link has **no line** in the drawing. That is not so with this engine version: gap 3
can use it.

The cause of gap 2 is in the engine: one object serves the whole page and, for a diagram of 10 lines or more, first
tries the type that succeeded last. A wrong drawing is also what the reader sees, and it stays in the page's cache.

Gap 1 was read in the code and is asserted today by a test. It was not reproduced with a real JAR.

## What changes

### 1. A JAR or command drawing with an include

Files: `src/page/modules/plantUmlTie.ts`, `src/page/modules/diagramElements.ts`,
`src/core/render/plantUmlRenderer.ts`, `src/core/render/plantUmlIncludes.ts` and `plantUmlReadJudge.ts`, and a
module of `src/core/comments/` for the shared rule.

- The table of REVIEW-089 S6 now holds for every engine. Today `doubts()` in `plantUmlTie.ts` leaves at once when the
  drawing is not the built-in engine's.
- The rule "can an included text have drawn this" moves to a pure module of `src/core/comments/`, used by the page for
  the built-in engine and by the host for a JAR or a command. It is written once.
- The host already reads the files a diagram includes, to refuse a read outside the workspace
  (`findEscapingPlantUmlInclude`). It now also keeps those texts for the time of the render, and finds the rows of the
  diagram that are in doubt. It reads no file that it does not read today, and the refusals do not change.
- The host gives the page **only the row numbers**, in one attribute of the diagram element
  (`data-plantuml-doubted-rows`, written by `injectPlantUmlDiagrams`), for a drawn diagram that has an include. No
  text, name or path of an included file goes into the HTML: the HTML is exported and copied.
- When the host could not read every included text, it writes no attribute, and the page then offers no box and no
  group of that diagram. This is the shipped rule of REVIEW-089 S6: "An included text that the page does not hold is a
  doubt: none." It is the case of the standard library (`!include <C4/C4_Context>`), a URL and a missing file.
- A diagram without an include is unchanged. Messages and links are unchanged, but for part 3.
- A `.puml` file drawn by a JAR or a command follows the same rule.

### 2. The type of a drawing no longer depends on the one before

Files: `src/page/modules/plantumlDiagram.ts`, `src/page/modules/plantumlPreview.ts`.

- Before **each** drawing, the page makes the engine forget the last type, by drawing a fixed small source of a type
  that no `@startuml` diagram can take (`@startjson`, `{}`, `@endjson`). Its result is dropped. A condition on the
  number of lines is not enough: the lines of an include count too.
- It stands around the engine's `renderToString`, in a function that the tests can call with a fake engine, so "one
  run per diagram" of DIAG-009 still counts the diagrams. It runs inside the same turn of the queue, before the
  diagram's own run, and asks the host for no file. A failure of the small drawing does not stop the diagram.
- A diagram found in the cache runs neither.
- Visible effect: a long diagram that took the type of the one before is now drawn as it is alone on a page, which is
  also what a JAR does, since it starts afresh for each diagram.

### 3. A link in a branch

Files: `src/core/comments/plantUmlLines.ts`, `plantUmlGraph.ts`, `plantUmlSequence.ts`, `plantUmlShape.ts`,
`src/page/modules/plantUmlDrawn.ts`, `plantUmlTie.ts`.

- The reader marks each line that stands in a branch, nested ones included. It does not work out which branch is true,
  and the elements it lists do not change: a stored thread keeps its target.
- The drawing reader also reads the row of a link.
- When at least one of the links between the same two ends is written in a branch, each link between these ends is tied
  only if, besides today's checks, the row of the drawn link is its own row.
- When such a drawn link has no row (another engine), these links are tied as today if the diagram has no include and
  calls no macro or procedure, and to nothing otherwise.
- A link or a message in a branch whose row is also a non-blank line of an included text is in doubt, and is not
  offered: the drawing does not say which text made it. The same when the included texts are unknown.
- Links between ends that have no link in a branch are tied exactly as today.
- A link in a true branch stays offered.

### 4. Participants of a later page

Files: `src/core/comments/plantUmlLines.ts`, `plantUmlSequence.ts`, `plantUmlSource.ts`.

- For a sequence diagram, the reader goes on after `newpage`, to the end of the first block, and lists each
  participant that a later page is the first to write: declared, or only named by a message, a note, a `ref` or an
  `activate` line. It has its own row, its text and its id, as on the first page.
- Messages of the later pages are not listed: the first page does not draw them.
- A later page never changes what the first page gives. The type is chosen from the first page alone. A participant
  the first page names keeps its first mention and its text, even if a later page declares it again with a label. If a
  later page holds a line that the reader cannot read, the later pages add nothing, and the first page's elements stay.
- The `box` frames of the later pages are read, because the first page draws them and the frames are tied by count and
  order: today one of them makes every frame of the first page not pickable. They are not offered (question 1).
- The other types are unchanged: their first page draws nothing of a later one.
- The limit of 500 arrows counts the arrows of the first page, as today, and the time of the reading still grows only
  with the length of the source.

## Requirements

Changed in the same pull request, each with its dated entry in `requirements/tiers/log.md` and
`just requirements-update`. All are `proposed`; no approved StRS text changes.

| Requirement | Change |
| --- | --- |
| REVIEW-088 S9, S10 | the participants that a later page of a sequence is the first to write are boxes; the rest of the later pages gives none |
| REVIEW-089 S5 | the row of a link, for the links in a branch; the message and the link in doubt |
| REVIEW-089 S6 | the table holds for every engine; the last sentence, which accepts the wrong box for a JAR, goes |
| DIAG-006, new scenario | the type of a drawing does not depend on the diagrams drawn before it |
| DIAG-019 | the host gives the row numbers in doubt and no included text |

## Documents

- `docs/user/review-comments.md`: the sentence on the first page; "Includes and macros" gains the link in a branch;
  in "With your own PlantUML JAR", the bullet "The Studio does not see the files your JAR includes…" is replaced by the
  rule of part 1, standard library and URL included. The other three bullets stay.
- `docs/user/plantuml.md`: read again; changed only where it contradicts the above.
- CFM: version 0.2 was published with 1.19.0, and its text says that only the first page is read. CONTRIBUTING.md
  says that a changed rule makes a new version and that the old folder stays. So `docs/cfm/0.3/` is added, with its
  `test/core/render/cfm-spec-examples/0.3.json`, as `100129415` added 0.2. 0.1 and 0.2 do not change. If another
  change has already added an unpublished 0.3, this rule goes into it.
- `CHANGELOG.md`, under `## Unreleased`: `fix` lines for the four gaps, gap 2 told as the wrong drawing it is.
- The writing skill: no syntax changes; updated only if it states one of the changed rules.

## Out of scope

- A check with a real PlantUML JAR, and a JAR that counts the lines in another way (decision 5).
- A box first written in a false branch: it is not offered, which is safe, and stays so.
- Working out which branch of an `!if` is true, or a `newpage` inside a false branch.
- Showing the later pages of a diagram.
- Picking what an include or a macro draws.
- The file-read check of a JAR diagram: what it refuses does not change. Its known limit is another CR
  (`close-the-known-limit-of-the-plantuml-fi`).

## Evidence

Each fix comes with a test that fails on the code before it. The tests in Chromium draw with the engine and the page
bundle built from the head under test, and run with `STUDIO_REQUIRE_CHROMIUM=1`, so that a missing Chromium fails.

The drawings "of a JAR or a command" are made by a test program in its place, which returns a drawing of the built-in
engine through the host's real renderer (`test/page/plantUmlDrawnByHostInChromium.test.ts`). This is a prepared
drawing, because the repository ships no JAR. The pull request says so, and that no real JAR was run.

- **C1**: JAR and command, in a document and in a `.puml` file: with `!include inc.puml` first, then `Foo --> Bar`, and
  `class Foo` in the included file on the row of the diagram's first `Foo`, a click on `Foo` offers nothing; a click on
  `Bar` offers `Bar`. This reverses an assertion of "CR 733 C13, C25", which states that `Foo` is picked; the pull
  request says why (decision 4).
- **C2**: JAR: each row of the table of REVIEW-089 S6 gives the same result as with the built-in engine, the box
  written before the include and still offered among them.
- **C3**: JAR: with a standard library include, a URL include or a missing file, the page offers no box and no group.
  A diagram without an include offers all that it offered.
- **C4**: the HTML the host makes for a JAR diagram with an include holds the row numbers and no text, name or path of
  the included file: a marker word written in that file is not found in it.
- **C5**: the existing tests of the file-read check (`test/core/render/plantUmlJarIncludes.test.ts` and
  `diagramFileJar.test.ts`) pass with no change to an assertion, and a diagram reads the same files as before.
- **C6**: built-in engine, one page: a class diagram, then 12 lines `A0 -> B0 : m0`. The second is drawn as a sequence
  and all its elements are tied. The same after a state and after a component diagram, and for a short diagram that
  includes the 12 lines. The test "CR 733 C7: a drawing of another type…" accepted either outcome; it now requires
  this one, and the rule "another type ties nothing" keeps a test on another source.
- **C7**: unit test with a fake engine: each diagram drawn is preceded by one small drawing, a diagram from the cache
  by none, the small drawing asks for no file, and its failure leaves the diagram drawn.
- **C8**: built-in engine: a link in a false branch that is also drawn by a `!define`, by a `!procedure`, by an
  include, and by an include on the same row, is not offered. The same link in a true branch is offered, except on the
  row of an included line. With one link in a false branch and one outside, no click comments the wrong line.
- **C9**: built-in engine: a message in a false branch that an included file draws on the same row with the same label
  is not offered.
- **C10**: a drawing without rows on its links: the links in a branch are offered when the diagram has no include and no
  call, and not otherwise. The engine shipped always writes the row, so this case uses a prepared drawing, paired with
  C8 on the shipped engine.
- **C11**: the samples of every type and the visual fixtures of "CR 733 C1" are tied as before: no element offered
  today is lost.
- **C12**: built-in engine: with `newpage`, a participant first declared, or first named by a message, a note, a `ref`
  or an `activate` line on a later page, is offered on the first page, and its comment points at that line. The sample
  "a new page" of "CR 733 C7" and the `newpage` line of `plantUmlSources.test.ts` change for this; the pull request
  says why.
- **C13**: a later page changes nothing of the first page: same elements, texts and lines with a later page that
  declares a known participant again, or that cannot be read; and a class diagram with `newpage` lists what it did.
- **C14**: a `box` frame of the first page is still offered when a later page opens another frame.
- **C15**: a thread on a participant of a later page is stored, shown, highlighted and found again after an edit of
  another line.
- **C16**: the cost tests (`plantUmlSourceCost.test.ts`, `plantUmlTieCost.test.ts`) pass with a source of many pages
  and of many branches.
- **C17**: `just requirements-lint` and the CFM examples test pass, and `git diff` shows `docs/cfm/0.1/` and
  `docs/cfm/0.2/` unchanged.
- **C18**: `just check` passes once on the rebased head, the pull request CI is green at the same commit, and the real
  VS Code jobs are green on the branch (`gh workflow run ci.yml --ref <branch> -f heavy=true`).

Host and default matrix:

| Engine | Where | Gap 1 | Gap 2 | Gap 3 | Gap 4 |
| --- | --- | --- | --- | --- | --- |
| built-in (`plantuml.useJar` off, the default) | fence or directive | right today: C2 compares with it | C6, C7 | C8, C9 | C12 to C15 |
| built-in | `.puml` file | right today: existing tests | C6 on one file | C8 on one file | C12 on one file |
| JAR (`useJar` on, `jarPath` set) | fence or directive | C1 to C4 | not concerned: one process per diagram | C8 through the test program, C10 | C12 through the test program |
| JAR | `.puml` file | C1 | not concerned | same code as the row above | same code as the row above |
| `plantuml` command (`useJar` on, no `jarPath`) | both | C1 | not concerned | same code as the JAR | same code as the JAR |
| JAR or command, Restricted Mode | both | nothing is drawn or offered: existing test "CR 734 C11" | not concerned | not concerned | not concerned |
| embedded Studio and web host | both | built-in only | the same page bundle: C6 | the same page bundle: C8 | the same page bundle: C12 |

## Site Manager decisions after the spec critic (2027-01-01)

These override any other line of this document.

1. Gap 1 is also proven with a real JAR: add a case to the existing real-JAR walk
   (`test/walks/diagrams.test.ts`, no download, skipped where no JAR is installed) showing the box of
   the included file is not offered and the document's own box is.
2. A link or message written in a branch, with an include, is doubted as a box is today (the S6 rule:
   the included line on that row names one of its ends, is computed or calls a macro), not on any
   non-blank included line.
3. CFM 0.2 is published (tag v1.19.0 holds it): the changed rule goes into a new version 0.3.
4. DIAG-009 (the small drawing before each run) is updated; DIAG-016 and DIAG-048 are updated, or
   checked as unchanged, for the texts kept for the render.
5. One CR. Frames of a later page stay not offered; in doubt, not offered. No open question.

