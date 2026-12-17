# okfreq: neutral default theme and a guide to embedding the chunks

The report's default look has no warm tint, so a host such as Markdown OKF Studio sets as few colour variables as possible, and a host has a guide that teaches the whole embedding.

- Every default colour of the report is neutral: text, links, focus ring, map apart colour and the backgrounds and greys of `okfreq-white-theme-publish-report`. The `--okfreq-*` names stay the same.
- A host that wants another look sets variables only. Studio's cream needs the variables of its own palette and no class rule.
- A how-to guide in `docs/source/` teaches a host to embed the report: generate the chunks, read the manifest, place the pages, the History and Search controls, the variables and classes to override, light and dark, the format number check, and what to verify. Today the reference pages describe the formats but no guide walks through an embedding.
- The skill's `references/embedding.md` is complete for the same tasks, is shipped, and `SKILL.md` routes to it.
- okf-schema's own published report and its Read the Docs view keep working with the neutral defaults.

Out of scope: the contract changes of `okfreq-close-the-gaps-studio-found-in-it` and the diagrams of `okfreq-draw-mermaid-diagrams-as-svg-with`: each documents its own additions in this guide.
