# CR-733 investigation: PlantUML diagram elements
Smallest change: pure PlantUML readers behind `readDiagram(source, kind)`; a page module tying the engine's SVG to that list; included texts kept with the drawing; the Mermaid-only checks opened to PlantUML written in the document.
Unchanged: stored form, `diagramTarget.ts` matching, pick controller, outline, comment box. Rounds: 3 at most, round 1 = whole feature.
Questions for the user: none.
Risks (under "Risks"):
- R1 The engine's type choice can depend on the previous drawing (to the Chief of Staff)
- R2 The `box` frame order is unproven
- R3 Included texts cross two page bundles
- R4 A tie cannot be cached by drawing address
- R5 `data-source-line` counts in the trimmed source
- R6 One base test assertion changes (C19)
- R7 Size limits
- R8 Round 1 is large and memory is very low

Everything below comes from reading the code. No test, build or engine was run.

## Files and entry points

### Core (`src/core/comments/`)
- `readDiagram.ts`: `readDiagram(source)` is Mermaid only. Give it the diagram kind. Callers: `diagramHit.ts:97`, `diagramPassage.ts:61,188,200`, `inFileSource.ts:357`, `diagramFileElements.ts:41`.
- `diagramSource.ts`: reuse `DiagramElement`, `DiagramListing`, `Found`, `listing()`, `UNREADABLE`, `MAX_ARROWS` (500; the spec calls it `MAX_LINKS`). `masked()` is Mermaid's, do not reuse it for PlantUML.
- New modules, each under 800 lines: shared PlantUML lexing (comments, includes, procedures, `@start`, first page), sequence, class/object refusal, state, component/use case/deployment.
- `plantUmlIncludes.ts` (754 lines): `JAR_INCLUDE_LINE` is not exported. C29 wants one pattern: move it (and the block-comment masking if reused) to a small pure module imported by both. This file imports path and resource policy, so the reader should not import it (`scripts/check-boundaries.mjs`). CR-724's include forms are already on the base.

### Kind checks to open
- `inFileSource.ts:351` (`findElements`): accept `plantuml` only when `file === undefined`; a `.puml` file must give no element and must not set `fileDiagram` as a followed Mermaid file does.
- `diagramPassage.ts:61` (`placedDiagrams`, already skips files): accept `plantuml`.
- `diagramPassage.ts:188,200` (`followFileDiagram`): pass the kind and keep `.puml` out.
- `diagramFileElements.ts:39`: keep `mermaid` only.
- `diagramHit.ts:110`: accept `data-diagram-kind="plantuml"` without `data-diagram-file`.

### Page (`src/page/modules/`)
- `diagramElements.ts` (233): `layOut`/`createDrawings` parse the SVG; `readElements` holds the Mermaid selectors; `Drawing.find(kind, name)`. Both `diagramHit.ts:78` and `diagramOverlay.ts:151` create drawings, and both `find` calls (`diagramHit.ts:136,160`, `diagramOverlay.ts:248`) need the PlantUML tie.
- New module for the PlantUML tie (inputs: laid-out SVG, listing, source, included texts, built-in or not). Share `sourceOf` from `diagramHit.ts` with the overlay.
- `plantumlDiagram.ts` (501): `loadFile` sees each included text (`ok(file.id, file.text)`). Put the texts in the cached `Outcome` and attach them to the element before `showImage`.
- `name` is what the host posts (`documentComments.ts` `postedTarget`) and what `find` receives: it must be a unique key derived from the source alone.
- Who drew: `data-plantuml-engine="builtin"` is set by the built-in renderer only; the JAR's SVG reaches the `img` unchanged and without it.

### Not touched
`commentCompose.ts`, `commentThreads.ts`, `session/features/comments.ts`, `plantUmlRenderer.ts`.

### Tests to model on
- `test/page/diagramTypesInChromium.test.ts` (C1: listed against drawn), `chartPage.ts` `openPreviewPage(..., "plantuml")`, `diagramPickInChromium.test.ts`, `test/core/comments/flowchartSourceCost.test.ts` (C4), `test/session/diagramFileComments.test.ts` (C9, C26).
- C13/C25: `openPreviewPage` hard-codes `builtin`. Add an option that renders as `test/core/render/diagramFileJar.test.ts` does (fake process runner, `injectPlantUmlDiagrams`), with the SVG taken from a built-in drawing in the same test, so no committed SVG drifts. Do not use `test/shared/plantUmlJar.ts`: it finds a real JAR, which is out of scope.
- C15: `test/integration/realInput/diagramPick.ts`, registered in `run.ts`. C16: `test/visual/diagramPickScenarios.ts` and a fixture like `109-diagram-elements.md`.

## Check first on the engine

`@plantuml/core` 1.2026.10, installed in the worktree. Both checks use the Chromium harness (`openPreviewPage`, runtime `plantuml`) with a throwaway test file in the worktree that is not committed.

### A. Order in which the engine tries its types
- Static reading of `plantuml.js`, function `Er9`: sequence, class, activity (legacy), description (component, use case, deployment), state, activity (new), then Salt, Gantt, mind map and others. The first factory that accepts the source wins. No object factory of its own is listed by name.
- How to check: draw each ambiguous source first on a fresh page (`A -> B : x`, `A --> B`, `[A] --> [B]`, `class A` then a message, `actor A` with `() x`, `[*] --> S`, `state S`) and read the type from the markup (participants and `g.message`; `g.entity` with `g.link`; `start_entity`). Write the observed result as a table test that the reader must agree with.

### B. `box` frame order
- How to check: draw one sequence per case: `box` with title and colour, title only, colour only, neither; an empty box; nested boxes with `!pragma teoz true`; `hide footbox`; `newpage`; with `title`, `legend`, `mainframe`, a background `skinparam`, `!theme`; dark.
- Compare the bare `rect` elements before the first `g`, and the `text` after each, with the source's `box` statements: same count, same order, same title.
- If it does not hold: the frame is not pickable; report to the Chief of Staff; table, docs, evidence and PR say so; the rest ships (P2).

## Risks

### R1 The engine's type choice can depend on the previous drawing
`plantuml.js`, function `Ed$`: one builder instance serves the whole page; for a source of 10 lines or more it first tries the factory that succeeded for the previous drawing, before the ordered list. Static reading only, not proven by a run.
- Effect: a long ambiguous source (messages without `participant`) drawn after a class diagram can be drawn as a class diagram. The reader cannot know the history.
- Check: on one page, draw a class diagram, then a sequence of 10 lines or more that declares no participant; then the reverse.
- Proposed handling: keep the reader on the fixed order; tie nothing when the markup is not that of the listed type (no wrong pick, "Target not found" for a stored thread). Order or separate the C1 samples so a test does not depend on it. Changing how a diagram is drawn is out of scope: if the run confirms it, the Chief of Staff decides on a stated limit and an inbox item.

### R2 The `box` frame order is unproven
See B. The frame has no element markup.

### R3 Included texts cross two page bundles
The renderer is `plantumlPreview.js`, the pick and overlay code is in `preview.js`. A DOM property on the diagram element (or a map on `window`) works between them; an attribute would put included file contents into the Markdown copy and the HTML export. Set it before `data-render-state`, on cache hits too, and check that a theme switch and a content patch keep it with the picture. Built-in with no text held is a doubt, never "no include".

### R4 A tie cannot be cached by drawing address
`createDrawings` caches by the `data:` address (`KEPT_DRAWINGS` 16). Two diagrams can draw the same SVG from different sources or included files. Cache the parsed layout by address, compute the tie per diagram element.

### R5 `data-source-line` counts in the trimmed source
The engine and the JAR get `textContent.trim()`; the stored positions count in the shown source. Offset by the leading blank lines, on the page (C7).

### R6 One base test assertion changes (C19)
`test/core/comments/diagramTarget.test.ts` around line 269: the rank test expects no element for `diagram: 2`, a ` ```plantuml A -> B ` block. It will now find participant `B`. The PR says why. Found by search; the test runs may show others.

### R7 Size limits
800 lines for `src`, 1500 for tests; `scripts/file-size-baseline.json` is empty and stays so. `plantUmlIncludes.ts` 754 (move code out, add none), `inFileSource.ts` 589, `plantumlDiagram.ts` 501, `diagramPick.ts` 420. No existing constant changes value (`MAX_ARROWS` 500, `KEPT_DRAWINGS` 16, renderer `cacheLimit` 64), so nothing derived needs an update. `skills/review/SKILL.md` is at its 160-line limit: reword, do not add.

### R8 Round 1 is large and memory is very low
Six types, a reader and a page tie. Run one test file at a time, one Chromium file at a time; leave integration and heavy jobs to CI (`gh workflow run ci.yml --ref <branch> -f heavy=true`).

## Rounds

- **Round 1, the whole feature**, in this order so that a stop leaves usable commits:
  1. Checks A, B and R1 on the engine.
  2. Readers and include pattern: C2, C3, C4, C29.
  3. Host wiring: C9, C11, C26, and the R6 assertion.
  4. Page tie, included texts, `diagramHit`/overlay: C1, C5 to C8, C13, C14, C21 to C23, C25, C27, C28.
  5. Requirements (the two approved `StRS-MDOKFSTUDIO-REVIEW-002` texts word for word, SwRS REVIEW-087 to 092 and each "Mermaid" one, log entry, markers), docs, CFM 0.2 text and example, both skills, glossary, CHANGELOG: C17, C18, C30.
  6. Visual and real VS Code scenarios: C15, C16. Then `just check` (C20), push.
- **Round 2**: Verifier and Inspector findings; engine edge cases that did not tie; CI and heavy CI failures.
- **Round 3**: remaining fixes and the rebase on the moved base.

## Evidence plan

Kind: a visible behaviour change in the preview, plus one stored-thread path.

- Before: a PlantUML element in the preview offers no outline and no **Comment**. After: outline, button, highlight, badge when lost.
- Pictures (C16): the project's visual scenarios, light and dark, a picked and a highlighted element for each type, next to the Mermaid ones, taken from fixtures with no username or home folder in view.
- Behaviour: Chromium tests of `test/page/` (real bundle and built-in engine), core and session tests, C15 in real VS Code and the heavy CI jobs.
- Cannot be shown: a real JAR or `plantuml` command (P3, P5); the PR and the user documentation say so. R1 cannot be shown as fixed: only its fail-safe result can.

## Refused command

One read-only command of this investigation (spec lines with `sed -n`, a `node -e` print of two engine functions, `git status --short`; it deleted nothing) was refused and was not retried as such. The spec lines were then read with the Read tool; the engine and status reads were not repeated. Exact text:

> Claude Code's removal safety check denied this command; the user did not reject it. The command did not run. Do not bypass the check by splitting the removal, putting it in a script, or using another tool or shell. If the warning below supplies a safe rewrite, use it and let the same check evaluate it. Otherwise continue the rest of the task without the removal and tell the user what you needed to delete and why. Warning: Claude Code can't be sure it read this command the way the shell will, so it can't rule out a dangerous removal. Read the command, and don't go ahead if you can't tell what it does.
