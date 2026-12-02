# Before and after: the code-block caption written as an inline option (spec 3.8, A16)

Before: detached worktree of origin/main f9a111d976adf5261ff793f76e64b0bf9f854c31 (`npm ci`, so myst-parser 1.7.5, markdown-it-myst 1.0.19), removed at the end of the run.
After: the pushed head f0e7555b4f3efbbadd2cc440daeb272ca35098e1 (myst-parser 1.8.1, markdown-it-myst 1.1.0).

Reproduce (from the root of each tree, after `npm run compile`):
`node --import ./scripts/register-myst-patches.mjs <work>/verifier/probe/caption-shot.cjs "$PWD" <work>/verifier/evidence <label>`
It renders the fixture of spec 3.8 with `renderPreviewDocument` (the preview's own render path), writes the HTML (`caption-<label>.html-fragment.txt`) and one picture per theme (project theme variables of `test/visual/themes.ts`, `PREVIEW_THEME_CSS`).

| Pair | Before (main) | After (head) |
| --- | --- | --- |
| inline option `{code-block caption="[A](a.md) **b**"}` | `<figcaption>...<a>A</a> <strong>b</strong><a>A</a> <strong>b</strong>...` (twice) | `<figcaption>...<a>A</a> <strong>b</strong>...` (once) |
| option line `:caption: [A](a.md) **b**` | once | once |

Files: `caption-before-main-light.png`, `caption-before-main-dark.png`, `caption-after-head-light.png`, `caption-after-head-dark.png`, and the two HTML fragments.
The pictures come from a bare harness: the figure frame of the real preview stylesheet and the VS Code link colour are not applied (the links read dark blue on the dark picture), so they prove the duplication, not the final look. No picture shows a user name or a home folder (opened and checked: only the rendered captions).
The PR body carries a table, no picture; the pictures above are for whoever updates Impacts (pull-request guideline, "Screenshots in the PR").
