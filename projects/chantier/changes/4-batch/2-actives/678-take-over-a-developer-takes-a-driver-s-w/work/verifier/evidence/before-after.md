# CR-678: before and after

Before: base `ed0efd8` (CR-677, detached worktree, removed afterwards). After: head `44914f4`.
The real web client, served by `scripts/docs_screenshots.py` on its made-up demo (`/home/demo/...`
paths), fixed clock 2026-06-18, light theme. On the demo copy the head's real CLI ran
`order handover CR-144` and `order done`; CR-144 has an open approval wait. The base build does
not know the handover and reads the same record as blocked.

## Pairs (`before-*/` and `after-*/`, same file name)

| File | Langs | Before (ed0efd8) | After (44914f4) |
| --- | --- | --- | --- |
| `project-pc.png` | en, fr | Waiting for you 2, CR-144 under Blocked | Waiting for you 1, CR-144 "handover", not under Blocked, "1 handover" |
| `batch-graph-pc.png` | en, fr | CR-144 "blocked" / "bloqué", 2 blocked | "handover" badge and legend entry, 1 blocked |
| `inbox-pc.png` | en | CR-144 "Blocked: handover: O-3" and its approval, 4 entries | no CR-144 entry, 2 entries |
| `triage-only-wait-pc.png` | en, fr | 2 blocked, 1 waiting for you | 1 blocked, 0 waiting for you |
| `card-only-wait-pc.png` | en, fr | CR-144 Kanban card "waits: approval" | "the user works on it", no waits line |
| `paused-banner-pc.png` | en | "1 CR waits for you: CR-144 (approval)." | "batch-03 is paused", no CR named |

`only-wait`: CR-145's own answer wait is cleared too, so CR-144's approval is the only open wait.
`paused-banner`: the same, with the batch's status set to `paused` by hand in the demo copy (not by
the `pause` command). The word is `handover` in French as in English. The card's and the graph
node's status sentence ("the user works on it") is the CLI's English text in French too, as
"waits for the user" is at the base.

## `live`

`live-tasks-box.txt` is a plain-text render of the real Tasks box (`clients/tui/boxes.py`) from
made-up rows, not a terminal screenshot: "handover CR-144" after the blocked CR. Taken at
`d6ad733`; `clients/tui/` is unchanged from there to `44914f4`.

## Look

Each of the 20 PNGs was opened: no username and no home folder; every path shown is made up
(`/home/demo/...`).

## Reproduce

    git worktree add --detach <base checkout> ed0efd8        # for the before; remove after
    uv run --no-project --script ../../scratch/shots_r4.py <head checkout> <checkout to run> <out> <en|fr> batch-graph,project,inbox pc
    uv run --no-project --script ../../scratch/shots_r4.py <head checkout> <checkout to run> <out> <en|fr> triage,batch-kanban pc quiet card
    uv run --no-project --script ../../scratch/shots_r4.py <head checkout> <checkout to run> <out> en batch-kanban pc quiet paused

The only-wait and banner files were then renamed to the names above.
