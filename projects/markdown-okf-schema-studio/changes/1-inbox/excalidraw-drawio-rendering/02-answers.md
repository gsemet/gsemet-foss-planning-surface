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
