# Before and after, CR-567

Before: base `0abd6260f56d0dfb950978a7dd407309fe5732a6`. After: head `df020dad3e865c126cbf4835ac9b3eeb245f2c4c`. Text only (no UI, no image). Local paths are replaced by `<demo>`, `<surface>`, `<scratch>`, `<head checkout>`, `<base checkout>`.

| Pair | Shows |
|---|---|
| `before.md` / `after.md`: `brief retro-critic --batch batch-01` | before: a brief with no point (exit 0); after: refused (exit 2) |
| `before.md` / `after.md`: `brief retro-critic --points <file>` | before: `unrecognized arguments: --points`; after: the numbered `=== points` section and the `planning folder:` fact |

How to reproduce: in a scratch git project of its own (`git init`, a bare `origin` remote, `chantier init`, `chantier open --direct --budget 5`), write the points file of after.md to `.agents/changes/4-batch/retro-points.md`, `CHANTIER_HOST=t3code`, then run each command with `uv run --project <checkout at that SHA> chantier`.
