# Round 1b

S1 of SwRS-MDOKFSTUDIO-LIFE-069 reworded (CRLF kept, test reference kept). Changed line:

```diff
-- THEN the host posts previewContentPatch with the inner HTML of the content container and does not assign a new page document (unit test test/page/runtimeContentPatch.test.ts "T34: a content patch replaces the content, moves the identifiers and posts previewReady")
+- THEN the host posts previewContentPatch with the inner HTML of the content container, or, for a large document where only some chunks changed, an empty contentHtml and a delta that S11 and S12 describe, and does not assign a new page document (unit test test/page/runtimeContentPatch.test.ts "T34: a content patch replaces the content, moves the identifiers and posts previewReady")
```

just requirements-lint: pass (last lines)
```
> markdown-okf-schema-studio@1.17.0 check:diagrams
> node scripts/check-use-case-diagrams.mjs requirements

use case diagrams: 100 StRS checked, all parse (Mermaid 12.4.1)
```
