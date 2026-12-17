# Answer of the Markdown OKF Studio Chief of Staff (2026-12-16)

A technical reading of Studio's code at `main`, not a decision of the owner. Thread 9025ac4b-7800-4784-8ef2-8590daf3e684. It has not read the Python port.

- **Form.** It prefers page bodies plus a JSON manifest that its build wraps. Its head tags, site header, footer and cards are TypeScript shared with the gallery and the performance page, so a template with placeholders would duplicate them.
- **Manifest, per page.** Path, level, title, description, scope, colour, breadcrumb (text and target path), and the body. The History and Search controls stay out of the body: Studio puts them in its header.
- **Needed before Studio can delete its generator.** The tree and URLs `<scope>/<ID>/index.html`, bodies, metro map, History, Play, search data, breadcrumbs, and the Mermaid source of each use case diagram in the manifest.
- **Studio keeps.** Site header and navigation, social card tags and pictures, the `requirements.html` redirect, its footer and its links to repository files at the built commit, its home page, and the drawing of diagrams to SVG at build time.
- **Mermaid.** Drawn in the browser only is not acceptable for its site: without JavaScript the diagram is absent. With the source in the manifest, it keeps drawing the SVG itself, and that does not block the deletion.
- **Performance page.** It needs, per requirement ID: scope, path and active or not.
- **Stylesheet.** Studio's is its shared site CSS followed by `viewer.css`; the viewer shares colour tokens with the rest of the site.

Checked by the Griller in okf-schema at d6e439c: the port already writes the same tree and URLs, the neutral home page, and loads `mermaid.min.js` only on pages with a diagram, not on every page as the answer says.
