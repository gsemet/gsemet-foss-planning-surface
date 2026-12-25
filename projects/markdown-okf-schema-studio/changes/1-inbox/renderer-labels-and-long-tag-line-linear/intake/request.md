# Render thousands of labels and one long tag line in linear time

Source: performance and security review of 2026-12-23, checked again on `main` at `ab2b3c5a` (2026-12-25).

Two scans of the renderer grow with the square of the input. Both run on the full-render path, on each keystroke, and neither changes the HTML.

1. `resolveAnchorIds` (`src/core/render/mystInlineTransforms.ts:105-109`) calls `html.includes(' id="<label>"')` inside the `replace` callback: one scan of the whole HTML per `(label)=`. Measured on the pass alone (build of 2026-12-17): 2 000 labels in 29 000 lines 775 ms, 4 000 labels 2.9 s, 8 000 labels 11.7 s. With plain paragraphs, the profile puts about 85 % of the render in this callback.
2. `HTML_OPEN_OR_CLOSE` (`src/core/render/incrementalRender.ts:129`, used at 278-280 in `splitIntoRenderChunks`): `[^>]*?` runs to the end of the line for every `<word ` that has no `>`. It runs before any cache. Measured on the regex alone, one line of repeated `<a `: 50 KB 187 ms, 100 KB 1.0 s, 200 KB 5.2 s.

Wanted: both scans in linear time, with the same output on every document. A test per scan that fails on the old code and does not depend on the clock or on the load of the machine (as CR-666 and CR-678 did). The measures before and after, in the pull request.

Not in this change: the scans of the upstream MyST packages on one long line (`markdown-it-myst` citations and roles: 7 to 31 s for one 80 KB line), footnotes, and the stack overflow on thousands of unclosed tags.
