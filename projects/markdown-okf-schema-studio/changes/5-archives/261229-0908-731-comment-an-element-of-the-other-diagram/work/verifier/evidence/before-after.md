# CR-731 pictures, before and after

- Before: base `c83b8613fa95ea9d98b5671aff1dfc8179dbcc00`, detached worktree.
- After: pushed head `cee9df6b3b6bcf3db0ce8f6125f14f677a3c98d1`.
- Real web Studio in Chromium, made-up user name. Every sheet shows a flowchart beside the four types.

| Before | After | What it shows |
| --- | --- | --- |
| before-sheet-arrow-clicked-light.png | sheet-box-highlighted-arrow-picked-light.png | Before: a clicked arrow offers nothing but on the flowchart. After: highlighted box and picked arrow with Comment, per type. |
| before-sheet-arrow-clicked-dark.png | sheet-box-highlighted-arrow-picked-dark.png | The same, dark. |
| before-sheet-group-clicked-light.png | sheet-arrow-highlighted-group-picked-light.png | Before: a clicked group offers nothing but on the flowchart. After: highlighted arrow and picked group, per type. |
| before-sheet-group-clicked-dark.png | sheet-arrow-highlighted-group-picked-dark.png | The same, dark. |
| none (nothing is offered on the base) | participant-popover-light.png, participant-popover-dark.png | Both drawings of a participant highlighted; the thread opens against the clicked one. |

## Reproduce

Build the worktree (`npm run compile`, `npm run bundle`, `npm run bundle:web-host`), then from `work/verifier/`:

- after, with the head built: `node shots.js`
- before, with a detached worktree of the base built: `PROBE_WT=<that worktree> node before.js`
