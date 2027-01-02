# CR-771 diagnosis: `integration (2)` red, run 53228863378, head 3d33fd58e

Cause: the product is broken, the test is right. The diagram tooltip (`z-index: 50`) is painted under
the floating preview toolbar (`z-index: 1100`). For a diagram near the top right, "Edit" is fully
hidden: the real click on it hits the toolbar's "Show table of contents" button, so no field opens.
Not a focus problem: `open()` never runs.
Place to fix: `src/page/modules/diagramTooltip.ts` (`place`) and/or
`src/core/preview/styles/reviewCommentStyles.ts` (`div[data-okf-diagram-tooltip]`).
open: none

## Reproduction (Windows, real VS Code, from the worktree)

    STUDIO_REAL_INPUT_SCENARIO=diagram-text-edit fnm exec -- npm run test:integration -- --trusted-only

Fails as CI does, "Timed out waiting for the field with the focus" at the `open(BOX_B, "edit")` step
(`work/debugger/run1.log`, line 176).

## Evidence

Probe added to the compiled test in `out/` only, then rebuilt (worktree clean). `work/debugger/run2.log`,
`PROBE` lines, coordinates in the webview frame (671 x 799):

- Before the click, the Edit button is at x 514-556, y 106-131, and `elementFromPoint` at its centre is
  `button[data-sphinx-preview-toc-toggle]`, not Edit.
- The click's `pointerdown`, `mousedown`, `pointerup`, `click` all target that toolbar button, which
  takes the focus and goes to `aria-pressed="true"`. No field is created, and the tooltip is dropped.
- Picture: `evidence/debug-edit-under-toolbar.png` (taken before the click): the toolbar covers Edit
  and part of the hint.

Premise test (`work/debugger/run3-zindex.log`): same run, with only the live tooltip's `z-index` set to
1200 before the click: `passed: real-input/diagram-text-edit`, the whole scenario, `.mmd` part included.

## Why Chromium passes

The Chromium steps run in a page where the tooltip and the toolbar do not meet (window size and toolbar
layout differ; in the VS Code side preview the toolbar shows several rows). The Chromium geometry was
not measured here.

## Fix

`place()` keeps the tooltip inside the window but knows nothing of `[data-sphinx-preview-toolbar]`.
Two options:

- Preferred: treat the toolbar's rectangle as taken in `place()` (go below the element, or shift left),
  so that neither covers the other. "Set target" uses the same `place()`: check it too.
- Smaller: raise the tooltip above 1100 (proved to make the scenario pass). It then covers toolbar
  buttons while an element is picked. Keep it under the find bar's and dialogs' intent (1090 is also
  below the toolbar; dialogs are at 10000).

Add a page test in Chromium that puts a pickable element under the toolbar (toolbar expanded, narrow
window) and asserts `elementFromPoint` at the centre of Comment and Edit is that button. The existing
C3 tests check the window's edges, not the toolbar. The lower z-index dates from before this CR; this CR's
taller tooltip (hint line, placed higher) and wider row put Edit under the toolbar.
