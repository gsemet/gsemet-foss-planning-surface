# Hand-off for Markdown OKF Studio

Two steps. First a trial, once this work is merged in okf-schema and before 0.20.0 is released: Studio regenerates its present output from the chunks, with the unreleased code, and reports what is missing. Then the real change, once 0.20.0 is released. Nothing here starts work in Studio: its owner decides there.

**What Studio receives**
- From `okfreq generate-report --html-chunks <dir>`: the page bodies, one file each, in the tree `<scope>/<ID>/index.html`, with map, History, Play, search data, stylesheet and script.
- A JSON manifest with, per page: path, level, title, description, scope, colour, breadcrumb and body file; plus each diagram's Mermaid source, and the scope, path and active state of each requirement ID (`path: null` for a retired one, which has no page).
- Scope titles, descriptions, order and "apart", read from the bundle's `config.yml`. A description comes in two forms: `description` (inline Markdown) and `description_html` (converted, safe to insert).
- The overall figures and the generation date, for its home page. It picks its own SwRS example from the pages of the manifest.
- The documented names that the script expects for History and Search (`#history`, `#search`, `#search-open`, `#search-close`, `#q`, `#results`, `search-index.js`). `/` opens the search; `data-okfreq-slash="off"` on `#search` turns that key off.
- Retired requirements already in the bodies; relative links that stay valid when the tree is kept.
- A frozen example, before the release: the manifest and its JSON Schema. The Chief of Staff of okf-schema gives the link once the change is merged.
- A format number. An unknown number must stop Studio's build with a clear message.

**What Studio does**
1. Raise its minimum okf-schema version.
2. Move the scope list of `test/site/requirementsViewer/scopes.ts` to its `config.yml`.
3. Wrap each body in its own head, header and footer, and place the History and Search controls.
4. Set its cream through the replaceable colours, and restyle or transform anything else in the bodies it needs, by the documented class names. Its rules win over the delivered stylesheet. An agent can do this with the chunks and the installed skill `okfreq` (`references/embedding.md`) alone. Target: exactly the present output of Studio.
5. Delete the custom model, pages, layout, map, viewer script and styles that the report replaces.

**What Studio keeps**: header and navigation, social cards and pictures, the `requirements.html` redirect, footer, links to files at the built commit, home page, drawing of diagrams to SVG at build time, and the performance page reading the manifest.

**Check before deleting**: same URLs, every requirement present, diagrams visible without JavaScript, search and History working.
