# Answers

Short name: `export-remote`

Destination: running batch batch-16.
The owner (2026-12-25, Griller session "revue perf et sécurité"), verbatim, on the lot of corrections the review recommended (this item is one of them): "ok pour 2 , a griller tout de suite et mettre dans le batch"

No question to the owner: the change makes the exported file do what `SECURITY.md` already says.

Routine points (Griller):

1. The exported file carries its own Content Security Policy, which allows what the export embeds (its style sheets, its images and fonts as `data:`) and nothing remote. The export holds no script today; the policy allows none.
2. The last guard of the export removes a remote `url(` from every attribute that can hold one (`style` and the SVG presentation attributes), and a remote `href` on an SVG `image` or `use`. A local `url(#id)` stays: the gradients of a chart must still draw.
3. Links the reader clicks (`http`, `https`, `mailto`) stay as today.
4. The same hardening in the sanitizer of the preview (remote `href` and `url()` on SVG `image`, `use` and presentation attributes) is in, as defence in depth: no document reaches it today, so it changes no rendering. If it turns out to change one, that part is left out and reported.
5. Tests that fail on the old code: the Vega `cursor` chart of the request, and one case per attribute family. One test opens an exported file in Chromium with a remote reference planted and checks that no request leaves.
6. `SECURITY.md` keeps its sentence; the release notes get one line.

Spec critic: due (a security promise, the export and the sanitizer, what a reader of an exported file gets).

Griller (2026-12-25), on the first specification: reviewed against the six points, nothing dropped. The writer measured that a mark's colour leaks as the `cursor` does; both are in. Its two questions are routine points, settled here for the writer's next run:

7. The last guard of the export covers every place an address can sit, by the same rule (kept: `#id` and `data:`): also `src`, `srcset` and `poster` on media elements, `background`, `href` on `feImage`, and the SMIL animation values (`to`, `from`, `by`, `values`). The request asks that no attribute names a remote resource; point 2 named only the cases known then. One test case per place. The policy stays the first barrier; this one holds when the content is pasted into a page without it.
8. `docs/security-evidence.md` (the item on the exported file) names the policy and its test, and "Export to HTML" in `docs/user/toolbar.md` says that opening the file contacts no server: one sentence each.
