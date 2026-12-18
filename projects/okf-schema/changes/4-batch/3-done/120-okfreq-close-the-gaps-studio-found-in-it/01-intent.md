# okfreq: close the gaps Studio found in its trial of the chunks

Markdown OKF Studio rebuilt its 734 report pages from the chunks and found what it still cannot reproduce. This CR closes those gaps so Studio drops its own report code.

- Percentages and the figures a host's home page needs are in the manifest, overall and per scope: combined coverage, paths total, tested and accepted, scenarios total and tested, stakeholder test coverage, exemptions, known issues, retired counts, and the per-area table.
- Each requirement in the manifest lists `implemented_in_files` and `tested_in_files`, so a host can show code excerpts itself.
- A retired requirement links to its Markdown file.
- The hint under Paths, the scope identifier and the map's drawing have classes of their own; the map's text is not underlined; map coordinates round as Studio expects.
- The search hint text can be changed by the host; the focus ring of the search box keeps a colour variable, and the guide explains how to hide the native clear button.
- The count next to a heading has its own documented colour variable.
- A test covers the "format 2" message.
- Links can leave out `index.html`.
- Manifest format 1 is kept: only additions.
- The guide of `okfreq-neutral-default-theme-and-a-guide` and the skill's `references/embedding.md` describe each addition.

Out of scope: the diagrams (`okfreq-draw-mermaid-diagrams-as-svg-with`); Studio's code.
