# CR-622: before and after

Before: `origin/main` at `7fd0c72` (a detached worktree, removed after). After: the pushed head `a8be038`. The base has since moved to `d7c924c`, which changes no Gantt file.
All on the fictional demo (`shop-api`), clock fixed at `2026-06-18T10:30:00Z`, light theme. Laptop 1400x860, phone 375x812 with touch. Every image was looked at: none shows a username or a home folder.

| File | SHA | Caption |
| --- | --- | --- |
| `before/batch-gantt-pc.png` | `7fd0c72` | Gantt before: tall cards, bars in state colours |
| `after/batch-gantt-pc.png` | `a8be038` | Gantt after (`7fd0c72` to `a8be038`): two-line rows, bars in the agent's colour |
| `before/batch-gantt-phone.png` | `7fd0c72` | Phone before |
| `after/batch-gantt-phone.png` | `a8be038` | Phone after (`7fd0c72` to `a8be038`) |
| `after/batch-gantt-tooltip-frame.png` | `a8be038` | The board's tooltip on a bar part (the Gantt's frame, laptop) |
| `after/batch-gantt-phone-tooltip.png` | `a8be038` | The tooltip opened by a tap on a phone |
| `after/batch-timeline-pc.png` | `a8be038` | Timeline, same board: the lane colours the Gantt bars take |
| `after/batch-gantt-phone-long-id-fr.png` | `a8be038` | Proof, not for the PR: "CR-1234" and "#1234" whole, the French state word cut (snapshot edited) |

## For the PR

Attach, in Deliverables: the laptop pair, the phone pair, `after/batch-gantt-tooltip-frame.png` and, if wanted, `after/batch-gantt-phone-tooltip.png`.

## Reproduce

- Laptop and Timeline: `just docs-screenshots-pr <out> <checkout> batch-gantt,batch-timeline`.
- Phone and tooltip: `python <work>/verifier/serve.py <checkout> <scratch>` (a board on its own port over a scratch copy of the demo), then `uv run --script <work>/verifier/phone.py <head url> - <out>` (`<base url>` in place of `-` for the phone before) and `uv run --script <work>/verifier/narrow.py <head url> <out>`.
