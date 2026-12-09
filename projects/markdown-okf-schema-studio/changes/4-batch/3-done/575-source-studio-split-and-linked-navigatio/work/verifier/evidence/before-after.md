# Screenshots for PR 657 (Split a Studio tab into a linked source/Studio pair)

Real VS Code 1.147.0 window (CDP), throwaway profile, workspace folder `docs-demo`, made-up document `deploy-guide.md`.
No username or home folder in either image (both opened and looked at).

| File | Caption | SHA |
| --- | --- | --- |
| split-before.png | Before: Split Editor on a Studio tab gives two Studio views of the same file (no raw source). Anchor off. | 174f093f059ce47f4517fb8ff971439c86d45bad (parent of the feature commit 4111ede7, VSIX built from it) |
| split-after.png | After: the same split shows the raw Markdown source on the left and Studio on the right; the Anchor button (orange, on) links scrolling and document following. | df0c08f6cd6516dca303152bdcadf642d25a4511 (pushed head, VSIX from `npm run package`) |

Reproduce: `node work/verifier/shoot.mjs <before|after> <vsix> <out.png>` with `SCALE=1.5` (opens the file in Studio, Ctrl+\ Split Editor, expands the view controls, moves the pointer off the buttons, screenshots the window).
Before VSIX: detached worktree at 174f093f, node_modules junctioned, `vsce package --no-dependencies` (npm ls refused the junction). Detached worktree removed at the end.
