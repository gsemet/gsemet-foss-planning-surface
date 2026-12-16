# Before and after (CR-641)

Before = base `0e1b3d73` (detached worktree of the CR's base). After = head `feaaa93a3f0fe8d0638bf2a8b6acb3c583179433`.
Demo: `docs/demo` copied and extended with 7 PRs to review and 7 drafts (probe `verifier/vprobe.py`, made-up `shop-api` project, clock fixed). Reproduce:
`uv run --script verifier/vprobe.py --checkout <worktree> --out <dir> --widths 375,1400 --tabs kanban,graph --shots` (ENDSHOT=1 keeps the list scrolled to its end).

| Pair | before (0e1b3d7) | after (feaaa93) | shows |
|---|---|---|---|
| Kanban, phone 375, panel open, list at top | before/stack-kanban-375.png | after/stack-kanban-375.png | two boxes (header, list) then one frame; columns on screen both |
| Kanban, phone 375, list scrolled to its end | before-end/stack-kanban-375.png | after-end/stack-kanban-375.png | drafts in a second box below the header, then inside the one frame with the header kept |
| Graph, phone 375 | before/stack-graph-375.png | after/stack-graph-375.png | block 2021px tall pushing the page, then capped at 320px |
| Kanban, laptop 1400 | before/stack-kanban-1400.png | after/stack-kanban-1400.png | after: control bar with -, + and the small-cards toggle |
| Graph, laptop 1400 | before/stack-graph-1400.png | after/stack-graph-1400.png | same look beside the view (viewport identical by design; the block's own height is 2021px before and 800px after, probe table) |
| Kanban zoomed out 50 %, laptop | (no zoom before) | kanban/kanban-zoom-out-pc.png | zoom out |
| Kanban very small cards, laptop and phone | (none before) | kanban/kanban-tiny-pc.png, kanban/kanban-tiny-phone.png, kanban/kanban-tiny-open-pc.png | one-line cards; open CR folder |

Not captured: none. The Graph at 1400 differs from its before only in the PR item's own height (a viewport capture shows the same top).
Every image looked at: no username, no home folder (demo and made-up `shop-api` names only).
