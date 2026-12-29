# CR-743 before and after

Before: base `27cd6f626c59abdf3e01f7a5a0ffd6a9869b0dc5` (27cd6f6). After: head `6dc4eba120ee793813f4397afc0758c42ad81d1a` (6dc4eba).

The same action on both: in edit mode, drop `file:///outside/other.md` (outside the workspace) under the first paragraph.

| Pair | Before (27cd6f6) | After (6dc4eba) | Shows |
| --- | --- | --- | --- |
| light (cream) | `before-cream.png` | `after-cream.png` | before: nothing on screen; after: "Drop refused: Only files inside a workspace folder can be dropped." by the bar of the drop |
| dark | `before-dark.png` | `after-dark.png` | the same |

Single images, after only (6dc4eba):

- `after-narrow-480.png`, `after-narrow-320.png`: the notice stays inside a narrow preview.
- `after-cream-real-window-ci.png`: a real VS Code window, from the CI artifact `e2e-integration-1-attempt-1` of run 52504138340.

How taken: the embedded Studio (real session and built preview page) in headless Chromium, built with `npm run compile`, `npm run bundle`, `npm run bundle:web-host` on each side; script `../../scratch/verifier/probe.cjs <built root> <before|after> <this folder> shots`. The theme is the preview's own toolbar theme (cream, dark), not a VS Code theme.
