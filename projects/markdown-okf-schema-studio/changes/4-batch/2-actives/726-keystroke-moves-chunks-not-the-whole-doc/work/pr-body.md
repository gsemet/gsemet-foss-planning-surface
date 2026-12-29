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
- When a page is rendered in chunks, the renderer no longer sends the joined HTML beside them; it is joined only when read.

## Impacts

No visual change. The time gained per keystroke in a real window is **UNVERIFIED:** it is not measured yet.

## Blast radius

The render path of every long document, in the desktop extension and in the embeddable Studio. A plain revert restores the previous behaviour.

Grade: 2

## Test plan

- [ ] New or changed tests (they fail on the previous code)
- [ ] Requirements: SwRS updated, markers in code and tests, `just requirements-update`
- [ ] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [ ] Local gates
- [ ] Review
- [ ] CI green

## Internal references

CR-726 keystroke-moves-chunks-not-the-whole-doc, batch-16; follows CR-728.
