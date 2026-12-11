# CR-619: before and after

- Before: base `2b2a9bc` (`2b2a9bc7cabc1f2a61d337468ec93de3ec2fab9a`), on a detached worktree.
- After: head `b4629c1` (`b4629c1edac251dbb62d75a7831b310fdcce86a4`).
- Both on the demo of `scripts/docs_screenshots.py` (made-up paths under `/home/demo`, clock 2026-06-18T10:30:00Z).

## Standard views (laptop 1400x860, phone 375x812)

Reproduce, from the head's worktree:

```
just docs-screenshots-pr <out>/before <base checkout> home,project
just docs-screenshots-pr <out>/after <head checkout> home,project
```

| Pair | What it shows |
| --- | --- |
| `before-home-pc.png` / `after-home-pc.png` | All projects, laptop: the Project card moves from the bottom to right under the title; under the table, Recent activity moves left (wide) and Open PRs right (narrow). |
| `before-home-phone.png` / `after-home-phone.png` | All projects, phone, first screen: after, the Project card comes first, above the project cards. Reaches only the heading of Recent activity and NOT Open PRs: use the full-height pair. |
| `before-project-pc.png` / `after-project-pc.png` | shop-api's Home, laptop, first screen: after, the Project card sits beside Open PRs (7/12 and 5/12), then the batch. Does not reach all three rows: use the full-height pair. |
| `before-project-phone.png` / `after-project-phone.png` | shop-api's Home, phone, first screen: Open PRs now sits under the Project card (it was hidden). Does NOT reach Earlier batches, Recent activity or Pipeline: use the full-height pair. |

## Full height (laptop 1400x1500, phone 375x2600)

Same demo surface, taken by a Playwright script that sets the taller viewport (`work/scratch/probe.py`, not published).

| Pair | What it shows |
| --- | --- |
| `before-full-all-projects-phone.png` / `after-full-all-projects-phone.png` | All projects, phone, whole page: before, no Open PRs at all and the Project card last; after, Project card, project cards, note, Recent activity, Open PRs. |
| `before-full-shop-api-pc.png` / `after-full-shop-api-pc.png` | shop-api, laptop, whole page: the three rows (Project card and Open PRs; batch and Earlier batches; Recent activity and Pipeline with Last merged). |
| `before-full-shop-api-phone.png` / `after-full-shop-api-phone.png` | shop-api, phone, whole page: before, Open PRs and Pipeline hidden; after, all six blocks in reading order. |

## For the PR's Deliverables

Attach, captioned with `2b2a9bc` and `b4629c1`: `home-pc`, `project-pc` or `full-shop-api-pc` (the second shows all three rows), `full-all-projects-phone`, `full-shop-api-phone`. These show every changed part; the standard phone pairs alone do not.

The click itself (a new tab, the board staying on All projects) is not visible in a still image: it is proved in `verify.md`.
