## Summary

In a long document, one typed word still made Studio search the whole page for files to load, check the whole page again, and receive the page twice from its renderer. The search and the check now follow what changed, and the page is received once instead of twice (it is still received whole), so Studio has less to do after each keystroke. The time from keystroke to preview as a whole does not measurably change. Apart from the two fixes listed under Changes, the page shown does not change.

## Deliverables

```mermaid
flowchart LR
  R[Renderer] -->|chunks only, no joined copy| H[Host]
  H -->|new chunks only| S[Resource scan and tag check<br/>answers kept per chunk]
  S --> P[Page patch]
```

The joined page is built only where the whole text is needed: PlantUML rendering with a local JAR, and the fallback when the chunk-by-chunk safety check gives up.

No screenshot: the page looks the same; the fix only makes a picture appear or go when its file does.

## Changes

- The files a chunk may ask for are remembered per chunk, as a list of requests, never as a decision: whether a file exists or is allowed is still checked at each render.
- The check for tags that act on the whole document is remembered per chunk too.
- When a page is rendered in chunks, the renderer no longer sends the joined HTML beside them; it is joined only when read (`src/core/render/chunkedContent.ts`, `renderPipeline.ts`).
- Both memories of answers live by chunk (`src/core/security/likelyResourceRequests.ts`, `incrementalSanitize.ts`).
- Two older faults of long documents are fixed too: a picture whose file was added or removed stayed as before while the text of its block was unchanged, and a warning about a refused file could be listed twice, after its file was removed or when the page could not be built chunk by chunk (`incrementalSanitize.ts`, `webview.ts`).

## Impacts

In a long document, a picture whose file is added or removed now shows at the next update of the preview, and its warning is listed once. No visual change otherwise: the page looks the same, so there is no screenshot.

Time Studio spends on a one-word edit, in milliseconds, medians (documents of about 2 MB; `chunks` is prose only, `2m` a mix with comment threads and diagrams). Base `9f2810e`, this change `5b10ba5` (before the two fixes above), same machine.

| Step, measured in Node outside VS Code | `chunks` before | `chunks` after | `2m` before | `2m` after |
|---|---|---|---|---|
| Resource scan | 8.2 to 8.7 | 0.3 | 10.2 | 0.2 |
| Document-level tag check | 1.0 to 1.1 | 0.1 | 2.0 | 0.1 |
| Renderer sends the output | 1.9 | 0.8 | 3.0 | 1.2 |
| Extension receives the output | 0.65 | 0.38 | 0.82 | 0.38 |
| Preparing and posting the page, in all | 19.1 to 19.4 | 10.5 to 10.6 | 28.5 | 16.4 to 17.0 |

| Keystroke to preview, in a real VS Code window | before | after |
|---|---|---|
| `chunks` | 128.8 | 115.0 |
| `2m` | 240.8 | 224.4 |

About these before and after figures: the pair compares `9f2810e` (the restacked base) with `5b10ba5`, the nearest base and head measured, one commit short of the current head. Free memory and open windows were not recorded. Two baseline launches were flagged noisy.

The whole-keystroke difference is within the campaign's repeat margin of 15 %, so no gain is claimed there. Other runs of the campaign were made while the machine was busy with other work and are not used.

## Blast radius

The render path of every long document, in the desktop extension and in the embeddable Studio. A plain revert restores the previous behaviour.

Grade: 2

## Known gaps

- The keystroke is still well over its 100 ms limit: the render itself takes most of the time and is not changed here.
- Sending only changed chunks from the renderer, and the source text as a change, are not built: the measured saving is under 5 ms per keystroke on a normally loaded machine (source text 3.0 to 3.5 ms, chunks under 1 ms; loaded runs went above 5 ms).
- The step times are measured in Node with stand-ins for the VS Code calls, on a machine that was never idle.

## Test plan

- [x] New or changed tests (they fail on the previous code): the scan and tag-check count tests and the renderer-path tests fail on the base `9f2810e` (run at `5b10ba5`); the two tests of the fixes fail on `5b10ba5` (run at `b3efc3d`)
- [x] Requirements: SwRS updated, markers in code and tests, `just requirements-update` (at `b3efc3d`)
- [x] Changelog: two user-facing lines (`perf:` and `fix:`) under `## Unreleased` in `CHANGELOG.md`
- [x] Local gates: `just check` passed at `5b10ba5`; for the two fixes, type checks, the boundary checks, the requirements lint and the unit tests of the changed areas passed at `b3efc3d`
- [x] Review: approved at `b3efc3d`
- [x] Verified at `b3efc3d`
- [x] CI green at `b3efc3d`

## Human decisions

- Sending changed chunks only, and the source text as a change, are built only if they save at least 5 ms per keystroke.

## Internal references

CR-726 keystroke-moves-chunks-not-the-whole-doc, batch-16; follows CR-728.

