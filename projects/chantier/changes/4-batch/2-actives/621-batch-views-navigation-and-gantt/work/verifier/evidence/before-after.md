# CR-621: before and after

Before: `cc93c3f` (the base, `origin/main`). After: `dc60d68` (the PR's head). Demo board
(`docs/demo`, project shop-api, batch-03), clock fixed, headless Chromium, made-up data only. Each
image was opened and shows no user name and no home folder.

The files carry the same name in `before/` and `after/`. Caption each pair with `cc93c3f` and
`dc60d68`. A commit that moves the head makes the `after/` images stale; the `before/` ones stay good
while the base does not move.

| File | Window | Caption |
| --- | --- | --- |
| `batch-timeline-pc.png` | 1400x860 | Timeline: the hint and the buttons are one line above the box, and the box ends at the window's end |
| `batch-gantt-pc.png` | 1400x860 | Gantt: the hint and the zoom buttons above the box (no left and right: nothing to scroll sideways) |
| `batch-pc.png` | 1400x860 | Kanban: the columns ran past the window and now end inside it |
| `batch-timeline-phone.png` | 375x812 | Timeline on a phone: closed "PRs to review" panel, line and buttons, the box ends at the bottom bar |
| `batch-gantt-phone.png` | 375x812 | Gantt on a phone: the same, with left, right and zoom buttons |
| `batch-kanban-phone.png` | 375x812 | Kanban on a phone: closed PR panel, left and right buttons |
| `batch-timeline-1000.png` | 1000x800 | Timeline at 1100px and less: the PR column is now a closed panel above the view |
| `after/batch-timeline-1000-panel-open.png` | 1000x800 | The panel open: the PR list scrolls, the view still ends at the window's end (after only: there was no panel) |
| `low-window-1280x560.png` | 1280x560 | A low window: the box ran past the window's end and now ends at it |
| `batch-phone.png` | 375x812 | Graph tab on a phone, unchanged (what the docs recipe takes for a phone); no need to attach |

## Reproduce

From the worktree at `dc60d68`, with a detached worktree of `cc93c3f` as `<base>`:

    just docs-screenshots-pr "<evidence>/before" "<base>" batch,batch-timeline,batch-gantt
    just docs-screenshots-pr "<evidence>/after" "<worktree>" batch,batch-timeline,batch-gantt
    uv run --script "<work>/verifier/shots2.py"

`shots2.py` takes the phone, 1000px and low-window files; `board.py` beside it names the two
checkouts (`WT`, `BASE`).
