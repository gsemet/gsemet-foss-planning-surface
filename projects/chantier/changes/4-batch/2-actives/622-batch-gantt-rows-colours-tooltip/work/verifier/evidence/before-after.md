# CR-622: before and after

Before: `origin/main` at `7fd0c72` (a detached worktree under `work/scratch`, removed after). After: the pushed head `c11f0d0`.
All on the fictional demo (`shop-api`), clock fixed at `2026-06-18T10:30:00Z`, light theme. Laptop 1400x860, phone 375x812 with touch. Every image was looked at: none shows a username or a home folder.

| File | SHA | Caption |
| --- | --- | --- |
| `before/batch-gantt-pc.png` | `7fd0c72` | Gantt before: tall cards, bars in state colours |
| `after/batch-gantt-pc.png` | `c11f0d0` | Gantt after (`7fd0c72` to `c11f0d0`): two-line rows, bars in the agent's colour |
| `before/batch-gantt-phone.png` | `7fd0c72` | Phone before |
| `after/batch-gantt-phone.png` | `c11f0d0` | Phone after (`7fd0c72` to `c11f0d0`) |
| `after/batch-gantt-tooltip-frame.png` | `c11f0d0` | The board's tooltip on a bar part (the Gantt's frame) |
| `after/batch-gantt-phone-tooltip.png` | `c11f0d0` | The tooltip opened by a tap on a phone |
| `after/batch-timeline-pc.png` | `c11f0d0` | Timeline, same board: the lane colours the Gantt bars take |
| `after/batch-gantt-phone-cut-id.png` | `c11f0d0` | Defect, not for the PR: "CR-622" cut to "CR-62" on a phone (snapshot edited; the row has no lane there, hence the grey bar) |

## For the PR

Attach the laptop pair, the phone pair and `after/batch-gantt-tooltip-frame.png`. The phone images "after" are to be retaken once the cut CR chip is fixed (`verify.md`, Failed A).

## Reproduce

- Laptop: `just docs-screenshots-pr <out> <checkout> batch-gantt` (add `batch-timeline` for the Timeline image).
- Phone and tooltip: `python <work>/verifier/serve.py <checkout> <scratch>` (a board on its own port over a scratch copy of the demo), then `uv run --script <work>/verifier/phone.py <head url> <base url> <out>` and `uv run --script <work>/verifier/redraw.py <head url> <scratch>/s <out>`.
