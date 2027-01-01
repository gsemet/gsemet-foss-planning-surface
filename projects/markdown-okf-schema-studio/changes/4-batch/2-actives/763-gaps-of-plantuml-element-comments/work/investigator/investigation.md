# CR-763 investigation
Smallest change: mark branch lines and later-page participants in the readers; move the doubt rule to a pure core module that page and host share; the host gives rows in doubt; warm up the engine before each run.
Q1 (R1): the built-in engine writes no row on a graph link. Accept that a branch link there is offered only when nothing else in the source can draw a link (C8, C10 and Part 3 corrected)? Recommended: yes.
Q2 (R5): may `plantuml` 1.2026.10 be installed here with scoop, for one local real-JAR run (`STUDIO_PLANTUML_JAR`)? Recommended: yes.
R1 The spec says links carry a row; the engine shipped writes none on graph links (probed).
R2 The spec's no-row fallback (no include, no call) still lets a loop or a variable line tie a false-branch link.
R3 An include written after `newpage` is not seen today; a later-page participant then escapes the doubt.
R4 "Every included text read" can be wrong in silence: skipped reads, two base folders.
R5 CI's real JAR is PlantUML 1.2020.02: the real-JAR case of Site Manager decision 1 cannot show its positive half there.
R6 A test the spec does not name changes too ("CR 734 C11").
R7 The warm-up drawing must sit outside the injected engine, or the run counts of DIAG-009 tests change.

## Files and entry points
Entry points: the page ties a drawing on hover or click (`createDrawings().tie`, `src/page/modules/diagramElements.ts`); the host draws with the JAR (`renderPlantUmlDiagrams`, then `injectPlantUmlDiagrams`, called from `src/session/features/plantUml.ts:122` and `src/session/webview.ts:347`). Line counts are today's; the limit is 800 per file in `src/`.

| File | Change |
| --- | --- |
| `src/core/comments/plantUmlLines.ts` (175) | mark lines in `!if`/`!ifdef`/`!ifndef` blocks (ignored today); record loops; read past `newpage` for a sequence |
| `src/core/comments/plantUmlSequence.ts` (287) | branch mark on messages; participants first written on a later page; frames of later pages |
| `src/core/comments/plantUmlGraph.ts` (439) | a link keeps its row and branch mark (today neither) |
| `src/core/comments/plantUmlShape.ts` (77), `plantUmlSource.ts` (68) | those fields, plus `calls`, in the shape and in `asGraph` |
| new `src/core/comments/plantUmlDoubt.ts` | `doubts`, `DEFINITION`, `COMPUTED`, moved from the page; used by page and host; REVIEW-089 marker moves with it |
| `src/page/modules/plantUmlDrawn.ts` (172) | row on `DrawnLink` (NaN with the engine shipped) |
| `src/page/modules/plantUmlTie.ts` (255) | link and message rules; doubted rows from the host |
| `src/page/modules/diagramElements.ts` (162) | read `data-plantuml-doubted-rows`; add it to the `tied` cache key (today address, source, texts) |
| `src/page/modules/plantumlPreview.ts` (103) | wrapper around `renderToString`: `@startjson`, `{}`, `@endjson` first, then the diagram, also when the first fails |
| `src/core/render/plantUmlIncludes.ts` (513), `plantUmlReadJudge.ts` (87) | keep the included texts, and whether one was not read. Not `plantUmlStrictReads.ts` (738) |
| `src/core/render/plantUmlRenderer.ts` (611) | rows in doubt on `PlantUmlDiagramRender`; the attribute in the injection |
| `src/core/export/exportContent.ts` | suggested: add the attribute to `REMOVED_ATTRIBUTES`, beside `data-plantuml-base` |

Attribute, read from the spec: diagram not built in, source with an include. Absent means every box, group, branch link and branch message is in doubt; present, possibly empty, means those rows are.

Requirements: REVIEW-088 S9, S10; REVIEW-089 S5, S6; DIAG-006 (new scenario); DIAG-019; DIAG-009 (Site Manager decision 4); DIAG-016 and DIAG-048 updated or checked as unchanged. Dated entry in `requirements/tiers/log.md`, then `just requirements-update`.

Documents: `docs/user/review-comments.md`, `docs/user/plantuml.md` (read again), `docs/cfm/0.3/` with `test/core/render/cfm-spec-examples/0.3.json`, `CHANGELOG.md`; the writing skill (`SKILL.md` lines 50 and 147, `references/examples.md` from line 251) only where a stated rule changes.

## Risks
### R1 No row on graph links
Probe: `probe-rows.mjs` beside this file, `@plantuml/core` 1.2026.10 in headless Chromium. `g.link` had no `data-source-line` for class, component, use case, state, object and deployment drawings, true branch included. Boxes and sequence messages did. This contradicts the spec's "What was observed" (rows 54 to 58 and the paragraph after) and C10 ("The engine shipped always writes the row").
Effect: Part 3's "tied only if the row of the drawn link is its own row" never applies to a graph link of the built-in engine; its fallback applies to all of them. With an include or a call, a true-branch link is not offered, against C8. The "prepared drawing" case of C10 is the one with a row, not the one without. Gap 3 for sequence messages works as specified.
No source of a link row was found in the SVG. Reading rows when present stays cheap and harmless; the coder may drop it, as no engine here writes them.

### R2 The fallback is too wide
Read from code, not drawn: the reader skips `!while` and `!foreach` bodies and computed lines, and neither sets `includes` or `calls`.
```
@startuml
class C
!if (0)
A --> B
!endif
!foreach $i in ["x"]
A --> B
!endfor
@enduml
```
One link written (the false one), one drawn (the loop's): tied to the wrong line. A line `$x --> $y` does the same. Smallest fix, in the sense of "in doubt, not offered": without a row, a branch link is tied only with no include, no call, no loop and no line with a variable or a defined name. It needs a test for the loop and the variable.

### R3 Include after `newpage`
`plantUmlLines` stops at `newpage`, so `includes` and `calls` cover the first page only. The preprocessor reads the whole block, and the first page draws the later participants. A later-page `participant C` that an include also declares, on the same row, would be tied. The doubt for later-page participants, and the host's "has an include", must count the whole block, without changing what the first page lists.
Values derived from where reading stops: the 500-arrow limit (`listing`, `src/core/comments/diagramSource.ts`, counts arrows only, so later participants do not count); `includes`, `calls`, `macros` and the choice of type (must stay first-page); `readDiagram`, which serves the listing and the comment anchors, so later participants appear there too.

### R4 Included texts
- `!include <...>` and web URLs are skipped by the walk, and a missing file returns no refusal. Each must set "not all read".
- A relative include is tried from the root and from the including file's folder; both may hold a file. Take both texts. One of the two missing is not "not read".
- The judge keeps a text only up to 64 KiB; do not collect from its cache.
- `!include` inside a block comment is scanned too; it only makes the page offer less.
- A `.puml` drawing follows the same rule; its rows and the page's both leave out leading blank lines.

### R5 The real JAR
CI log of run 53118156892, job "acceptance (diagrams)": `PlantUML version 1.2020.02`. The page ties only through `g.entity`, `g.participant-head`, `data-qualified-name` and `data-source-line`. From knowledge, not run: a 2020 JAR writes none of these, so the document's own box is not offered either, and "included box not offered" would pass on the old code. This machine has Java 21 and no JAR; scoop has `plantuml` 1.2026.10 (not installed, its marks not checked).
Proposed: the walk case skips, with the reason, when the drawing holds no element mark; it is run locally under Q2. It would then be skipped on CI, and the pull request says so. Without Q2, the pull request says no real JAR proved gap 1.

### R6 Tests whose intent changes
`test/page/plantUmlDrawnByHostInChromium.test.ts`: "CR 733 C13, C25" (named by C1) and "CR 734 C11" (`.puml`) both assert that `Foo` is picked with `INCLUDED`. Both reverse; say why in the pull request. `plantUmlTiesInChromium.test.ts` ("CR 733 C7": the "a new page" sample and the other-type test) and `plantUmlSources.test.ts` (`newpage` line) change as the spec says.

### R7 Warm-up
A wrapper passed as the engine from `plantumlPreview.ts` keeps `test/page/modules/plantumlDiagram.test.ts` unchanged, and C7 tests the wrapper with a fake engine. The engine is callback-based and runs one drawing at a time: start the diagram from the warm-up's callback.

## Questions for the user
Q1 and Q2 of the head. The spec's decisions closed every question known then; both come from facts found since.

## Evidence plan
Kind: bug fix, three gaps in what a click offers and one wrong drawing; documents.

| Gap | Before / after | Picture |
| --- | --- | --- |
| 1 included box | C1 to C5 tests; real-JAR walk case under Q2 | none: a box that is not offered shows nothing in a still image |
| 2 wrong drawing | a class diagram, then 12 lines `A0 -> B0 : m0` on one page: boxes before, a sequence after | yes, before and after |
| 3 false-branch link | C8 to C11 tests, including R2's loop | none; the test asserts the line a comment would take |
| 4 later-page participant | hover on it: nothing before, pick outline after | yes, before and after |

Technique, per `.agents/guidelines/pull-request.guidelines.md`: the Verifier takes the pictures from the preview in Chromium (`STUDIO_REQUIRE_CHROMIUM=1`), before from a detached worktree of the base, after from the pushed head, into `work/verifier/evidence/`; light theme is enough. Each new test is run on the base to show it fails. Walks and other heavy jobs run with `gh workflow run ci.yml --ref <branch> -f heavy=true`.
Cannot be shown: a JAR that counts lines another way (out of scope); any real-JAR result on CI (R5).

## What was and was not run
Run: the probe above, read-only git and `gh run view` reads. Not run: tests, build, `just check`, any JAR. Nothing written in the worktree.
