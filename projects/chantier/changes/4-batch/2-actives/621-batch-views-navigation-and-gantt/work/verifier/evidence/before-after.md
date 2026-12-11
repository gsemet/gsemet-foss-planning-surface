# CR-621: before and after

Before: `cc93c3f` (the base, `origin/main`). After: `7fb7f77` (the PR's head). Demo board
(`docs/demo`, project shop-api, batch-03), clock fixed, headless Chromium, made-up data only. Each
image was opened and shows no user name and no home folder.

The files carry the same name in `before/` and `after/`. Caption each pair with `cc93c3f` and
`7fb7f77`. A fix that moves the head makes the `after/` images stale; the `before/` ones stay good
while the base does not move.

| File | Window | What the pair shows |
| --- | --- | --- |
| `batch-pc.png` | 1400x860 | Kanban tab: the columns now end inside the window |
| `batch-timeline-pc.png` | 1400x860 | Timeline: hint and buttons above the box, the box ends at the window's end |
| `batch-gantt-pc.png` | 1400x860 | Gantt: hint and zoom buttons above the box (no left and right: nothing to scroll) |
| `batch-phone.png` | 375x812 | Graph tab on a phone: unchanged (the recipe's phone view shows this tab) |
| `batch-timeline-phone.png` | 375x812 | Timeline: closed PR panel, line and buttons, box ends at the bottom bar |
| `batch-gantt-phone.png` | 375x812 | Gantt: the same, with left, right and zoom buttons |
| `batch-kanban-phone.png` | 375x812 | Kanban: closed PR panel, left and right buttons |
| `batch-timeline-1000.png` | 1000x800 | Timeline at 1100px and less: the PR column (below the view before, out of the picture) is a closed panel above the view |
| `after/batch-timeline-1000-panel-open.png` | 1000x800 | The panel open (after only: there is no panel before) |
| `low-window-1280x560.png` | 1280x560 | **A failure at `7fb7f77`.** Before: the page scrolls to the whole Timeline. After: nothing scrolls, the box runs 71px past the window |
| `low-window-812x375.png` | 812x375 | **A failure at `7fb7f77`.** Before: the Timeline is reached by scrolling. After: no part of it can be reached |

`low-window-*` and `batch-timeline-1000-panel-open.png` are for the finding and the PR panel; the
first seven are the usual Deliverables pairs.

## Reproduce

From the worktree at `7fb7f77`, with a detached worktree of `cc93c3f` as `<base>`:

    just docs-screenshots-pr "<evidence>/before" "<base>" batch,batch-timeline,batch-gantt
    just docs-screenshots-pr "<evidence>/after" "<worktree>" batch,batch-timeline,batch-gantt
    uv run --script "<work>/verifier/shots.py"

`shots.py` takes the phone, 1000px and low-window files; `board.py` beside it names the two
checkouts (`WT`, `BASE`). In the low-window files the main area is first scrolled as far toward the
view as it goes.
