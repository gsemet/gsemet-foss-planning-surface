# CR-643 investigation (read only; code read at the worktree, on CR-641's stack; no run)

## Finding
Same module for both views (`bindPan` -> `bindDrag(root, boxOf)`, box = `[data-pan-box]`). The only
difference between Gantt and Timeline is geometry, and it matches the spec's lead:

- `pan-drag.js` `onBackground` returns false when `fits(box)` (`scrollWidth <= clientWidth && scrollHeight <= clientHeight`).
- Gantt (`css/views/batch-gantt.css`): `.gt { width: calc((100% - 240px) * var(--z) + 240px); min-width: max-content; grid-template-columns: 240px minmax(calc(400px*z), 1fr) }`.
  At zoom 1 the content is exactly the box width (100%), or 640 px when the box is narrower. So on any box >= 640 px at zoom 1 there is nothing to scroll sideways (`.can-pan` off, the pan buttons `hidden`), and vertically it fits unless many CRs. The drag is then refused: this is the likely owner's case (wide window, zoom 1).
- Timeline (`batch-timeline.css`): `.tl-canvas { width: var(--w); min-width: 100% }`, `--w` set by the view's own scale, so it overflows more often.
- Not failures (same as Timeline): presses on `.gt-row` (it carries `opener(...)`, matched by OWN `[data-open]`/`.lhead`-like), `a.gt-pr`, buttons, and the scroll bars. The SVG parts (`.seg`, `.mark`, `.cross`) carry no OWN attribute (tooltip only; `pointer-events: all`), so a press on a bar, end mark or cross does drag. Axis labels (`.gt-t` text, `.gt-axis` div) are not in OWN: they drag.
- Second suspect: `fits` also needs vertical fit; a Gantt with few CRs at zoom 1 is fully fit, so the drag silently does nothing and gives no cue (no `grab` cursor either: `can-pan` is the class that could carry it).
- Mixed case: when only vertical overflows (many CRs, wide window) the drag moves up/down but not sideways: the owner may read that as "does not pan sideways".

## Smallest change
Per Q2: reproduce first (Playwright via `scripts/web_narrow_audit.py` style, or the running board; widths 566, 700, 1200, zoom 1 and 3.4, press on background, bar, mark, cross, axis label), then:
1. If the failure is the fit case at zoom 1: nothing to pan, so by the criterion ("Gantt drags wherever the Timeline drags") the Timeline would also refuse at the same fit. Options for the Coder: (a) say so in the hand-back and add only the test (Q2's branch); (b) if the criterion needs the Gantt to move, let the time area exceed the box at zoom 1 (e.g. `min-width` of the time area > the free width) - a behaviour change, so a question for the user, not the Coder.
2. Any other reproduced case: fix in `pan-drag.js` (`OWN`, `fits`) or `batch-gantt.css` only.

## Risks
- `fits`/`.gt` width also drive `syncPan`'s `can-pan`, the hidden pan buttons, `pan-pinch.js`, and `gantt` zoom clamps (`atMin`): changing the zoom-1 width alters those. Search `400px`, `--z`, `scrollWidth` before touching.
- CR-641 edits `pan.js` and `batch-views.css`; rebase order matters if this CR touches them.
- `DESIGN.md` of the web client must be read first and kept true.

## Questions only the user can answer
- If the owner's failure is zoom 1 on a wide window (nothing overflows): do they want the Gantt to be wider than the box at zoom 1 (a behaviour change, Timeline-like), or is "zoom in, then it pans" acceptable?

## Evidence plan
Kind: web client behaviour, small/no visible change. Before/after: a test. Technique: `tests/web_triage_render.mjs` style, a Node script (node is installed) running `pan-drag.js` with a stubbed box (`scrollWidth`, `clientWidth`, `getBoundingClientRect`, `closest`) and pointer events: assert a drag changes `scrollLeft` when it overflows, on background, bar, mark, cross, axis label, and does not on `.gt-row`/`.gt-pr`; plus a Python test wrapper that skips without node. Real layout (the fit case at several widths) only in a browser: screenshot per `.agents/guidelines/screenshots.guidelines.md` if a visible change results. Cannot be shown by the Node test: real CSS widths (the fit case) - only Playwright or the live board shows it.
