# CR-765 before and after

- Before (base, origin/main): `e4756f3cd7835980d94dc88b6b7d41df709f1947` (e4756f3)
- After (pushed head of PR 938): `71296855b668fe88468bb2d061ff5dc6c4803773` (7129685)

Both sides are the built preview page in Chromium, driven by the preview session, on the same made-up
document that shows a made-up `flow.mmd`.

## Pair: a double-click on a box of a `.mmd` diagram

| Before (e4756f3) | After (7129685) |
| --- | --- |
| `before-1-double-click.png`: the box is outlined with the "Comment" button, no field opens | `after-1-double-click.png`: a field opens over the box with "Collect" selected |

## The rest of the edit (after only: the base has no such screen)

- `after-2-typed.png`: "Gather" typed in the field.
- `after-3-written.png`: the diagram redrawn with "Gather"; `flow.mmd` holds the new label.
- `after-4-refused.png`: with unsaved changes in `flow.mmd`, the field keeps its text and says "Save or
  revert the changes of flow.mmd before editing its text here."

## Reproduce

From the worktree root, after `npm run compile && npm run bundle` on the side to capture:

    node --import ./scripts/register-myst-patches.mjs <work folder>/verifier/probe.js <checkout> <new folder> shots <evidence folder> before|after

The before was captured on a detached worktree of e4756f3, removed afterwards.
