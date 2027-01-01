# CR-707 before and after

Before: base `4b79d1d568b536f96af37971fbc7cc64b5f453a6` (detached worktree). After: head
`9266ed68cc5d19af58185f6aa9149bcca5f454b8`.

| What | Before | After | Change to see |
| --- | --- | --- | --- |
| Board, batch page (desktop, fictional demo project) | `before/batch-kanban-pc.png` | `after/batch-kanban-pc.png` | round bars of 3 become 5: `round 2/3` becomes `round 2/5` |
| `docs/cr-lifecycle.svg` | `before/cr-lifecycle.png` | `after/cr-lifecycle.png` | `next round (≤ 3)` becomes `(≤ 5)` |
| `docs/cr-lifecycle-simple.svg` | `before/cr-lifecycle-simple.png` | `after/cr-lifecycle-simple.png` | `≤ 3 rounds` becomes `≤ 5 rounds` |

Reproduce: Board, `just docs-screenshots-pr <out> <checkout> batch,batch-kanban` for the base and for
the head (the `batch-kanban` desktop image is the one kept). Diagrams, each SVG of the two checkouts
rendered at 2x in a headless browser.

Look, each image opened: the change is visible; no user name and no home folder in any of the six.
