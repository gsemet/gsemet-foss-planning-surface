Short name: `views`

## 2026-12-11, owner's answers (ask tool)

- views-Q1 (row rendering): not chosen yet; the owner asked (French): "fois moi un mock en ligne ici" (a mock inline in the chat).
- views-Q2 (Gantt colours): **by agent, as the Timeline**.
- views-Q3 (wheel): **Shift scrolls sideways, Ctrl zooms** (and the trackpad pinch).
- views-Q4 (phone): the owner answered (French): "je pensais aussi limiter le viewport verticalement pour qu'il n'y a rien en dessous" (bound the view's height so there is nothing under it). To restate and confirm.
- views-Q1, answered after the interactive mock: **rendering 3** (line 1: CR, state badge, PR; line 2: title on the full width).
- views-Q4, settled: **the three views (Timeline, Gantt, Kanban) fill the window height**, on a computer and a phone, with nothing under them; they scroll inside, so the horizontal bar and the swipe stay reachable.
- views-Q5, grilled enough: specify, for the running batch.

Destination: running batch batch-35.
Spec critic: yes (three views, what the user sees).
- Spec questions settled by the Chief of Staff as implementation details, each as the draft proposes: arrows keep their Timeline meaning on a block or head and pan when the box has the focus; the Gantt's end mark and cross keep their state colours; zoom from "whole batch fits" to four times today's scale; no zoom on the Kanban.
- views-Q6 (PR column at 1100 px or less): **a collapsible panel above the view**, closed by default; nothing under the view.
- views-Q7: **split in two CRs** (navigation first, the Gantt stacked on it).
- views-Q8 (height, the figures above the tabs): **A, the view takes what is left under the figures and the tabs**; the page does not scroll on these three tabs.
- Spec critic's other findings, settled by the Chief of Staff as told to the owner: apply fixes 3, 4, 6, 8, 9, 10; finding 2: a phone's two-finger pinch stays the browser's (buttons zoom the view), the Safari gesture path is trackpad only and said unproved; finding 5: left and right buttons hidden when there is nothing to scroll sideways; finding 7: the tooltip opens on hover and tap, no keyboard focus on bar parts.
- **This CR now holds the navigation half only** (height, pan, zoom on the three views: sections 1 to 3). The Gantt half (rows, colours by agent, tooltip) is the CR `batch-gantt-rows-colours-tooltip`.
- views spec question, settled by the Chief of Staff as the draft proposes: the hints and the Timeline's read-out become one line at the top of the view's frame; the draft's three other choices stand.
