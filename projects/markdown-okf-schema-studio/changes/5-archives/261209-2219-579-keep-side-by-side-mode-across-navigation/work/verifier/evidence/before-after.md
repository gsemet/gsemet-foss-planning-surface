# CR-579: before and after

Before: `3c7d21cae8a864e0cb7a1e14c469e831be159b2a` (origin/main, the PR's base).
After: `5e18bc1210e49f1039e3a5af1848b2126cf74ddf` (the PR's head).

## How they were produced

`../probe.cjs <worktree> <this folder> <before|after> <light|dark>`, run from `<worktree>` with
`fnm exec -- node --import ./scripts/register-myst-patches.mjs <probe> ...` after `tsc -p .` and
`node esbuild.mjs`. The base is a detached worktree of `3c7d21c`.

The probe runs the compiled extension (real activation, real renders, real page script in Chromium)
against a real Git repository holding two committed then edited documents (`a.md`, `b.md`) and one
untracked document. VS Code itself is the test suite's fake, so these are not shots of a VS Code
window. The real-window run of the same change is heavy run 48377165374 (see `../../../verify.md`).

Light is the preview's default theme, dark its "current" theme with Dark Modern colours.

## Pairs (each also as `-dark-`)

| Pair | Before, 3c7d21c | After, 5e18bc1 |
| --- | --- | --- |
| `1-first-on-light-{before,after}.png` | Side-by-side on: the first document's card | The same |
| `2-second-after-link-light-{before,after}.png` | Link to the second document: mode off, no card | Mode on, the second document's own card |
| `3-first-after-back-light-{before,after}.png` | Back: mode off | Mode on, the first document's card |
| `4-second-after-next-light-{before,after}.png` | Next: mode off | Mode on, the second document's card |
| `5-untracked-light-{before,after}.png` | Link to the untracked document: mode off, nothing said | Mode on, no card, "No comparison with the last commit is available for this document." |
| `6-first-back-from-untracked-light-{before,after}.png` | Back: mode off | Mode on, the card, no message |
| `7-second-off-light-{before,after}.png` | Second document, mode off | Turned off on the first, still off on the second |

Shot 7 of the base: the base had already reset the mode, so the probe's "turn off" click on the
first document turned it on again before the link; the link then turned it off.

Suggested for the PR: pair 2 (light) and pair 5 (light and dark).

Logs: `run-{before,after}-{light,dark}.log` (state read from the page at each step; no page error),
`head-tests.log`, `base-tests.log`, `base-tsc.log`.
