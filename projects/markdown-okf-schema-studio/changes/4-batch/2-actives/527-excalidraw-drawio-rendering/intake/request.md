# Native Excalidraw and draw.io diagram rendering

issue: https://github.com/gsemet/markdown-okf-schema-studio/issues/557

Render Excalidraw (.excalidraw JSON, `excalidraw` fences) and draw.io (.drawio XML, `drawio` fences) diagrams natively in the preview, also from image links to the files (paths relative to the document). Entirely local: no server, no CDN, no network; bundled assets; SVG output; responsive. A common diagram renderer abstraction for future formats. Rendering only; editing later. Overlaps the backlog item 2-backlog/P4/drawio-block (inline editor, include, SVG sidecar). Full request and acceptance criteria: the issue.