## Summary

In a long document, one typed word still made Studio search the whole page for files to load, check the whole page again, and receive the page twice from its renderer. The search and the check now follow what changed, and the page is received once instead of twice (it is still received whole), so the preview has less to do after each keystroke. The page shown does not change.

## Deliverables

```mermaid
flowchart LR
  R[Renderer] -->|chunks only, no joined copy| H[Host]
  H -->|new chunks only| S[Resource scan and tag check<br/>answers kept per chunk]
  S --> P[Page patch]
```

The joined page is built only where the whole text is needed: PlantUML rendering with a local JAR, and the fallback when the chunk-by-chunk safety check gives up.

No screenshot: nothing visible changes.

## Changes

- The files a chunk may ask for are remembered per chunk, as a list of requests, never as a decision: whether a file exists or is allowed is still checked at each render.
- The check for tags that act on the whole document is remembered per chunk too.
- When a page is rendered in chunks, the renderer no longer sends the joined HTML beside them; it is joined only when read (`src/core/render/chunkedContent.ts`, `renderPipeline.ts`).
- Both memories of answers live by chunk (`src/core/security/likelyResourceRequests.ts`, `incrementalSanitize.ts`).

## Impacts

No visual change. See Known gaps for the timing.

## Blast radius

The render path of every long document, in the desktop extension and in the embeddable Studio. A plain revert restores the previous behaviour.

Grade: 2

## Known gaps

- **UNVERIFIED:** the time gained per keystroke in a real window is not measured yet; before and after figures will be added here.
- The page received by the preview panel after an edit was already only the changed range; sending only changed chunks from the renderer, and the source text as a change, are not built. They are worth building only if a profile shows at least 5 ms saved per keystroke.

## Test plan

- [x] New or changed tests (they fail on the previous code): the scan and tag-check count tests and the renderer-path tests failed without this change
- [x] Requirements: SwRS updated, markers in code and tests, `just requirements-update`
- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [x] Local gates: `just check` passed at `5b10ba5`
- [x] Review: approved at `5b10ba5`
- [ ] CI green

## Internal references

CR-726 keystroke-moves-chunks-not-the-whole-doc, batch-16; follows CR-728.
