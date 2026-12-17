# Collaborative Flavored Markdown (CFM): official specification

Publish, on the project's GitHub Pages site, the specification of the Markdown flavour the Studio reads and writes today: **Collaborative Flavored Markdown (CFM)**, version 0.1, numbered apart from the Studio. Why: the owner wants a reference in the manner of the GFM spec, easy to learn from, usable by other tools and agents, and worth sharing on X.

- **Content:** what the Studio does today, nothing new, in one page: a GFM base, then five modules: Annotations (plain HTML comments, threads, author, date, resolution, comments on text, code, links, whole diagrams, images and frames of an image), Extensions (radio lists, checkboxes outside lists, colour spans, GitHub alerts, `[TOC]`, wikilinks, context tags, SVG), MyST (directives, footnotes, `{include}`, `{toctree}`, `{contents}`), Diagrams, Properties (front matter, OKF schemas). A tool may claim one module, such as "CFM 0.1, Annotations module".
- **GFM base:** raw HTML included; the page declares where the Studio differs from GFM. `close-the-gfm-gaps` closes those gaps right after, in the same batch.
- **Depth:** the Studio's inventions are defined in full. For what comes from elsewhere (MyST, Mermaid, PlantUML, Vega, Excalidraw, draw.io, OKF): what is supported, one example each, the deviations, a link to the source.
- **Images:** files beside the document and SVG written in it; comments on a web image are announced as not defined yet.
- **Left out:** how a reading tool must behave (the format alone is specified), the legacy comment formats, any change to the format.
- **Page:** `/cfm/` shows the latest version, `/cfm/0.1/` stays online for good; a link in the site's navigation. The same text at a neighbouring `.md` address, announced by the page to tools; "Copy raw text" and "Download .md" buttons. The HTML address always returns HTML.
- **Examples:** the Markdown beside what the Studio really displays, a capture of the real Studio page made when the site is built; the `.md` keeps the source and one sentence on the result.
- **Anchored to the code:** requirements, and every example run by the tests. A Studio change that breaks an example fixes the code, or the specification and its version, in the same pull request; no tolerated deviations from the specification. Every pull request displays every example in a real Chromium, in an existing job.
- **Sharing:** Open Graph and Twitter card; picture: commented Markdown on the left, the highlighted text with its open thread on the right; title and description in answer 18.
- **Licence:** CC BY 4.0 for the specification text; the repository stays MIT.
- **Delivery:** one change, online at the next release after its merge. No personal data in the text, examples or pictures.

Related: CR-623 (GFM spec examples as evidence) brings the example-checking method this CR follows.

Known limits: the acronym has a small clash with Collaborizm's CFM; npm, trademarks and domains were not checked.
