# CR-590 before and after

Before: base `origin/main` at 0c1d79a91b3fb14787d9c8c668458e0f23fc3db5 (detached worktree).
After: pushed head b2fce848c6c2ceff10bec2ceb550689b0e557ca2.
Light and dark themes. Made-up names and pictures only. All images opened: no username, no home folder.

## Pairs

| Before (0c1d79a) | After (b2fce84) | Shows |
| --- | --- | --- |
| `before-saved-70-light.png`, `before-saved-70-dark.png` | `after-saved-70-light.png`, `after-saved-70-dark.png` | Same Markdown (picture section of `test/visual/fixtures/45-review-threads.md`), zoom 70 %. Before: the four picture threads are orphaned ("the thread block is not valid"), no frame. After: two solid frames, one frame on an inline SVG, a dotted resolved frame, an outline for the picture that is gone. |
| `before-saved-200-light.png`, `before-saved-200-dark.png` | `after-saved-200-light.png`, `after-saved-200-dark.png` | The same at zoom 200 %: the frames stay over the same areas of their pictures. |
| `before-drawing-light.png`, `before-drawing-dark.png` | `after-drawing-light.png`, `after-drawing-dark.png` | Two drags on one image. Before: nothing happens. After: two frames, each with a remove control, and the Comment box ("2 frames on The settings page"). |
| `before-drag-held-light.png`, `before-drag-held-dark.png` | (same moment as `after-drawing-*`) | Before, mouse still down: no frame, the browser's own image drag has started. |

## After only (the state cannot exist before)

| File | Shows |
| --- | --- |
| `after-notfound-popover-70-light.png`, `-70-dark.png`, `-200-light.png`, `-200-dark.png` | Popover of the outlined picture: "Target not found: the framed image is no longer here." |
| `after-written-file-shown-light.png` | The file written by a real create, shown again: both frames at the drawn places. |
| `written-by-create.md` | That file: markers around the image, `<target kind="image">` with two native frames, image line unchanged. |

## How to reproduce

`<worktree>` is the CR's worktree at b2fce84, `<verifier>` is `work/verifier/`, `<tree>` is `<worktree>` (after) or
the base copy (before). The base copy was `git worktree add --detach <worktree>/out/base 0c1d79a`, compiled with
`npm run compile` and `npm run bundle` (dependencies resolve from the parent worktree). In `<worktree>`, compiled:

```bash
fnm exec -- node --import "file:///<worktree>/scripts/register-myst-patches.mjs" <verifier>/probe.cjs <tree> <worktree> saved <worktree>/out/verify <verifier>/evidence
fnm exec -- node --import "file:///<worktree>/scripts/register-myst-patches.mjs" <verifier>/probe.cjs <tree> <worktree> draw <worktree>/out/verify <verifier>/evidence
```

The probe uses the real renderer, the real page runtime and the real comments controller (in-memory document
store) in Playwright Chromium. It is not a VS Code window; the real window is covered by the
`real-input/comment-frames` scenario of CI run 48685277347.
