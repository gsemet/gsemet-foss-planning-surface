# Hand-off for Markdown OKF Studio

To start once okf-schema has released the version that carries this work (0.20.0, held for it). Nothing here starts work in Studio: its owner decides there.

**What Studio receives**
- The page bodies in the tree `<scope>/<ID>/index.html`, with map, History, Play, search data, stylesheet and script.
- A JSON manifest with, per page: path, level, title, description, scope, colour, breadcrumb and body; plus each diagram's Mermaid source, and the scope, path and active state of each requirement ID.
- Scope titles, descriptions, order and "apart", read from the bundle's `config.yml`.
- A format number. An unknown number must stop Studio's build with a clear message.

**What Studio does**
1. Raise its minimum okf-schema version.
2. Move the scope list of `test/site/requirementsViewer/scopes.ts` to its `config.yml`.
3. Wrap each body in its own head, header and footer, and place the History and Search controls.
4. Set its cream through the replaceable colours.
5. Delete the custom model, pages, layout, map, viewer script and styles that the report replaces.

**What Studio keeps**: header and navigation, social cards and pictures, the `requirements.html` redirect, footer, links to files at the built commit, home page, drawing of diagrams to SVG at build time, and the performance page reading the manifest.

**Check before deleting**: same URLs, every requirement present, diagrams visible without JavaScript, search and History working.
