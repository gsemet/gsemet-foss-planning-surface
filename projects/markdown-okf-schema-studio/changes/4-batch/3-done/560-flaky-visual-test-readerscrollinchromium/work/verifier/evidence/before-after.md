# Before and after, CR-560

No screenshot: the change is a test and requirement notes, nothing visible.

| Pair | Before | After | Shows | Reproduce |
| --- | --- | --- | --- | --- |
| Browser test with the product sources before and after the guarded fix | `before-old-src-3-runs.log`, `before-old-src-10-runs.log`: test of 309a5e0 with `src/` of `863355ee^` (12319b6), 13 of 13 fail on rule (a), attempt 1/3 | `after-head-20-runs.log`: 309a5e0, 20 of 20 pass, 0 skipped | The test still catches the bug and passes on right code | `node ../runs.mjs <repo root> <log> <runs>` after `just compile` |

Before worktree: detached at 309a5e024300dc40853886e3425ac41aa15d688d, then
`git checkout 863355ee^ -- src`, `npm ci`, compile (exit 2, 39 type errors, JavaScript emitted).
It was removed afterwards. The base of the pull request is a6209bf; the "before" here is the one the
specification names (`863355ee^` sources), not the base.
