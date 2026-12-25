# An exported HTML file makes no remote request

Source: performance and security review of 2026-12-23, checked again on `main` at `ab2b3c5a` (2026-12-25). The chain was read end to end and the Vega step reproduced in Node; the export itself was not run.

`SECURITY.md` says: "An HTML export embeds the local images and leaves the others out." A document can still make an exported file call a remote server when someone opens it.

- The exported document has no Content Security Policy (`src/core/export/htmlExport.ts:77-90`).
- The last guard of the export (`guardAttributes`, `src/core/export/exportContent.ts:299-309`) drops a `style` attribute only when it holds `javascript:` or a `vscode-…` URL. A `url(https://…)` stays.
- A `vega` fence with `{"signals":[{"name":"cursor","value":"url(https://attacker.example/c.png), auto"}],"marks":[]}`, or a `vega-lite` fence with the same value in `params`, makes Vega set `style.cursor` on the chart's container. The snapshot is the `outerHTML` of the content (`src/page/modules/exportSnapshot.ts:72-94`), so the value is written as a `style` attribute.
- In the live preview and in the embedded Studio the request is blocked by `img-src`. Only the exported file is exposed: it tells the attacker's server the address and the time of each opening. No script runs.

Wanted: an exported file makes no remote request, whatever the document holds: it carries its own policy, and no attribute of its content names a remote resource. Links the reader clicks stay as they are. A test that fails on the old code with the chart above, and one per place a remote `url(` can sit. `SECURITY.md` stays true as written.

Same family, to decide in the specification: the sanitizer keeps remote `href` and `url()` on SVG `image`, `use` and presentation attributes (`src/core/security/html-sanitizer.ts:80-96, 458-469, 506-533`). No document reaches it today (the renderer rebuilds raw HTML and SVG from allow-lists first), but the export would ship them.
