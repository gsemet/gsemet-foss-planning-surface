# CR-621 verification

Head: 7fb7f77b7aadd24f60058ac271dcecc09204c7d6

Base `cc93c3f` (`origin/main`). Worktree clean; `git ls-remote origin` shows the branch at the head.
Every probe ran at this head on the demo board with the clock fixed, in headless Chromium; the
scripts are in `work/verifier/` (`board.py` opens the board, run with `uv run --script <file>`).
Boxes are given as `[left, top, right, bottom]` or `[top, bottom]` in window pixels.

## Failed

### F1. The view does not end at the window's end on a short window (regression)

Claims: spec §1 and Evidence ("the view's box ends at the window's bottom"), the description ("the
three views now fill the window and scroll inside"), the Goal ("the sideways scroll bar and the
swipe are always within reach"). SHA `7fb7f77`.

`low5.py` (head), desktop layout (wider than 760px):

    1280x600  timeline, gantt, kanban: box [326, 631], window 600, 31px below the window
    844x390   timeline, gantt, kanban: box [452, 631], window 390, 0px of the box in the window
    812x375   timeline, gantt, kanban: box [452, 631], window 375, 0px of the box in the window

`low3.py` (main area and box each scrolled to their end), 1280x560: before `cc93c3f` the last lane
can be brought into the window; at the head the last lane is at [560, 582], `lastLaneInWindow:
False`, main `[clientHeight 631, scrollHeight 631]`.

`low4.py`, 812x375 with touch, 8 finger swipes then 8 wheel turns:

    before timeline: main [631, 1613, scrollTop 0 -> 982], box [374, 962] -> [-608, -20]
    after  timeline: main [631, 631, 0], box [452, 631] unchanged
    after  graph (not changed by this CR): main [631, 2124, 1493], it scrolls

So a phone held sideways shows no Timeline, Gantt or Kanban at all, and could before. Images:
`work/verifier/evidence/{before,after}/low-window-812x375.png` and `low-window-1280x560.png`.

What was measured about the cause (`low2.py`): `html` and `body` are `overflow: hidden`; `.app`'s
grid row is `630.75px` in a 500px window, the height of the sidebar's content, so `.main` is 631px
tall whatever the window; the filled view never overflows `.main`, so nothing scrolls. The row's
size is the same at `cc93c3f`, where the page's content scrolled inside `.main`.

### F2. "On a very low window ... the page may then scroll" is false

Description ("Autonomous decisions") and `DESIGN.md` "The Batch views" ("A very low window keeps
200px of view and lets the page scroll"). SHA `7fb7f77`.

`low2.py`, 1400x500, after wheel turns and `scrollTop = 9999` on the document, `.app` and `.main`:
box [326, 631] unchanged, scrollTops `[0, 0, 0]`. `low.py`, 1400x420 and 1400x300: tab panel height
337 (not 200), main `[631, 631]`, document `[clientHeight = scrollHeight]`. The same holds in F1.

### F3. The description shows no before and after

A visible change; the posted body of PR 646 has no image and no `No screenshot:` line (`gh pr view
646 --json body`). Spec Evidence asks for them in Deliverables. Attach the pairs of
`work/verifier/evidence/` (`before-after.md`) after F1 and F2 are fixed, the `after/` ones taken
again at the new head.

## Proven

All at `7fb7f77`.

### Height and layout (`geometry.py`)

- 1400x860: Timeline and Gantt boxes [280,326,968,860], Kanban [280,294,968,860]; main `scrollTop`
  stays 0 after pushing it to 5000 (`clientHeight = scrollHeight = 860`), window `scrollY` 0,
  nothing placed under the box. Line and buttons above the box inside the frame, read-out in that
  line with `aria-live="polite"`. PR column beside the view.
- 375x812 (bottom bar's top 739): the three boxes [12,359,363,739]; page scroll 0.
- 1000x800: PR panel [280,338,968,372] above the view, `aria-expanded="false"`, body hidden; boxes
  end at 800; opened, panel to 588, box tops 632/632/600, bottom still 800; stays open across a tab
  change; closes again. At 375x812 the same, boxes [12,571,363,739] when open.
- Panel open on a phone (`misc.py`): the 16 elements placed under the box are all inside
  `.prbody` (`overflow-y: auto`, ending at 527, above the box's top 571): clipped, not drawn there.
- Header count `0` with 4 draft PRs (counts PRs to review, not drafts).
- Graph and time cards, head against base at 1400, 1000, 375: same classes, heights, panel and PR
  rects, note. Console errors `[]`.

### Pan (`pan.py`, `misc.py`)

- Timeline 1400 (opens at now, 1242 = max; right disabled): drag +90 -> 1152, cursor `grab` then
  `grabbing`; left button -> 693; ArrowLeft on the box -> 693; Shift+wheel -100 -> 1142 with
  `defaultPrevented` true; bare vertical wheel leaves `scrollLeft`, moves `scrollTop` 0->54, not
  prevented; horizontal -80 -> 1162. `tabindex="0"` and an `aria-label`.
- Gantt 1400 after two zoom-ins, from 279: drag 189/369; buttons 0/558; arrows 0/558; Shift 179/379
  (one step); bare vertical unchanged.
- Kanban 1400 (688/688): buttons hidden, Shift+wheel not prevented.
- Phone 375x812: finger swipe moves Timeline 1579->1400, Gantt 135->0 and ->271, Kanban 0->312
  (page scroll 0); buttons, arrows and Shift+wheel move all three; bare vertical unchanged. Kanban
  drag on the background +-200: 0->312 and 575->312.
- Pen (`shots.py`, CDP `pointerType: pen`): drag +150, Timeline 600 -> 450.
- A drag opens nothing on release, over background or over a lane head or card (`clicks heard 0,
  panel files 0`: Timeline, Gantt, phone Kanban); a plain click on the target then opens it.
- Arrows on a lane head or block still move between them (`scrollLeft` stays 0); the tab bar's
  ArrowRight still switches tab; a button that goes disabled under the focus hands it to the box.
- After several tab changes one Shift+wheel is one step (800->700) and one press one step (800->251,
  0.8 of 686); one zoom-in is x1.5 once.
- Buttons shown at 900, 780 and 761px on the Gantt at zoom 1 (box narrower than its 640px).

### Zoom (`zoom.py`, `misc.py`)

- Ctrl+wheel `defaultPrevented` true; Timeline canvas 1928 (view 686) -> 2856, 3647, 4662, the mark
  under the pointer 664.0/663.5/663.3; buttons keep the middle mark (623.5 -> 622.8). Max 7496 (x4.000
  between first and last mark), min 686 = the box (whole batch fits); bound buttons disabled.
- Gantt 446 -> max 1784 (x4), min 446 (zoom 1); anchor 663.8 -> 663.6.
- Phone: Timeline 349..7496, Gantt 400..1600.
- Kept across a tab change and a resize; reload -> zoom 1. Across a live redraw (a CR's title edited
  in the temporary surface's `batch.json`, the new title drawn): Timeline (2856, 100) and Gantt
  (1003.5, 100) unchanged.
- Kanban: no zoom button, Ctrl+wheel not prevented.
- Phone pinch left to the browser: from code only (no `touch-action`, `gesture*` listeners skipped
  when the window has `ontouchstart`, wheel zoom needs Ctrl). A synthetic pinch in headless Chromium
  left the canvas unchanged and also the page scale, so it proves only the first.

### Other statements of the description

- Zoomed Gantt hourly ticks: at max zoom some scroll places show 0 axis labels (`misc.py`,
  x=240 and 800).
- Vertical-only overflow: Gantt zoom 1 at 1400x860 (`overflowX 0`, `overflowY 125`), cursor `auto`,
  drag up 80 -> `scrollTop` 80.
- Phone hint cut: Timeline line 219 of 1463px, Gantt 219 of 690px.
- French labels of the four controls and the box present.
- Web client only: `git diff cc93c3f 7fb7f77 --stat` is the web client, `docs/web-board.md` and the
  new test; no server, protocol, record or CLI file.
- Human decisions match `02-answers.md` (views-Q3, Q4, Q6, Q7, Q8 A); none invented. No `issue:` line
  in the CR.

### Tests and gates

- New test at the head: `pytest .../test_board_pan_web.py` -> `26 passed in 0.60s`. Copied into a
  detached worktree of `cc93c3f`: collection fails (`FileNotFoundError: ... js/ui/pan.js`); copy
  deleted, worktree removed.
- `just check-changed cc93c3f` at the head: exit 0, Biome `No fixes applied`, 23 of 234 test files,
  `273 passed`, release notes ok (`work/verifier/check-changed.log`).
- Long gate: `work/gates/20261211-100916.log`, first line `gate CR-621 branch
  chantier/batch-35/cr-621-batch-views-fill-the-window-pan-and-zoom head
  4fe08c711b7f31958093aa66eb704dee42467b18`, `just scenario`, `result: pass`; `handoff CR-621`:
  `long gate passed carried from 4fe08c7 (clean rebase onto main)`; `git diff 4fe08c7 7fb7f77` is
  empty (same tree).
- `gh pr checks 646` at head `7fb7f77`: the 8 jobs pass (`just check` ubuntu, macos 1/2 and 2/2,
  windows 1/2 and 2/2; `eval-dry-run` ubuntu and windows; `scenario` ubuntu).
- Review: the Driver's notes `r1 inspector approved at 270b6b3`, `committed as 4fe08c7`.

## UNVERIFIED

- Trackpad pinch on real hardware, Safari's `gesture*` path, a real finger (CDP touch emulation
  only), Shift+wheel on macOS, Firefox, a real two-finger pinch on a phone. The description's Known
  gaps names all but the last.

## Wording

Wording: Test plan: "- [ ] CI green" -> "- [x] CI green: the 8 checks pass at `7fb7f77`"
Wording: Deliverables: "The hint lines and the Timeline's read-out are one line above the view." -> "The hint lines, which now say how to pan and zoom, and the Timeline's read-out are one line above the view."

NOT VERIFIED
