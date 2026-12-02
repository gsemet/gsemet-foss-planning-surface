## Summary

A writer can now keep a Mermaid diagram, a PlantUML diagram or a Vega / Vega-Lite chart in its own file and
show it in the same three ways as an Excalidraw drawing: a fence in the page (as before), a directive that
names a file or holds the source (`{mermaid} a.mmd`, `{uml} a.puml`, `{plantuml} a.puml`,
`{vega-lite} c.vl.json`, `{vega} c.vg.json`), and an image link to the file (`![alt](a.mmd)`, `.puml`,
`.vl.json`, `.vg.json`, alone in its paragraph). Every directive form takes the shared options `:alt:`,
`:width:`, `:align:`, `:caption:` and `:label:` (alias `:name:`), and every kind behaves the same way on an
error, a theme change, a changed file, a refused path, a click, the HTML export and the size limits.

This builds on the common diagram renderer of the previous pull request in the stack. The Mermaid,
PlantUML and Vega fences and the `{uml}` / `{plantuml}` directives move onto it, with the same drawing, texts
and click as before.

Part of #557

## Deliverables

The four kinds are four descriptors in the registry; the file read, the markup, the options and the script
loading come from the shared parts:

```ts
{ id: "vega-lite", label: "Chart", cssName: "vega", sourceSummary: "Chart source",
  fences: ["vega-lite"], directives: ["vega-lite"], extensions: [".vl.json"],
  ownPageModule: true, script: { bundle: "vegaPreview.js", type: "classic", ... } },
```

```mermaid
flowchart LR
  A[fence / directive / image link] --> I[includes pass: shared file read]
  I --> K[per-kind step: PlantUML base, chart data]
  K --> P[diagram figures pass: one figure markup]
  P --> M[page module of the kind draws it]
  M --> Z[sizeDrawnDiagram: width, align, alt]
```

| Before | After |
| --- | --- |
| `{uml}` shown options ignored (caption not shown) | `{uml}` shows `:alt:`, `:width:`, `:align:`, `:caption:`, `:label:` |
| `{mermaid}` is mystmd's directive: a path is an error | `{mermaid} a.mmd` draws the file, with a body as before |
| no directive or link for charts | `{vega-lite}`, `{vega}` and `.vl.json`, `.vg.json` links |
| chart error `details` open, boxes with kind classes only | the shared error layout: `myst-diagram-error`, reason closed |
| Mermaid, PlantUML and Vega each inject their own script | one registry loop; one `vegaPreview.js` tag for both chart kinds |

## Changes

- `src/core/render/`: four descriptors in `diagramKinds.ts` (`"mermaid"` added to the directives mystmd
  defines that the engine removes); `diagramKindSteps.ts` (the per-kind steps after the shared file read:
  PlantUML include base, chart data next to the chart file); `diagramFigures.ts` (collects the PlantUML include
  bases where it writes them); the rules "mermaid diagram", "vega chart" and "plantuml diagram" and
  `resolvePlantUmlFile` are gone.
- `src/session/webview.ts`, `webviewScripts.ts`: the three hand-written script checks are replaced by the
  registry loop.
- Page modules: Mermaid, PlantUML and Vega call `sizeDrawnDiagram` after each draw and copy the diagram's
  alternative text to the drawn picture; the error boxes gain the shared class.
- `injectPlantUmlDiagrams` (JAR path): the injected image carries the width and alternative text.
- Requirements (all `proposed`): SwRS DIAG-134 to DIAG-137 rows per kind, DIAG-143, DIAG-136 S3 (a Mermaid
  text over its 50,000 characters reaches the page whole and Mermaid draws its own limit picture, for a file
  and a fence alike), and the changed SwRS and StRS listed in the log; writing skill, user guide pages, changelog.

## Impacts

The Mermaid, PlantUML and chart figures of every form now share one markup, one set of options and one
error layout. Fences and `{uml}` look and behave as before, apart from the changes listed under "Autonomous
decisions" and "Changed assertions". Screenshots (cream and dark, a file and a fence of each kind, a broken
file of each kind): to be added after the verification.

## Blast radius

Grade: 3. The render pipeline, three page modules and the script injection change for every Mermaid, PlantUML
and Vega figure. Rollback: revert the commits; the requirements and the writing skill revert with them.

## Test plan

- [x] New or changed tests (they fail on the previous code)
- [x] Requirements: SwRS updated or added, markers in code and tests, `just requirements-update`
- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [x] Local gates: `just check` at 41d24a5 and `just preflight` (static stage on Windows) at 7616b4f pass; the
  preflight log `work/gates/preflight-7616b4f6.log` carries to 41d24a5, whose one commit changes only the
  `CHANGELOG.md` PR number
- [x] Review: inspector approved the round's one-line change (worktree on 7616b4f, committed as 41d24a5); the code was approved at 7616b4f (carried from 09a5db2)
- [x] CI green at 41d24a5: static, static-windows, security, visual, visual-2, viewer-graph, report, checks on the pull request;
  the heavy run (`ci.yml` with `heavy=true`, run 46823375441) also green: integration, acceptance, stress

## Autonomous decisions

- Every kind also takes a body in its directive form (`{vega-lite}`, `{vega}`; `{mermaid}` as today); with a
  path and a body that is not only options, the body is drawn.
- A directive picks the kind from its name; an image link picks it from the extension only.
- Relative paths inside a diagram file resolve next to that file: the PlantUML `!include` as today, and
  now the relative data URLs of a chart file.
- Fences take no options, as before.
- The kind classes (`myst-mermaid-figure` …) stay next to the generic ones; dropping them is a later clean-up.
- The script marker of the four kinds is `data-diagram-kind="<id>"`.
- `:class:` on `{mermaid}`, accepted by mystmd and never written by today's markup, is now an unknown
  option: a warning, ignored.
- A chart without `:alt:` is labelled "Chart diagram" on its `svg`.

## Changed assertions

- The `{uml}` `:caption:` assertion (DIAG-068 S2): the caption now shows under the figure; the shared options
  are shown (decision of the previous stack step).
- The chart error test: the reason `details` starts closed, as for Mermaid (shared error layout).
- Exact-markup assertions only gain the generic classes and attributes or `myst-diagram-error`.
- `chartKindOf` now answers for directive and image-link forms (it answered `undefined` for them before,
  because only fences existed).
- The takeover test of `diagramKinds.test.ts` no longer calls the takeover itself: the engine loader removes
  `{mermaid}` from mystmd's directive list for every parse, so the test compares with the parser's saved
  pristine list.
- The `resolvePlantUmlFile` test of `diagramFiles.test.ts` now exercises the shared file read, since the
  function is gone.
- `rawCopy.test.ts`: `uml` is copied raw like the other file directives, and `mermaid` leaves the list of
  whole directives (mystmd no longer parses it, so the entry was dead).
- The scenario count lock of `test/site/e2eGroups.test.ts` goes from 542 to 546 (four new visual scenarios);
  the PlantUML fixture markup of `diagReq.plantuml.requirements.test.ts` takes the generic classes.

## Known gaps

- The visual fixtures show no Mermaid image link and no PlantUML directive; the render tests cover those two
  forms, not a screenshot.
- On Windows without a PlantUML JAR, four older visual scenarios fail the same way on the base; Linux CI is
  the check for them.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
