## Summary

Diagrams kept in their own file or written in the page each had their own path through the
extension: their own syntax, options, error texts and loading. This pull request adds one common
diagram renderer (a registry of diagram kinds, one host pipeline and one page runtime), so that a
new kind of diagram needs a descriptor, a drawer and a bundle only. Excalidraw is its first kind.
(State of the branch at the first commit: the common renderer, with no kind registered yet.)

Part of #557

## Deliverables

A diagram kind is declared once and the shared parts read the declaration:

```ts
const kind: DiagramKindDescriptor = {
  id: "excalidraw", label: "Excalidraw",
  fences: ["excalidraw"], directives: ["excalidraw"], extensions: [".excalidraw"],
  plainImageSuffixes: [".excalidraw.svg", ".excalidraw.png"],
  sourceLanguage: "json", options: [], ownPageModule: false,
  script: { bundle: "excalidrawPreview.js", attribute: "data-sphinx-preview-excalidraw", type: "classic" },
};
```

```mermaid
flowchart LR
  F[fence / directive / image link] --> P[diagram figures pass]
  P --> M[one figure markup]
  M --> R[page runtime: queue, cache, theme, errors, sizing]
  K[kind descriptor] --> P
  K --> S[script injection]
  D[drawer in the kind's bundle] --> R
```

## Changes

- `src/core/render/diagramKinds.ts`: the registry; `diagramDirective.ts`, `diagramFigures.ts`,
  `diagramFiles.ts` (bounded file read), `includeBudget.ts`, `diagramRefusal.ts`, `diagramSites.ts`:
  the shared pipeline; `core/directives/diagram.ts`: sanitizer rules.
- `src/page/modules/diagramRuntime.ts`: the page runtime; `src/session/webviewScripts.ts`: script
  injection from the registry.
- Generic classes replace kind lists in export, copy, comments, width and find.

## Impacts

No visual change at this commit: no kind is registered yet.

## Blast radius

Grade: 3. Render pipeline, page runtime and script injection. The Mermaid, PlantUML and Vega fences keep
their markup and their script checks; the PlantUML file read now goes through the shared bounded read
and its refusal texts through the shared module (the words are unchanged). Rollback: revert the series.

## Contract for the sister kinds

The table "The interface the sister CRs plug into" of the specification is written here in the final body.

## Test plan

- [ ] New or changed tests (they fail on the previous code)
- [ ] Requirements: SwRS updated or added, markers in code and tests, `just requirements-update` (next commit)
- [ ] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md` (next commit)
- [ ] Local gates: `just check` pass; unit suite 5657 tests, 0 fail
- [ ] Review
- [ ] CI green

## Autonomous decisions

See the specification's D1 to D8 (to be written out at the final body).

🤖 Generated with [Claude Code](https://claude.com/claude-code)
