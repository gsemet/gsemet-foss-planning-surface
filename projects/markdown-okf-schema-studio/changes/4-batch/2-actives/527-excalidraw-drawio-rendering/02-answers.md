# Answers

Short name: `diagrams-native`

Source: issue https://github.com/gsemet/markdown-okf-schema-studio/issues/557. Related: 2-backlog/P4/drawio-block (inline editor, include, SVG sidecar).

## Series 1 (2026-12-01)

1. diagrams-native-Q1, split: "A. Socle+Excalidraw, puis draw.io". This CR: the common diagram renderer and Excalidraw. draw.io goes to its own CR, filed as 1-inbox/drawio-rendering, built on this one.
2. diagrams-native-Q2, Excalidraw engine: "A. Lib officielle, à la demande". The official library (`exportToSvg`), in a bundle loaded only when the page has an Excalidraw diagram, like Mermaid.
3. diagrams-native-Q3, draw.io engine: "A. Viewer statique officiel". For the draw.io CR: the official static viewer (Apache 2) in an on-demand bundle; checked first to run with no network under the webview's CSP, else back to the user.
4. diagrams-native-Q4, dark theme: "A. Suit l'aperçu". The diagram follows the preview's theme, as Mermaid and PlantUML do.

Proposed, no question: image links to the files (`![x](a.excalidraw)`) are in (the issue's criteria); 2-backlog/P4/drawio-block stays as the editing follow-up, linked; the writing skill is updated in the same PR.

Destination: running batch batch-11.

## Series 2 (2026-12-01): integration syntax

Found at grill (main 011f0f5e): Mermaid has only its fence; PlantUML has its fence and `{uml}` / `{plantuml} file.puml`, whose options (`:caption:` …) are accepted and ignored (src/core/render/mystNormalize.ts); no diagram renders from an image link.

5. diagrams-native-Q5, in-page: "A. Bloc excalidraw/drawio". `excalidraw` and `drawio` fences holding the JSON or XML.
6. diagrams-native-Q6, a separate file: "Et fait pareil pour un puml externe. D'autres recommandations proches ? Il faut aligner aux max les comportements". Read as: the directive AND the image link, and one model for every diagram kind. This CR: `{excalidraw} a.excalidraw` and `![alt](a.excalidraw)`, with the shared options `:alt:`, `:width:`, `:align:`, `:caption:` (a caption as `{figure}`), `:name:` (a `{ref}` target) honoured; the shared behaviours: an error shows the message and the source the same way, the theme is followed, an external file changed redraws, a path outside the workspace is refused with one message, a click on a file's diagram opens the file, the HTML export holds the SVG, the same size limits.
7. diagrams-native-Q7, exports holding their scene (`.excalidraw.svg`, `.drawio.svg`, `.drawio.png`): "A. Images, sans moteur". Shown as plain images.
8. diagrams-native-Q8, draw.io directive name: "A. {drawio}".
9. diagrams-native-Q9, aligning Mermaid and PlantUML: "A. CR sœur". A sister CR, 1-inbox/align-diagram-integration, built on this CR's common renderer, also in batch-11.
10. diagrams-native-Q10, Vega: first "Pourquoi tu penses que Vega ne doit pas être aligné ?", then "A. Oui, aligné". In the sister CR: `{vega-lite} chart.vl.json`, `{vega} chart.vg.json`, image links on those two extensions (a plain `.json` stays a link), the same options and behaviours; the preview keeps the hover tooltips, the HTML export the static SVG.

Issue comment on #557 (one comment for diagrams-native and diagram-align): approved by the owner ("Yes, post it", 2026-12-01) and posted the same day.

## Series 3 (2026-12-01): from the spec critic

11. diagrams-native-Q11, options per kind: "A. Yes, per kind". Each kind's descriptor declares its extra options (for example `:page:` for draw.io); they reach `draw` and are part of the cache key; the draw.io CR decides how to use them.
