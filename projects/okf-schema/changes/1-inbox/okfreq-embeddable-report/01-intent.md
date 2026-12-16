# okfreq: report pages another site can embed, with a manifest

A site such as Markdown OKF Studio can show the okf-schema requirements report inside its own frame, without redeveloping the map and the views.

- `okfreq` can deliver the page bodies without head, header and footer, with the same tree and relative links as today's site.
- A JSON manifest describes each page: path, level, title, description, scope, colour, breadcrumb (text and target) and body. It also carries the Mermaid source of each use case diagram, so a host can draw it at build time.
- The History and Search controls are outside the bodies: the host places them.
- A host can find, for a requirement ID, its scope, its path and whether it is active.
- The report's styles do not change the rest of the host's page, and its colours are settings the host can replace.
- The manifest and the JSON report are documented, stable contracts with a format number: an addition keeps it, a removal or a rename raises it and is in the release notes.

Out of scope: changing Studio's code; drawing Mermaid to SVG in okf-schema; a standalone web component.
Needs: the scope titles of `okfreq-a-description-per-scope-in-config`.
