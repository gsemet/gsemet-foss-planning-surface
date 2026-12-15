## Summary

Editing or opening a large Markdown document (500 kB to 2 MB) re-rendered and re-sanitized the whole file on every keystroke, sent multi-megabyte HTML over the host-to-page channel, rebuilt every review comment mark, and drew every diagram before the first paint. This pull request makes the preview follow an edit by work proportional to what changed, and keeps the memory of the caches bounded, with the same page and the same security guarantees as before.

It takes over #706 (same single commit, author kept) and adds the proofs that the speed-up changes nothing the reader sees: corpus tests that compare the incremental paths with the whole-document paths byte for byte, and the fixes those tests required.

## Deliverables

```mermaid
flowchart LR
  MD["Markdown edit"] --> Split["split into chunks"]
  Split -->|unchanged| RCache["render cache"]
  Split -->|edited| Fast["fast HTML writer"]
  RCache --> SChunks["sanitize per chunk"]
  Fast --> SChunks
  SChunks -->|unchanged| SCache["sanitize cache"]
  SChunks -->|edited| Frag["sanitize fragment"]
  SCache --> Delta["content patch delta"]
  Frag --> Delta
  Delta --> Page["page splices the changed range"]
```

- **From #706**: a direct writer from the document tree to HTML; chunked render and chunked sanitization with bounded caches (8 MB and 12 MB); a content patch that carries only the changed chunks; incremental comment marks; batched layout passes; diagrams drawn near the viewport first, in short slices, and all drawn before an export or a print.
- **Added here, proofs** (each compares the fast path with the whole one):
  - incremental sanitization equals full sanitization over a corpus of 27 real and generated documents and 33 attack cases, with the cache key covered (`policy`, `nonce`, navigation answers) and the incremental path asserted to be taken;
  - a chunked render equals a whole render, including text such as `data-line="5"` in a chunk that moves;
  - the new HTML writer equals the stock `myst-to-html` writer on the same trees;
  - a delta gives the page of a full patch for an insertion, a deletion and a replacement, and a refused delta ends on the whole new content.
- **Added here, fixes** (each has a test that fails on the previous head):

| Construct that differed | Fix |
| --- | --- |
| A link whose resolution changed while its chunk was unchanged | The cache records the answers per chunk, asks again on a hit and drops the entry on any difference |
| Text that looks like a position (`data-line="5"`, `myst-tab-20-0`, `source-block-3`) shown in a paragraph or a code block of a moved chunk | The shift rewrites attributes only (`attributeShift.ts`) |
| Nesting depth counted from the fragment in one path and from the document in the other | A chunk nested deeper than the limit minus 8 goes to the whole-page sanitizer (`fragmentDepth.ts`) |
| Raw HTML left unbalanced across a chunk end (about 17 shapes: open `div`, table, comment, link, list, svg, cut character reference, cut attribute, and others) | A chunk that is not self-contained sends the page to the whole-page sanitizer |
| A list or an indented block at the end of a chunk got an end line one lower than the whole render | The splitter never cuts after a list item or an indented line |
| The new writer wrote `data-footnote-ref=""` where the stock writer writes a bare attribute | Same bare attribute |
| After a properties table refresh the host kept the old table, so a later patch could leave a wrong table on the page | The host record is updated with the new table |
- **Delta fix**: the chunk delta rebuilt every top-level element of the changed chunk on the page (2086 restyled elements at comment creation against 58 on the base, and the state of those blocks lost); the page now matches the new chunk against the old one by key, keeps what did not change and inserts only the rest.

- **Test harness**: the PlantUML dark-theme test raced the first drawing pass (the theme is applied after `goto`); it now waits for every diagram to carry the page's theme. No product change.
- **Requirements**: new `SwRS-MDOKFSTUDIO-TRUST-104` (incremental sanitization equals full sanitization), scenarios S11 and S12 of `SwRS-MDOKFSTUDIO-LIFE-069` (the patch now carries a delta, and its fallback), scenario S8 of `SwRS-MDOKFSTUDIO-DIAG-009` (drawing order). Markers sit at the new code and tests. Requirement states are not changed.

## Changes

- `src/page/modules/contentMorph.ts`: the page keeps the unchanged blocks of a changed chunk by key.
- `src/core/render/` : `fastMystToHtml.ts`, `incrementalRender.ts`, new `attributeShift.ts`; the splitter in `incrementalRender.ts` no longer cuts after a list or indented line.
- `src/core/security/` : `incrementalSanitize.ts` (per-chunk navigation answers, sentinel for chunk-end balance, attribute-only shift), new `fragmentDepth.ts`, `html-sanitizer.ts`.
- `src/core/preview/contentPatchDelta.ts`, `src/session/features/frontmatter.ts` (host record of the properties table), `src/page/modules/diagramQueue.ts`.
- Tests: `test/core/security/incrementalSanitize{Corpus,Attacks,Key}.test.ts` and helpers, `test/core/render/{chunkedRenderEqualsWhole,fastMystToHtml,attributeShift}.test.ts`, `test/host/contentPatchDelta.test.ts`, `test/page/contentPatchDeltaInChromium.test.ts`, additions to `hostToPage.test.ts`, `linkEnrichment.test.ts`, `plantumlErrorPicture.test.ts`.

## Impacts

No visual change: the incremental output is compared with the whole output, and the full sanitizer of this head is byte-identical to the one of the base on 72 rendered corpus pages. The reader gets a faster preview on large documents; the size of the gain is not claimed here (see Known gaps).

Performance gate, heavy run at `d1e5b13`: the `perf` job is within its maximums. `comment-create` median 191 ms (the base, run 49086722846: 310.3 ms), `comment-selection` 17.6 ms (base 17.55 ms), elements restyled at comment creation 36 (median of 44, 36, 36; base 58). A first run of this branch at `8f988a7` showed 2086 restyled elements and 364.9 ms, because the chunk delta rebuilt the whole changed chunk; the delta fix above removes it.

## Autonomous decisions

- Corpus differences were fixed by correcting the incremental path where a small fix restores equality (links, position-like text, the list end, the writer attribute) and by sending the construct to the whole-page path where it is simpler and rare (deep nesting, unbalanced raw HTML across a chunk end).
- The `CHANGELOG.md` line drops "over 90% faster" and carries no speed or memory figure until the large-document figures are measured here.
- The PlantUML test is fixed rather than the product: no white-then-dark flash reaches a reader at load, only a theme change during the first drawing pass of a document with many diagrams can leave a stale-theme diagram for about one second.

## Known gaps

- **UNVERIFIED:** the author's figures of #706 (for example -90.8% host edit time on `500k-mix`) come from a benchmark that is not in the repository and are not reproduced here. The large-document campaign (`just perf-campaign --document 500k,2m`, before and after) has not run; the speed and memory claims are unmeasured until it does.
- The heavy CI (integration, acceptance, stress, visual, perf) is read at the final head in Test plan; the `perf` medians are in Impacts.
- An edit near the top of a long document shifts the chunk phase, so the host sends a full patch instead of a delta (a correct, slower path).
- The blank-runs marker carries no `data-line`; a later change could restart block numbering. Unreachable today.

## Blast radius

Grade: 2. It touches the shared render, the HTML sanitizer, the content patch protocol and morph, layout initialization and diagram scheduling. Every incremental path falls back to the whole-document path, no persisted format or public API changes, and a revert restores the previous pipeline.

## Test plan

- [x] New or changed tests (they fail on the previous code, except guards named in the notes), at `d1e5b13`
- [x] Requirements: `SwRS-MDOKFSTUDIO-TRUST-104` added, scenarios added to `LIFE-069` and `DIAG-009`, markers in code and tests, `just requirements-update` and `just requirements-lint` pass
- [x] Changelog: the `perf:` line under `## Unreleased` names this change and carries no speed or memory figure
- [x] Local gates at `d1e5b13`: `just check` (17 steps); `just security-scan` ran at `1daad9f`, and the `security` job at `d1e5b13`
- [x] Review: approved at `d1e5b13`
- [x] Verified at `d1e5b13`
- [x] CI green at `d1e5b13`

## Internal references

- Replaces pull request #706, written outside the team's change flow; #706 is closed with a link here once this one exists.
