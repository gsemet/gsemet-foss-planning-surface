# CR-706: before and after

Each file holds one pair: before at `dfb40f9` on the left, after at `8558425` on the right, both
captioned in the image. All were opened: no username, login name or home folder; the paths shown
are made-up ones (`/home/demo/...`). The only change is the role's name: same layout, nothing
clipped.

## Attach these five (they matter most)

- `web/inbox-pc.png`: the Inbox page.
- `web/costs-pc.png`: the Costs page, the role's share and label.
- `web/help-pc.png`: the Help page, topic names.
- `diagrams/how-chantier-works.png`: the main docs diagram.
- `diagrams/batch-flow.png`: the flow of a batch.

## All pairs

Board pages, demo data:

| file | what changes |
|---|---|
| `web/inbox-pc.png` | role name on the Inbox |
| `web/costs-pc.png` | "Site Manager" in the costs |
| `web/costs-phone.png` | the same, phone width |
| `web/costs-open-pc.png` | the same, a receipt opened |
| `web/help-pc.png` | Help topics |
| `web/config-settings-pc.png` | settings text |
| `web/project-pc.png` | project page |

Docs diagrams (every changed `docs/*.svg`), rendered at 2x:

`diagrams/` `batch-flow-server.png`, `batch-flow.png`, `batch-lifecycle.png`, `batch-modes.png`,
`cr-folder-lifecycle.png`, `cr-lifecycle-line.png`, `cr-lifecycle-simple.png`, `cr-lifecycle.png`,
`how-chantier-works-simple-direct.png`, `how-chantier-works-simple-foreman.png`,
`how-chantier-works.png`, `planning-modes.png`, `release-driver.png`.

## Known gap

`docs/direct-mode-session.png` and `docs/status-report-done.png` are pictures of real sessions.
They are unchanged and listed in the PR's "Known gaps".

## To make them again

- Board: `just docs-screenshots-pr <out> <checkout> <views>`, once on a detached worktree of
  `dfb40f9` and once at `8558425`.
- Diagrams: `uv run --script ../svg_shots.py <checkout> dfb40f9 8558425 <out> <scratch>`.
- The pairs: `uv run --script ../pairs.py <shots> <this folder>`.
