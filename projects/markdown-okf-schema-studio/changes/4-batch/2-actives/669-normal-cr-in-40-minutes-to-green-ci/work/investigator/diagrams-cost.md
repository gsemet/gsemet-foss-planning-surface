# CR-669: why a `diagrams` edit takes 27.5 s in the Studio equality test

Measured, not fixed (spec, change 2). Base `ea6babe6`, Windows, local Chromium 160.0.8195.19,
playwright-core 1.66.0. Not profiled on a CI runner. CI takes about 1.7 times as long as this machine
(27.5 s against 15 to 17 s).

## Cause

The Studio iframe of the web host is a `srcdoc` with the diagram engines written inline
(`src/core/preview/standalonePage.ts`, `src/host-web/webPanel.ts`, `load`). For `diagrams` that
attribute is 20,115,464 characters; for `blocks` (same text length, no diagram) it is 1.07 million.
Each Playwright call of the test that names the `<iframe>` element pays for the whole attribute:

- the injected `previewNode` joins the element's attributes (only `style` is left out) and
  `trimString` spreads the string (`[...input]`), playwright-core `lib/coreBundle.js`;
- `contentFrame()` sends `DOM.describeNode`, which returns every attribute;
- `frame.click` inside the iframe costs the same (hit test through the parent element, inferred from
  the code; the time is measured).

One case names the iframe 10 times: `startStudio` 3 times, `shownFrame` 4 times, `frame.click("h2")`
3 times (`test/host-web/editEqualityInChromium.test.ts`, `test/host-web/hostPage.ts`). The page test
has no iframe, hence 3 s per edit against 27.5 s in CI run 51065182605.

It is not a wait that reaches its limit and not a retry: each state comparison is equal at the first
attempt, the patch arrives in milliseconds, and an idle 3 s of the page shows no continuous work.

## Proof

Same outer page, median of 3, `srcdoc` real, then replaced by `<h2>x</h2>` (`probe-srcdoc.log`):

| Variant | `srcdoc` (million chars) | `page.$` | `contentFrame()` | wait + `contentFrame` | `click h2` |
|---|---:|---:|---:|---:|---:|
| diagrams | 20.12 | 518 ms | 824 ms | 1441 ms | 1011 ms |
| without drawio | 10.87 | 289 | 498 | 800 | 596 |
| drawio only | 10.30 | 271 | 415 | 740 | 549 |
| mermaid only | 6.62 | 174 | 304 | 550 | 355 |
| plantuml only | 4.40 | 126 | 183 | 327 | 254 |
| vega-lite only | 1.95 | 58 | 85 | 143 | 135 |
| without the four | 1.06 | 29 | 45 | 79 | 83 |
| blocks | 1.07 | 29 | 47 | 80 | 88 |
| any of them, one-line `srcdoc` | 0 | 1 to 5 | 1 to 5 | 1 to 5 | not timed |

The time follows the size of the attribute, not the kind of diagram or its rendering.

Whole case, one edit:

| Run | Case time |
|---|---:|
| `diagrams`, the test as it is | 14.7 to 16.8 s |
| `blocks`, the test as it is | 5.2 s |
| `diagrams` without the four diagrams | 4.9 s |
| control 1: Playwright's preview skips `srcdoc` (patched in memory) | 12.4 and 12.5 s (against 15.8 and 14.8) |
| control 2: the frame is reused, click and key by `page.mouse` and `page.keyboard` | 7.3, 6.9, 7.6 s (against 15.4, 15.0, 14.7) |

Control 2 compares the same states and all are equal. It halves the case. What remains over `blocks`
is mostly the 3 `startStudio` calls, which still name the iframe (about 1.4 s each against 0.77 s).

## For the CR that fixes it

Proven: reuse the frame and drive it by page coordinates (control 2). Not tried: finding the frame
without an element handle (`page.frames()`) in `startStudio` and `shownFrame`; a smaller `srcdoc`
(a product change).

## Not explained

The todo case "change the frontmatter" takes 43.5 s for `diagrams` against 5 to 7 s for `math` and
`comments`. It is outside the 27.5 s of the spec and was not measured here.

## To run again

In the worktree, after `npm run compile`, `npm run bundle`, `npm run bundle:web-host`:

`STUDIO_REQUIRE_CHROMIUM=1 fnm exec -- node --import ./scripts/register-myst-patches.mjs <script> <worktree> [args]`

Scripts in `../scratch/`: `measure-diagrams.cjs` (`<document> [edits]`; `DROP=`, `SKIP_SRCDOC=1`,
`CACHED=1`), `probe-srcdoc.cjs`, `trace-diagrams.cjs`. Logs in this folder: `measure-*.log`,
`proof-*.log`, `probe-srcdoc.log`, `trace-diagrams.log`, `ci-51065182605-visual-4.log`.
