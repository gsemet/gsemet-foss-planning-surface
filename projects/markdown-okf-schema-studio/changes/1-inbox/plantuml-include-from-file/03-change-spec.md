# Fix !include in a PlantUML diagram read from a file or an included doc

Short name: `include-fix`. Repository: `gsemet/markdown-okf-schema-studio`. Base: `origin/main`
`860e9424`, not stacked. Facts read at `860e9424`. Related issue: #557 (not closed by this change,
see "Issue #557").

## Goal

A writer who keeps a PlantUML diagram in its own file (`{uml} diagrams/flow.puml`) and splits it with
`!include parts/style.iuml` sees the assembled diagram in the preview, with the built-in engine. The
same holds for a `plantuml` fence or a `{uml}` directive inside a Markdown document pulled in by
`{include}`. Today, on main, both end in the error `PlantUML file parts/style.iuml could not be read.`,
although SwRS DIAG-068 S8 and StRS DIAG-009 promise that such a diagram resolves its `!include` lines
next to its own file.

## Diagnosis (read at `860e9424`)

- The render writes `data-plantuml-base` with the real path of the diagram file for `{uml} a.puml`
  (`src/core/render/mystRenderer.ts:209`, `plantUmlBase: read.path`), and with the path of the included
  document for a diagram inside a document pulled in by `{include}` (`mystRenderer.ts:292`,
  `plantUmlBase: sourcePath`). `src/core/render/mystNormalize.ts:214-216` turns it into the attribute.
- The page sends that base as `from` of every top-level include of the diagram
  (`src/page/modules/plantumlDiagram.ts:478` reads the attribute; `:312`
  `const parent = from ?? current.base ?? null`).
- The host refuses every `from` it did not issue itself in an include answer
  (`src/session/features/plantUml.ts:138`: `if (message.from !== null && !preview.plantUml.issuedIds.has(message.from))`
  answers `PlantUML file ${message.path} could not be read.`). Only `handleInclude` adds to `issuedIds`
  (`plantUml.ts:151`). The render's bases are never added, so every top-level `!include` of such a
  diagram is refused. The check came with `7886cda0` (fix(security): restrict page-callable capabilities,
  2026-10-28), after the feature `7149d6d9`.
- Why the tests missed it: the page tests set `data-plantuml-base` and use a fake host
  (`test/page/modules/plantumlDiagram.test.ts:280`, `:292`, `:485`); the visual stub
  (`test/visual/renderFixtures.ts:297-313`, the `previewPlantUmlInclude` branch) serves any `from`. No
  test runs the real controller against a base written by the real render.
- Proof seen: CR-524's verifier ran the real render, page and controller on built bundles; cases x13 and
  x14 (a `.puml` file that includes another file) end in `PlantUML file x-json.puml could not be read.`
  (`changes/4-batch/3-done/524-correct-swrs-diag-032-after-cr-521-s-mer/work/verifier/run-more.log`,
  lines 15-16, and the same for yaml and ebnf). The included-document case was not run there (its
  `verify.md` line 233); it rests on the code above, which is the same gate.

## Decisions

From `02-answers.md`:

1. Own CR on `origin/main`, not stacked (owner, diagram-align-Q1 A, 2026-12-01). The fix does not wait
   for the diagram renderer of the sister CRs.
2. Short name `include-fix`; running batch batch-11.
3. Issue #557's posted comment already announces the fix; the PR references #557 and does not close it.

Taken in this specification on the Chief of Staff's order (critic-1 finding 5 of
`../align-diagram-integration/work/critic-1.md`), to list under "Autonomous decisions" in the PR body:

4. **Which renders' bases are accepted.** The host accepts as `from` a base written by **any render of
   the current document that the preview applied since it last followed another document** (or since
   it opened), not only the latest render. Reason: the host already answers a page several renders
   behind on the same document (SwRS TRUST-065: its "document" gate passes `previewPlantUmlInclude`
   "even one render behind", and its scenario table answers "previewPlantUmlInclude addressed to the
   current document from a page one render behind"; `test/session/diagReq.plantuml.requirements.test.ts:27`,
   `@tests_req SwRS-MDOKFSTUDIO-TRUST-065#S3` and `#S4`, asserts "a page behind by several renders is
   still answered"), and the ids the host issues already live that long. Accepting only the latest
   render's bases would refuse the includes of a page one render behind, which TRUST-065 answers.
   The Chief of Staff kept this rule (2026-12-01).
5. **The bases share the 1024-entry bound of the issued ids.** They are remembered in the same
   `issuedIds` set (`PlantUmlIncludeWatch`, `src/core/render/plantUmlIncludes.ts:125-149`, limit 1024,
   least recently remembered dropped first) and cleared with it on a document switch
   (`src/session/previewManager.ts:628`). DIAG-053 S8 row 3 then applies to them: a base dropped from
   the 1024 remembered ids is refused as an unissued id. Every applied render remembers all its bases
   again, so the bases of the page the preview shows are the most recent entries; one is dropped only
   when more than 1024 other ids were remembered after that render. Two cases:
   - more than 1024 include answers between two renders: the next render brings the dropped base back;
   - more than 1024 distinct bases in one render (the include budget of 2000 expansions allows it):
     `PlantUmlIncludeWatch.remember` (`src/core/render/plantUmlIncludes.ts:130-136`) drops that render's
     first bases while it remembers its last ones, again on every render, so those first bases stay
     refused. This is a known limit, written as a Known issue of DIAG-053 (see "Requirements"); the
     bound is not raised.

   Reason: one bound and one clear for every `from` the host accepts; no second set to bound and clear.
   The Chief of Staff kept this rule (2026-12-01).
6. **The bases come from the render, not from the HTML.** The render collects the base values it
   writes and hands them over as data; the host never reads `data-plantuml-base` back from the HTML.
   So a raw-HTML `data-plantuml-base` written in a document gives no accepted `from`.
7. **The bases are remembered before the page can ask, and only for a render that is shown.** The
   host remembers them after the last `isShowable` check of `showPreview`
   (`src/session/features/rendering.ts:274`, the one after the awaits of `previewLocalResourceRoots` and
   `buildPreviewWebviewHtml`) and before it posts the HTML or the content patch, so the page's first
   include request finds them. Not after the first check (`rendering.ts:201`): a document switch during
   those awaits clears `issuedIds` (`src/session/previewManager.ts:628`), and bases remembered before it
   would survive into the next document.

## What changes

### Render: collect the bases (`src/core`)

- `src/core/render/mystRenderer.ts`: the render records each value it gives to `plantUmlBase` (lines
  209 and 292) in a set of the render state, next to `dependencies`, and returns it as
  `plantUmlBases: string[]` with the HTML. Either the two writing places or the attribute writer of
  `mystNormalize.ts:214-216` may collect them; the list must equal the set of `data-plantuml-base`
  values the HTML holds. Line 209 runs for a `{uml}` directive of the document itself as well as of an
  included document: both are bases.
- `src/core/render/renderPipeline.ts`: `SourceRenderOutput` gains `plantUmlBases: string[]` (plain data,
  so it crosses the worker of `src/node-services/renderWorker.ts` unchanged); `renderPreviewSource`
  fills it; `RenderStage` gains `plantUmlBases: readonly string[]`, `[]` in `createStage` and for the
  test override (`renderOverride`), set from the source render like `stage.dependencies` (line 332).
- The values are the strings the render writes, unchanged: the real paths `readBoundedText` returns,
  the same form as the ids `handleInclude` issues (`answer.id = read.path`).

### Host: accept the bases (`src/session`)

- `src/session/features/plantUml.ts`: a method of `PlantUmlController` (for example
  `rememberRenderBases(preview, stage)`) remembers each base of the stage in
  `preview.plantUml.issuedIds`. The gate at line 138 and its refusal text do not change. The
  `PlantUmlState.issuedIds` comment says it holds the ids the host gave and the bases of the renders of
  this document.
- `src/session/features/rendering.ts`, `showPreview`: calls it for the render it applies, after the
  second `isShowable` check (line 274, after the last await) and before `postContentPatch` or
  `assignWebviewHtml` (decision 7). A render that fails either check adds nothing.
- `src/session/previewManager.ts:628`: unchanged; the document switch clears the bases with the ids.
- The read rules do not change: `resolvePlantUmlInclude` still applies the resource policy to the
  included file; the base only chooses the folder a relative name resolves in. A `from` that is neither
  an issued id nor a remembered base is refused as today; the Java engine is refused as today.

### Size and layering

`rendering.ts` has 608 lines, `mystRenderer.ts` 624, `plantUml.ts` 169: all stay under the 800-line
ratchet. Core does not import the session. No new dependency.

### Documentation

- `docs/user/plantuml.md` line 31: a top-level include is relative to the document, to the `.puml` file
  of a `{uml}` diagram, or to the included document a diagram sits in.
- `CHANGELOG.md`, `## Unreleased`: a fix line, for example "A PlantUML diagram read from a `.puml` file,
  or written in a document pulled in by `{include}`, draws its `!include` files again with the built-in
  engine, where it showed `could not be read`", ending `(CR-<n> include-fix, PR #<n>, issue #557)`.
- The writing skill does not change: no rendered syntax changes.

## Requirements

Rules: `requirements/guidelines/requirements.guidelines.md` and `requirements/guidelines/project.guidelines.md`
("During a change"). No approved requirement changes: DIAG-053 and DIAG-068 are `proposed`; StRS
DIAG-006 (approved, a parent of DIAG-053) and StRS DIAG-009 are not touched.

- **SwRS DIAG-053 S3**, the WHEN line: "or the request names a `from` that is neither an id the host
  gave in an answer of this document nor an include base written by a render of this document that the
  preview applied, since the preview last followed another document". The THEN line: "a `from` of null
  (the document itself) and a `from` the host issued are served as before, and a render's include base
  is served".
  The scenario title may stay.
- **SwRS DIAG-053 S8**: the table speaks of "the issued ids and render bases".
  - Row 3 becomes: "An include whose parent id or render base was dropped from the 1024 remembered ids |
    refused as an unissued id".
  - Row 4 becomes: "... the include watch, the issued file ids and the render bases are empty ...".
  - A new row: "A render applied again after its base was dropped | the base is remembered again and its
    includes are served".
  - Add a Verification note per new test (below).
- **SwRS DIAG-053, Known issues**: add "A render that writes more than 1024 distinct include bases
  keeps only its last 1024: the first ones are dropped again on every render, and their top-level
  includes are refused as unissued ids."
- **SwRS DIAG-068 S8**: add a sentence under the scenario: "The host serves the top-level `!include`
  lines of such a diagram from that base (SwRS-MDOKFSTUDIO-DIAG-053 S3)". No new row: a `{uml}` file
  of the previewed document is already S1. Add the session test to its Verification notes.
- Markers: `@implements_req SwRS-MDOKFSTUDIO-DIAG-053` on the new controller method, on the call in
  `rendering.ts` and on the collection in `mystRenderer.ts`; `@tests_req ...DIAG-053#S3`, `#S8` and
  `...DIAG-068#S8` on the new tests.
- `just requirements-update` (no diff after it), and a dated entry in `requirements/tiers/log.md`
  ("Changed: ... (SwRS-MDOKFSTUDIO-DIAG-053 S3, S8; SwRS-MDOKFSTUDIO-DIAG-068 S8)"), with the reason: a
  bug, the gate refused the bases DIAG-068 S8 writes.

## Tests (each new one fails at `860e9424`)

1. `test/core/render/plantUmlFile.test.ts`: a real render (`renderPreviewSource` with the node file
   system) of a document with `{uml} diagrams/flow.puml`, an `{include}` of `sub/part.md` that holds a
   `plantuml` fence and a `{uml}` of `inner.puml`, and a `plantuml` fence in the document itself.
   `plantUmlBases` holds exactly the `data-plantuml-base` values of the HTML (the real paths of
   `diagrams/flow.puml`, `sub/part.md` and `sub/inner.puml`); the document's own fence adds none.
2. `test/node-services/renderWorker.test.ts`: if it already runs a real render through the worker, it
   also asserts that `plantUmlBases` arrives; otherwise nothing is added there.
3. `test/session/diagReq.plantuml.requirements.test.ts`, with real files in a temporary folder and the
   real `PlantUmlController` (in the shape of the test at line 241):
   - the bases of test 1's real render are remembered; a `previewPlantUmlInclude` of
     `parts/style.iuml` with `from` equal to the `flow.puml` base answers `ok: true` with the text of
     `diagrams/parts/style.iuml`; a nested include with `from` equal to the id of that answer is served;
   - the same for the fence of the included document (`from` = the `sub/part.md` base, a file next to
     it);
   - control, kept: an invented `from` is still refused with `PlantUML file ... could not be read.`;
   - the bound: after the base, 1024 other ids are remembered; the base is refused; a render applied
     again makes it served (S8 row 3 and the new row);
   - the switch: the existing test "the include watch is emptied when the preview follows another
     document" also asserts that `issuedIds` is empty, a remembered base included.
4. The apply path: a test fails if `showPreview` stops remembering the bases, remembers them after
   it posts the HTML, or remembers them before its second `isShowable` check. Either drive
   `RenderingController.updatePreview` with a mocked manager and check the order of the two calls, or
   an equivalent the coder names in the round report. A case switches the preview to another document
   while `showPreview` awaits (`previewLocalResourceRoots` or `buildPreviewWebviewHtml`): after it,
   `issuedIds` holds none of that render's bases.
5. Optional: if `test/page/modules/plantumlDiagram.test.ts` can run the page's include path with the
   real controller behind its host function, a figure with a `{uml}` base ends `rendered`.

## Host and default matrix

| Engine and trust | Before | After |
| --- | --- | --- |
| Built-in engine (the default), trusted workspace | top-level `!include` of a `{uml}` file or an included document refused | served from the folder of the base, inside the workspace |
| Built-in engine, Restricted Mode | refused | served only when the file is in the document's folder or below (resource policy unchanged) |
| `useJar` on, trusted | the host serves no include (the JAR reads them) | unchanged |
| Host without `capabilities.processes` | always built-in: as row 1 | as row 1 |

## Acceptance criteria and how the Verifier proves them

The Verifier works at the pushed head. The before state comes from a detached worktree of `860e9424`.

| # | Criterion | Proof |
| --- | --- | --- |
| AC1 | On the base, a `{uml}` file with a local `!include`, and a `plantuml` fence with one in a document pulled in by `{include}`, end in `PlantUML file ... could not be read.`; at the head both are drawn | a run of a harness like CR-524's (`.../524-correct-swrs-diag-032-after-cr-521-s-mer/work/verifier/harness.cjs`: the real render, page and controller, built bundles) on both cases, at the base and at the head: `data-render-state="error"` with that message, then `data-render-state="rendered"`; the log of both runs |
| AC2 | The new tests guard the fix (test 4 with its switch-during-await case) | tests 1, 3 and 4 pass at the head; copied into the base worktree they fail; the Verifier shows both runs |
| AC3 | An invented `from` is still refused; a document switch clears the bases; a base dropped from the 1024 ids is refused until a render brings it back | test 3 (control, switch and bound cases) |
| AC4 | The read rules are unchanged | `git diff 860e9424..HEAD -- src/core/render/plantUmlIncludes.ts src/core/security/` is empty apart from comments; the DIAG-054 to DIAG-061 tests pass unchanged |
| AC5 | No regression | every existing test passes; `git diff 860e9424..HEAD -- test/` removes or weakens no assertion |
| AC6 | Requirements | `just requirements-lint`; `just requirements-update` leaves no diff; DIAG-053 S3/S8 and DIAG-068 S8 read as above; `requirements/tiers/log.md` has the entry; `git diff 860e9424 -- requirements/tiers/strs/` is empty |
| AC7 | Docs | `docs/user/plantuml.md` and the CHANGELOG line as above; `just release-notes-check` |
| AC8 | Gates | `just check` and `just preflight` (static stage on Windows); CI green at the head |

## Issue #557

- No `issue:` line: the change does not come from #557 (Excalidraw and draw.io), whose posted comment
  only announces this fix; the project rule ("GitHub issues" in `.agents/guidelines/pull-request.guidelines.md`)
  turns an `issue:` line into `Fixes #N`, which would close it.
- The PR body says "Part of #557" in its Summary, with no closing keyword (`Fixes`, `Closes`,
  `Resolves`); the CHANGELOG line carries `issue #557`.
- No new comment on the issue is proposed: the posted one already announces the fix.

## Process notes

- No visual scenario: the visual stub serves any `from`, so it cannot show this bug. No early heavy CI.
- The change touches a security gate (`7886cda0`): the Inspector runs on Opus (Chief of Staff,
  2026-12-01) and checks that no `from` other than an issued id or a render's base is accepted, that the
  bases come from the render's data, not the HTML, and that they are remembered only after the last
  `isShowable` check.
- This CR lands before `1-inbox/excalidraw-drawio-rendering`, which moves the `{uml}` read into
  `resolveDiagramFiles` and replaces `plantUmlBase` with `data.diagramFilePath`. There, `plantUmlBases`
  must stay filled from the new place; this CR's test 1 guards it. The Chief of Staff carries this note
  to that CR.
- `../align-diagram-integration/03-change-spec.md` loses its "Bug fix" section, its DIAG-053 S3 /
  DIAG-068 S8 lines on the fix and its fix CHANGELOG line; that edit belongs to that CR's spec writer.

## Out of scope

- The page's include logic, the include limits (DIAG-061), the resource policy and the JAR path.
- Mermaid, Vega, the file directives and image links of `align-diagram-integration`.
- Any change to the refusal texts.

## Questions for the Chief of Staff

None. Settled on 2026-12-01: decisions 4 and 5 stay as written (the bases live as long as the issued
ids); the Inspector uses Opus.
