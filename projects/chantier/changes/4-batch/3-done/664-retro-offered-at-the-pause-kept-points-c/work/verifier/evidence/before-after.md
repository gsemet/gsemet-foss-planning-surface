# CR-664: diagrams before and after

Before: `19ec4d0` (the base, `19ec4d0d4c14f5e401eebcbe253d15a7e3a8ef41`). After: `d8243f0` (the pushed head, `d8243f0282d6eae7536bbd7faa9832f4b2d474cc`). Both sides are read from git objects.

Reproduce all seven pairs:

```
uv run --script <work>/verifier/shots.py <worktree> <work>/verifier/evidence 19ec4d0d4c14f5e401eebcbe253d15a7e3a8ef41 d8243f0282d6eae7536bbd7faa9832f4b2d474cc
```

| Pair | Caption |
|---|---|
| `batch-flow-before.png` / `batch-flow-after.png` | `19ec4d0` / `d8243f0`: the Retro critic box goes from "checks the retro, at the pause" to "checks a retro you ask for". |
| `batch-flow-server-before.png` / `batch-flow-server-after.png` | `19ec4d0` / `d8243f0`: the same change of the Retro critic box, on the board variant. |
| `batch-lifecycle-before.png` / `batch-lifecycle-after.png` | `19ec4d0` / `d8243f0`: the paused box says "Completion report; retro on your yes"; the retro box becomes "retro, only on your yes", offered at the pause, and only the picked points are filed. |
| `cr-folder-lifecycle-before.png` / `cr-folder-lifecycle-after.png` | `19ec4d0` / `d8243f0`: the release CR's `work/` no longer lists `retro.md`, only `fix-<n>.md`. |
| `cr-lifecycle-before.png` / `cr-lifecycle-after.png` | `19ec4d0` / `d8243f0`: the release writes `problem:` notes instead of `work/retro.md`; the Foreman drafts points on your yes, not at each pause; you pick what is filed. |
| `cr-lifecycle-simple-before.png` / `cr-lifecycle-simple-after.png` | `19ec4d0` / `d8243f0`: "Archived" no longer says retro; the retro points are "only on your yes"; you pick what is filed. |
| `release-driver-before.png` / `release-driver-after.png` | `19ec4d0` / `d8243f0`: `retro.md` becomes "problem notes"; the Retro critic runs "on a yes"; the owner picks what is filed. |

Not captured: `docs/how-chantier-works.svg`, `how-chantier-works-simple-direct.svg` and `how-chantier-works-simple-foreman.svg` change only their `<desc>` text, so nothing visible changes.
