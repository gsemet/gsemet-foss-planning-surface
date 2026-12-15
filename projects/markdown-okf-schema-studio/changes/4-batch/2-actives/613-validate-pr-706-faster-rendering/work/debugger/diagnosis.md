# Diagnosis: plantumlErrorPicture "dark: the engine draws in the page's theme"

Reproduce: `node --import ./scripts/register-myst-patches.mjs --test out/test/page/plantumlErrorPicture.test.js`
(in the worktree, head ad9405e4). Probes: probe.cjs, probe2.test.cjs (logs setAttribute), probe3.test.cjs (fixed wait, 3/3 pass).

Cause: caused by the PR (diagramQueue.ts used by plantumlPreview.ts), exposing a race in the test harness.
- test/page/chartPage.ts openPreviewPage applies the theme AFTER page.goto (body.style variables).
- The PR defers the first drain past a frame (~170 ms). It can draw diagram 0 while the body is still white:
  log "167 idx0=false bodybg=rgb(255,255,255) | 270 idx1=true bodybg=rgb(31,31,31) | ... | 1421 idx0=true".
- The theme observer re-enqueues all diagrams as a new batch BEHIND the 73 remaining ones, so idx0 is
  redrawn with dark=true only ~1.2 s later.
- The test waits for data-render-state on all 74 diagrams, which is true as soon as the first pass ends, and reads
  data-plantuml-dark before the second pass: ['true','false'].
- Base: renderer.render ran for all diagrams synchronously, so the observer's redraw flipped every attribute at once;
  the transient was invisible. Base not built/run (reasoned from source: abe058dd plantumlPreview.ts).

Smallest fix (test only), test/page/plantumlErrorPicture.test.ts checkTheme: make the wait include the theme:
  page.waitForFunction(({count, dark}) => document.querySelectorAll(".myst-plantuml-diagram[data-render-state]").length === count
    && [...document.querySelectorAll(".myst-plantuml-diagram")].every((d) => d.getAttribute("data-plantuml-dark") === dark),
    { count: EXPECTED.length, dark: String(themeId === "dark") }, { timeout: 60_000 })
Verified on a compiled copy: 3 of 3 pass.
Optional product improvement (not needed): in plantumlPreview.ts, a theme flip redraws stale diagrams first (only those whose
data-plantuml-dark differs) instead of queueing a full batch behind the rest; other tests with the same wait pattern
(openPreviewPage then immediate read) may show the same race.
