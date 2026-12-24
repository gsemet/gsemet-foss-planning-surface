# CR-678: before and after

Before: base `2b48d4b` (detached worktree, removed afterwards). After: head `d6ad733`.
Made-up demo (`docs/demo`, `/home/demo/...` paths), fixed clock 2026-06-18, light theme.
The demo copy has CR-144 handed over with the record `order handover` writes; the base build does
not know the record's object and reads the same CR as blocked.

## Pairs

| Pair | Before (2b48d4b) | After (d6ad733) |
| --- | --- | --- |
| `batch-graph-pc.png`, en and fr | CR-144 "blocked" / "bloqué", "2 blocked" | "handover" badge, legend entry, "1 blocked" |
| `batch-kanban-pc.png`, en | PR list says "blocked" | PR list says "handover" |
| `project-pc.png`, en and fr | Waiting for you 2, CR-144 under Blocked | Waiting for you 1, CR-144 "handover", not under Blocked, "1 handover" |
| `inbox-pc.png`, en | CR-144 "Blocked: handover: O-3" and its approval, 4 entries | no CR-144 entry, 2 entries |

Folders: `before-en/`, `after-en/`, `before-fr/`, `after-fr/`. After only: `after-en/batch-kanban-phone.png`,
`after-en/project-phone.png`.

## The defect

`after-only-wait/triage-pc.png` (d6ad733, CR-145's own wait also cleared, so CR-144's approval wait
is the only open wait): "6 in development · 1 finished · 1 blocked · 1 waiting for you". CR-144 is
handed over; the figure must be 0.

## `live`

`live-tasks-box.txt` is a plain-text render of the real Tasks box (`clients/tui/boxes.py` at
d6ad733) from made-up rows, not a terminal screenshot: "handover CR-144" after the blocked CR.

## Look

Each PNG was opened: no username and no home folder; every path shown is made up.

## Reproduce

    git worktree add --detach <base checkout> 2b48d4b5        # for the before; remove after
    uv run --no-project --script ../../scratch/shots.py <head checkout> <checkout to run> <out> <en|fr> batch-graph,batch-kanban,project,inbox <pc|phone|both>
    uv run --no-project --script ../../scratch/shots.py <head checkout> <head checkout> <out> en triage pc quiet
