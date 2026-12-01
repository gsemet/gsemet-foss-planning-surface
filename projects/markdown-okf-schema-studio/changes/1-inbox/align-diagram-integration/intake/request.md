# Align diagram and chart integration: file directive, image link, options

issue: https://github.com/gsemet/markdown-okf-schema-studio/issues/557

Sister CR of 1-inbox/excalidraw-drawio-rendering (user's answers diagrams-native-Q6, Q9 A, Q10 A, in that folder's 02-answers.md), built on its common diagram renderer. One model for Mermaid, PlantUML and Vega as for Excalidraw and draw.io:
- file directive: `{mermaid} a.mmd` (new, sphinxcontrib-mermaid's form), `{uml}`/`{plantuml} a.puml` (exists), `{vega-lite} chart.vl.json`, `{vega} chart.vg.json` (new);
- image link draws the diagram: `![alt](a.puml)`, `.mmd`, `.vl.json`, `.vg.json` (a plain .json stays a link);
- the shared options honoured everywhere: :alt:, :width:, :align:, :caption:, :name: (today accepted and ignored on {uml});
- the shared behaviours: one error display with the source, theme followed, external file changed redraws, path outside the workspace refused with one message, click on a file's diagram opens it, HTML export holds the SVG (Vega keeps hover tooltips in the preview only), same size limits.
Also check the Foreman's report from CR-524 (work/verify.md, last section): an !include inside a diagram read from a .puml file is refused with 'PlantUML file X could not be read.', seemingly against SwRS-MDOKFSTUDIO-DIAG-068 and DIAG-074 (seen in a browser harness only).