# CR-696 before and after

- Before: base `ede76b78225f43d3cb594fb3392c381454af661f` (origin/main), detached worktree, built, then removed.
- After: head `9160101c1ecfad3f5ec66bcd55cc1876ab0a0fc0`.
- Real session and real page: the web host (`createStudio`) in Chromium, Mermaid drawing.
- Document: a made-up "Order review" flowchart with four threads (a box, a labelled arrow, a subgraph without id,
  a deleted element). It is built by `work/scratch/verifier/fixture.cjs`.

Reproduce, after `npm run compile`, `npm run bundle` and `npm run bundle:web-host` in each tree, with `NODE_PATH` set to
the tree's `node_modules`:

- `node work/scratch/verifier/capture.cjs <tree> work/verifier/evidence before` (base) and `... after` (head)
- `node work/scratch/verifier/edit.cjs <head tree> <CR>/prototypes/01-pick-element work/verifier/evidence`
- `node --import ./scripts/register-myst-patches.mjs work/scratch/verifier/cfm26.cjs <head tree> work/verifier/evidence`
- `node work/scratch/verifier/c24.cjs <head tree> work/verifier/evidence`

## Pairs

| Before | After | Shows |
| --- | --- | --- |
| `before-light.png` | `after-light.png` | Base: the four threads are orphaned ("the thread block is not valid"). Head: box, arrow and subgraph highlighted, badge for the deleted element, nothing orphaned. |
| `before-dark.png` | `after-dark.png` | The same in the dark theme. |

## After only (nothing like it on the base)

| Image | Shows |
| --- | --- |
| `after-open-box-click-light.png` | A click on the box highlight opens its thread. |
| `after-focus-arrow-light.png` | Keyboard focus on the arrow highlight (Tab). |
| `after-open-arrow-keyboard-light.png` | Enter opens the arrow's thread. |
| `after-open-subgraph-click-dark.png` | A click on the subgraph opens its thread, dark theme. |
| `after-open-not-found-light.png` | The badge of the deleted element: "Target not found" line and the message. |
| `after-resolved-box-light.png` | A resolved thread: dotted border. |
| `after-cfm-example-26.png` | CFM 0.2 example 26: box "Review" highlighted, thread from Ada open. |
| `after-retarget-found.png`, `after-retarget-not-found.png` | Diagram thread with a code block and a picture between its markers: no Set target, no frame. |
| `after-retarget-control-code.png`, `after-retarget-control-image.png` | Controls of the probe: a code-target thread and a picture-target thread on the same content. |
| `prototype-tab-B.png` | The prototype, tab B, for the comparison. |

## Difference from prototype tab B

The prototype fills the box in orange and gives it a 4 px orange border. The product draws a border only, in the
comment colour of the theme, with no fill; an arrow gets a wide translucent stroke.
