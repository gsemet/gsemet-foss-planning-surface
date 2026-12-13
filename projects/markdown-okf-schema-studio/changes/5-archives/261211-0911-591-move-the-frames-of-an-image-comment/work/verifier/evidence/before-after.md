# CR-591 before and after

Before: base `b2fce84` (b2fce848c6c2ceff10bec2ceb550689b0e557ca2, CR-590's branch head).
After: head `9a0b9e6` (9a0b9e60a067a37dc35cb083f751a6dad1de4739).

Same page action on both: fixture `45-review-threads`, comments on, the picture threads of
`test/visual/imageFrameScenarios.ts`, "Fleet loop" scrolled to 100 px, click on the first frame of the
thread with two frames. Viewport 900 x 1000, scale 2.

| Pair | Before | After | What it shows |
| --- | --- | --- | --- |
| Popover open, light theme | `before-popover-light-b2fce84.png` | `after-popover-light-9a0b9e6.png` | Before: two frames with no control, the popover covers the picture and part of both frames. After: each frame has eight grips and a remove control, the popover sits below the picture and covers none of it. |
| Popover open, dark theme | `before-popover-dark-b2fce84.png` | `after-popover-dark-9a0b9e6.png` | The same in the dark theme. |

How to reproduce:

1. `npm run visual:render` at the head.
2. `git worktree add --detach <head worktree>/out/vbase b2fce848`; copy the head's
   `test/visual/imageFrameScenarios.ts` and `test/visual/scenarioIds.ts` into it (the scenario does not
   exist at the base), copy `node_modules/@excalidraw/excalidraw/dist/prod/fonts` into it, then
   `npm run visual:render` there.
3. `uv run --no-sync --group docs python work/scratch/verifier/capture_popover.py <head> <base> <this folder>`
   (the dark page is the light page with the theme variables of `themes.ts` `dark`).

Look: each of the four images opened; no user name and no home folder path in any of them.
