# One model for Mermaid, PlantUML and Vega: file directive, image link, shared options

Short name: `diagram-align`. Issue: https://github.com/gsemet/markdown-okf-schema-studio/issues/557
(shared with the sister CR). Facts read at `origin/main` `011f0f5e`. The decisions are the owner's
answers diagrams-native-Q6, Q9 A and Q10 A (`../excalidraw-drawio-rendering/02-answers.md`, series 2).

## Goal

A writer can show a Mermaid diagram, a PlantUML diagram or a Vega / Vega-Lite chart in the same
three ways as an Excalidraw drawing after the sister CR: a fence in the page (exists), a directive
that names a file, and an image link to the file. Every directive form honours the same options
(`:alt:`, `:width:`, `:align:`, `:caption:`, `:name:`) and every kind behaves the same way on an
error, a theme change, a changed file, a refused path, a click, the HTML export and the size limits.
The fences and the `{uml}` / `{plantuml}` directives behave as before, apart from the changes listed.

The CR also fixes a bug found on main: an `!include` inside a diagram read from a `.puml` file (or
from a document pulled in by `{include}`) is refused (see "Bug fix").

## Dependency on the sister CR

This CR depends on `1-inbox/excalidraw-drawio-rendering` (short name `diagrams-native`). That CR
builds the common diagram renderer and the shared model; this CR registers Mermaid, PlantUML, Vega-Lite
and Vega on it. Its spec is being written alongside this one, so this spec is written against the
interface its grill describes (answer Q6). Its branch is the base of this CR's branch (stack mode:
this CR sits above it). This CR starts coding only once the sister CR's renderer is committed on
its branch.

Exception: the bug fix does not need the renderer. It is its own first commit, so it can be split out
and shipped alone if the sister CR is late (the Chief of Staff decides).

### Assumptions about the sister CR's renderer (the coder checks each one against the sister's merged or committed code)

Each assumption says what this spec expects and what to do if the sister CR built it differently.
For every assumption, the coder writes in the round report: holds, or differs and what was done.

- **A1. A kind registry.** The renderer has one entry per diagram kind: its directive names, its
  fence languages, the file extensions its image links take, and how the page draws it. This CR adds
  four entries: `mermaid` (directive `{mermaid}`, extension `.mmd`), `plantuml` (directives `{uml}`,
  `{plantuml}`, extension `.puml`), `vega-lite` (directive `{vega-lite}`, extension `.vl.json`) and
  `vega` (directive `{vega}`, extension `.vg.json`). Each kind keeps its own page engine:
  - Mermaid: lazy chunks (SwRS DIAG-129 S3).
  - PlantUML: the built-in engine or the JAR (DIAG-024), with its host include requests.
  - Vega: a live view with tooltips (DIAG-123).

  If the registry cannot carry an existing engine, the kind uses only the shared front (directive,
  file read, options, figure, image link) and keeps its current page module. The page engines are
  not rewritten.
- **A2. A shared file read at render time.** The sister CR generalises what `resolvePlantUmlFile`
  does today (`src/core/render/mystRenderer.ts`): it reads through `context.readDiagramFile`, uses the
  `{include}` rules and the include budget, records the file as a render dependency, records a missing
  path inside the roots as a dependency, and keeps a refusal to show in place. `{uml}` moves onto that
  read, and its behaviour stays the same (DIAG-068 S1 to S8). If the sister CR kept its own reader,
  the four kinds of this CR use the sister's reader, so that there is one code path.
- **A3. One message for a refused path.** The sister CR picks one text for a path outside the
  folders the preview reads, an absolute path or URL, a missing file and a file over the size limit.
  Today PlantUML says `PlantUML file X is outside the folders the preview reads (the workspace, or only
  the document's folder in Restricted Mode).` (`describePlantUmlFileRefusal`). If the sister CR keeps
  the form `<Kind> file X …`, PlantUML keeps its texts and the new kinds use the same form
  (`Mermaid file`, `Chart file`). If it picks one text for every kind, PlantUML's texts change to it,
  and DIAG-068 S4 and S5 and their tests change with them (reason: owner decision Q6, "one message").
- **A4. The markup of the shared options.** The sister CR's renderer writes:
  - `:caption:`: a `figure` with a `figcaption`, numbered and styled like `{figure}`;
  - `:name:`: a target for `{ref}` / `{numref}`;
  - `:width:`: `data-okf-width` (the `{figure}` rule, `src/core/directives/figure.ts`);
  - `:align:`: the `align-left` / `align-center` / `align-right` classes;
  - `:alt:`: the accessible name of the drawing.

  This CR uses that markup for its four kinds; it does not write its own.
- **A5. The image link.** The sister CR turns an image node whose URL ends with a registered extension
  (relative path, no query or fragment) into a diagram of that kind, with the link text as `:alt:`.
  Its rule for an image inside a sentence (drawn inline or as a block) applies to the four kinds
  unchanged. A plain `.json` image link is not registered, so it stays what it is today.
- **A6. A click opens the file.** For a diagram read from a file, the sister CR's renderer opens that
  file in VS Code when it is clicked, in the mode it chose (reading mode, edit mode, or both, and what
  happens to the edit-mode source editor of DIAG-127). The four kinds follow that choice. A fence keeps
  today's click (DIAG-127; the Mermaid source editor).
- **A7. One error display.** The sister CR's error display shows the message and the source the way
  CR-521 left it: the source panel only on a failed render, closed (DIAG-001, 023, 121). The existing
  error texts stay the same: Mermaid DIAG-015, PlantUML DIAG-023, DIAG-032 and DIAG-089, charts
  DIAG-123. If the sister CR's display uses one common wording, the kinds of this CR take it, and the
  requirements and tests that quote the old text change with it.
- **A8. Shared requirements.** The sister CR may create a proposed StRS for a diagram kept in its own
  file, and SwRS that list the kinds in tables (shared options, refused path, click, export). If so,
  this CR adds its kinds as rows and creates new SwRS only for what is specific to a kind. If not,
  this CR creates them (see "Requirements").
- **A9. Size limits.** A diagram file is read with the resource policy's 5 MiB cap
  (`MAX_INCLUDED_FILE_BYTES`) and the render's include budget. The kind-specific limits stay:
  PlantUML 1 MiB with its includes, 8 levels, 64 files (DIAG-061), and at most `MAX_CHART_FILES`
  (16) data files per chart (DIAG-122). If the sister CR sets another file cap, it applies to every
  kind.
- **A10. The HTML export** takes the live page's snapshot (`src/page/modules/exportSnapshot.ts`), so
  a diagram drawn from a file or a link is exported as its SVG, like a fence (DIAG-128). A Vega chart
  is exported as its static SVG, without tooltips. If the sister CR adds another export path, the
  four kinds use it.

## Decisions taken without the owner (to list under "Autonomous decisions" in the PR body)

1. **Every kind also takes a body in its directive form**: `{vega-lite}` and `{vega}` with the spec
   in the body, and `{mermaid}` with a body as today. The options can then be used on a diagram written
   in the page. A directive with a file argument and a body that is not only options draws the body, as
   `{plantuml}` does today (`plantUmlFileRequest`); a body made only of option lines takes the file
   (DIAG-068 S2).
2. **A directive picks the kind from its name**, whatever the file is called (`{vega-lite} data/c.json`
   works). An image link picks the kind from the extension only (case does not matter): `.mmd`,
   `.puml`, `.vl.json`, `.vg.json`. `.json`, `.mermaid`, `.plantuml`, `.pu`, `.iuml` stay plain image
   links, as today.
3. **Relative paths inside a diagram file resolve next to that file**: the PlantUML `!include`, as
   today (DIAG-068 S8), and, new, the relative data URLs of a chart file. A `{vega-lite} charts/c.vl.json`
   whose spec names `data.csv` reads `charts/data.csv`. A chart fence still resolves next to the
   document (DIAG-122).
4. **`:name:` is the documented option**. MyST's `:label:` is accepted as the same thing, because the
   MyST parser already gives it to `{mermaid}`. If both are written, `:name:` wins.
5. **Fences take no options**, as today.
6. **The PR does not close issue #557**: the body says "Part of #557". The issue's acceptance criteria
   are Excalidraw and draw.io, so the sister CRs close it.

## What changes

### Directives

- `{mermaid} path.mmd`. mystmd's own `mermaid` directive (`node_modules/myst-directives/dist/mermaid.js`)
  requires a body and takes no argument, so the bare file form gives a parser error today. The coder
  replaces or wraps it so that it accepts an optional argument and an optional body, plus the shared
  options. sphinxcontrib-mermaid's form is a relative path. An absolute path is refused (A3), as for
  `{uml}`. The `{mermaid}` body form and its tests (`test/core/mapping/rawCopy.test.ts`,
  `test/core/preview/contentPatch.test.ts`, `test/core/render/mystFeatures.test.ts`) do not change.
- `{uml}` / `{plantuml}`: the shared options are shown. Today they are accepted and ignored
  (`plantUmlFileRequest` in `src/core/render/mystNormalize.ts`, and the "Known issue" of DIAG-068).
  The option lines at the top of a body are options, not diagram source. Everything else stays the same:
  the file read, `data-plantuml-file`, `data-plantuml-base`, the include base of nested diagrams, the
  empty-`{uml}` message, the JAR receiving the file text.
- `{vega-lite} path` and `{vega} path` (new): they draw the chart in the file, or in the body (decision 1).
  Today `chartKindOf` (`src/core/render/chartData.ts`) knows only the fences. The data files of a chart
  read from a file resolve next to it (decision 3), with the rules of DIAG-122.

### Image links

`![alt](a.mmd)`, `![alt](a.puml)`, `![alt](c.vl.json)` and `![alt](c.vg.json)` draw the diagram, as A5
describes. The file is read the same way as by the directive (A2), so a refused or missing file shows
the same message (A3). `![x](data.json)` stays as it is today.

### Shared behaviours

These hold for each kind, in each form (fence, directive with body, directive with file, image link):

- an error shows the message and the source in one way (A7);
- the drawing follows the preview theme (DIAG-005, DIAG-023, DIAG-126);
- a file changed outside the editor draws again: the file is a render dependency, and for PlantUML the
  include watch still applies (DIAG-053);
- a path outside the folders the preview reads is refused with one message (A3);
- a click on a diagram read from a file opens the file (A6);
- the HTML export holds the SVG (A10); a Vega chart keeps its hover tooltips in the preview only
  (DIAG-123);
- the same size limits apply (A9);
- the engine script loads only when its figure is on the page, including a figure that comes from a
  directive or an image link (DIAG-129).

### Architecture and size

- New code goes into new modules. `src/core/render/mystNormalize.ts` (609 lines) and
  `src/core/render/mystRenderer.ts` (624 lines) must stay under the 800-line ratchet.
- The layering holds: core does not import the page or the host.
- No new dependency.

## Bug fix: `!include` inside a diagram read from a file

**Verdict: this is a real bug on main `011f0f5e`.** The code shows it:

- The render writes `data-plantuml-base` with the diagram file's real path for `{uml} a.puml`
  (`mystRenderer.ts`: `plantUmlBase: read.path`). For a diagram inside a document pulled in by
  `{include}`, it writes the path of that document (`plantUmlBase: sourcePath`).
- The page sends that base as `from` for every top-level include of the diagram
  (`src/page/modules/plantumlDiagram.ts`: `const parent = from ?? current.base ?? null`, then
  `host({ path, from: parent })`).
- The host refuses any `from` it did not issue in an include answer
  (`src/session/features/plantUml.ts`: `if (message.from !== null && !preview.plantUml.issuedIds.has(message.from))`
  answers `PlantUML file ${message.path} could not be read.`). Only `handleInclude` adds to `issuedIds`.
  The render's bases are never added, so every top-level `!include` of such a diagram is refused.
  The check came with `7886cda0` (fix(security): restrict … page-callable capabilities).
- Why the tests missed it: the page tests set `data-plantuml-base` and use a fake host, and the visual
  stub (`test/visual/renderFixtures.ts`, the `previewPlantUmlInclude` branch) serves any `from`. No test
  runs the real controller against a base written by the real render. CR-524's verifier saw it in a
  harness that used the real controller (`run-more.log` x13, x14).
- What breaks: SwRS DIAG-068 S8 (a `{uml}` file and a diagram of an included document resolve their
  `!include` lines next to their own file) and StRS DIAG-009. DIAG-074 is superseded by DIAG-068 S8.
  DIAG-053 S3 states the gate that causes it.

**Fix.** The host also accepts as `from` the PlantUML include bases that a render of the current
document wrote:

- The render result carries the list of `data-plantuml-base` values it wrote, for example a
  `plantUmlBases` field on the stage or the result.
- The controller adds each base to `issuedIds` when it applies that render, in the same form as the
  ids it issues itself.
- A document switch clears them with the others (`previewManager.ts`, `issuedIds.clear()`).

A `from` that is neither an issued id nor a base of this document's render is still refused, as
today. The read rules do not change: `resolvePlantUmlInclude` still applies the resource policy to the
included file, so the base only chooses the folder.

**Tests (each one fails on `011f0f5e`):**

- `test/session/diagReq.plantuml.requirements.test.ts`, three cases:
  - A real render of a document with `{uml} diagrams/flow.puml`, where `flow.puml` holds
    `!include parts/style.iuml`, gives the base. The real `PlantUmlController` then serves a
    `previewPlantUmlInclude` with `from` equal to that base: `ok: true`, with the text of
    `diagrams/parts/style.iuml`.
  - The same for a `plantuml` fence in a document pulled in by `{include}`.
  - Kept as a control: an invented `from` is still refused.
- If the page's include path can be run end to end in node (as in `test/page/modules/plantumlDiagram.test.ts`
  with the real controller behind the host function), add a test of the drawn figure ending `rendered`.

## Requirements

Rules: `requirements/guidelines/requirements.guidelines.md` and `requirements/guidelines/project.guidelines.md`
("During a change"). Markers go on the code and on each test. Run `just requirements-update`, and add a
dated entry in `requirements/tiers/log.md`. New requirements are `proposed` (`okfreq new … --lifecycle proposed`).

**No approved requirement changes.** StRS DIAG-001 and DIAG-006 are `approved`, and their
`derived_by` is generated. So no new SwRS may derive from them, and their text is not touched.
`02-answers.md` records no agreement to change them. If the coder finds an approved requirement that
must change, the coder stops and reports it to the Chief of Staff (the owner's question), and does not
edit it.

- **New or shared (A8).** One proposed StRS covers a diagram or a chart kept in its own file and shown
  by a directive or an image link: the sister CR's, or a new one ("A writer shows a diagram or chart
  kept in its own file"). Its Main paths: a file directive or link, then the drawing; a refused or
  missing file, then the message. The new SwRS derive from it:
  - `{mermaid}` with a file, and with a body and options;
  - `{vega-lite}` / `{vega}` with a file or a body, the chart's data next to its file;
  - image links of the four extensions (`.json` stays a link);
  - the shared options on the four directives (or rows in the sister's options SwRS).

  For refused paths, the click and the export, the coder adds rows to the sister's SwRS, or new SwRS
  if the sister has none.
- **SwRS DIAG-068:**
  - remove the Known issue;
  - S2 changes from "the caption is not shown" to the caption shown under the figure. This changes the
    intent of an assertion; the reason is decision Q6, and the test and the PR body say so;
  - S4 and S5 change only under A3;
  - S8 adds that the host serves the `!include` lines of those diagrams;
  - add the bug-fix test to its Verification notes.
- **SwRS DIAG-053 S3:** "a `from` that the host never gave in an answer of this document" becomes "a
  `from` that is neither a file the host gave in an answer of this document nor an include base that
  the current render of this document wrote". `src/session/features/plantUml.ts` and the place that
  collects the bases carry the marker.
- **SwRS DIAG-121:** remove the Known issue ("a MyST directive for charts does not exist"). S3 (a
  `json` fence stays code) is kept. **SwRS DIAG-122:** add a scenario: a chart file's data resolves
  next to the file.
- **Proposed StRS DIAG-009** (PlantUML files): the "PUML files" bullet adds the image link and the
  shown options. **Proposed StRS DIAG-015** (charts): the description adds the `{vega-lite}` /
  `{vega}` directives and the image links. Main paths cite only SwRS that derive from them or that
  they `depends_on`.
- **Check only, change only where A6, A7 or A10 change the behaviour:** DIAG-001 (SwRS), DIAG-015,
  DIAG-023, DIAG-123, DIAG-127, DIAG-128, DIAG-129. Their existing tests stay unchanged.
- Deprecated, not touched: DIAG-069 to DIAG-074 and the others superseded.

## Documentation and skill

- `skills/writing-for-markdown-okf-schema-studio/SKILL.md`: update the rows "Diagrams" (line 43) and
  "Charts" (line 44) in place. They list `{mermaid} file.mmd`, `{uml} file.puml`, `{vega-lite} c.vl.json`,
  `{vega} c.vg.json`, the image links `![alt](file.mmd|.puml|.vl.json|.vg.json)`, the options `:alt:`
  `:width:` `:align:` `:caption:` `:name:`, and the fact that a plain `.json` link is not drawn.
  `SKILL.md` has 158 lines and the check refuses more than 160, so extra text goes to
  `references/examples.md`. Every example must render without a diagnostic in
  `test/core/render/writingSkill.test.ts`. An example that names a file needs the test to provide that
  file; otherwise only the table names the file forms. Rules: the writing-skill maintenance guideline
  (self-contained, no repository path).
- `docs/user/plantuml.md` (options shown, image link, includes from a `.puml` file now work),
  `docs/user/charts.md` (directives, image links, data next to the chart file), and the Mermaid section
  of `docs/user/README.md` (the file directive and the image link).
- `CHANGELOG.md` "Unreleased": a `feat` line (file directives and image links for Mermaid, PlantUML and
  Vega, with the shared options) and a `fix` line (`!include` in a `.puml` file or in an included
  document).
- `test/shared/e2eGroups.ts`: the `diagrams` group scope names the file directives and the image links.

## Acceptance criteria and how the Verifier proves them

The Verifier works at the pushed head. Each proof is a command with its output. The before state comes
from a detached worktree of the base (the sister CR's branch, or `origin/main` for the bug fix).

| # | Criterion | Proof |
| --- | --- | --- |
| AC1 | The bug: on the base, a `{uml}` file with a local `!include`, and a fence in a document pulled in by `{include}` with one, end in the error `PlantUML file … could not be read.`; at the head both are drawn | the new tests of `test/session/diagReq.plantuml.requirements.test.ts`, run red at `011f0f5e` (copy the test file into the detached worktree) and green at the head; plus one run of a harness like CR-524's (the real render, the page and the controller, built bundles) that shows `data-render-state="rendered"` for both |
| AC2 | An invented `from` is still refused, and a document switch clears the bases | the same test file (control case), and the DIAG-053 S8 test |
| AC3 | `{mermaid} a.mmd`, `{vega-lite} c.vl.json` and `{vega} c.vg.json` draw the file; `{uml}` / `{plantuml}` still do | new render tests in `test/core/render/` (figure class, the file text, the dependency recorded), and a visual scenario in the `diagrams` group, light and dark, with drawn pictures |
| AC4 | The image links of the four extensions draw; `![x](d.json)` stays as it is on the base | render tests (one per extension, and the `.json` control compared with the base output) and the same visual scenario |
| AC5 | `:alt:`, `:width:`, `:align:`, `:caption:`, `:name:` (and `:label:`) are honoured on each of the four directives, with a file and with a body; a `{ref}` to `:name:` resolves | render tests per kind and option; the `:caption:` test of `plantUmlFile.test.ts` now expects a caption (the reason is written next to it); a screenshot of the visual scenario shows the captions, a narrow figure and right alignment |
| AC6 | A refused path (outside the folders, absolute, missing, over 5 MiB) gives the same message on each kind and form; a missing file draws once it is created | render tests per kind (rows of a table test); the DIAG-068 S4/S5 tests still pass, changed only under A3 |
| AC7 | A changed file draws again, for each kind | render tests: the file is in the render dependencies of each form; PlantUML includes: the DIAG-053 tests |
| AC8 | Errors show the message and the closed source the same way; the theme is followed | the existing DIAG-001/015/023/121/123 tests pass unchanged; new tests for a broken `.mmd` file and a broken `.vl.json` file; the visual scenario shows a broken file of each kind, light and dark |
| AC9 | A click on a diagram read from a file opens the file (A6); a click on a fence does what it does on the base | page test of the click per kind; DIAG-127 tests unchanged |
| AC10 | The HTML export holds the SVG of each form; a Vega chart from a file has tooltips in the preview and none in the export | export tests (as `test/page/chartCsp.test.ts`) for a file-based chart and a file-based Mermaid figure |
| AC11 | The engine script loads only with its figure, including figures from directives and links | DIAG-129 tests extended with a directive-only page and a link-only page |
| AC12 | No regression on fences and `{uml}` | every existing test under `test/` that names Mermaid, PlantUML or Vega passes; `git diff <base>..HEAD -- test/` shows no assertion removed or weakened, except the DIAG-068 S2 caption assertion and those named under A3/A7, each with its reason |
| AC13 | Requirements | `just requirements-lint` and `just requirements-update` (no diff after it); `okfreq validate --check-links --project-root .`; `git diff <base> -- requirements/tiers/strs/diagrams/StRS-MDOKFSTUDIO-DIAG-001.md requirements/tiers/strs/diagrams/StRS-MDOKFSTUDIO-DIAG-006.md` is empty |
| AC14 | Writing skill | `test/core/render/writingSkill.test.ts` passes; `SKILL.md` has at most 160 lines; the table names the four file directives and the image links |
| AC15 | Assumptions A1 to A10 | the round report says, for each one, holds or differs and what was done; the Verifier checks each "holds" against the sister CR's code at the base |
| AC16 | Gates | `just check` and `just preflight` (static stage on Windows); the heavy CI (`gh workflow run ci.yml --ref <branch> -f heavy=true`) is green at the head: visual, integration, acceptance |

## Process notes

- **Early heavy CI applies**: the CR adds visual scenarios.
- **Blast radius 3**: the render pipeline, the page and the host gate all change, so the Inspector
  uses Opus. Rounds: the default limit of 3.
- **Stack**: the base is the sister CR's branch. Rebase whenever it moves.
- **Proposed comment on issue #557**, for the owner to approve. The Chief of Staff posts it, only
  after approval:
  > Alongside the Excalidraw and draw.io work, Mermaid, PlantUML and Vega/Vega-Lite get the same
  > integration: a directive naming a file (`{mermaid} a.mmd`, `{uml} a.puml`, `{vega-lite} c.vl.json`,
  > `{vega} c.vg.json`), an image link that draws the diagram (`![alt](a.puml)`), and the options
  > `:alt:`, `:width:`, `:align:`, `:caption:`, `:name:` on every diagram directive. It also fixes
  > `!include` inside a `.puml` file.

## Out of scope

- Other extensions (`.mermaid`, `.plantuml`, `.pu`, `.iuml`, a plain `.json`).
- `{image}` / `{figure}` naming a diagram file, unless the sister CR's renderer already draws them for
  every registered kind (then the coder adds one test per kind).
- Options on fences; editing a diagram in the preview (2-backlog/P4/drawio-block); new PlantUML or Vega
  engine features; the JAR pipeline beyond receiving the file text.
- Re-recording feature clips.

## Questions for the Chief of Staff

None blocking. A1 to A10 are checked against the sister CR when this CR starts coding. If an
assumption differs in a way that changes what the owner decided (for example, the sister CR does not
open the file on a click), that is a question for the owner before round 1.
