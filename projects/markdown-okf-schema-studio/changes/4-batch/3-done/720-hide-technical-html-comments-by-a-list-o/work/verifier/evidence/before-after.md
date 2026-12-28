# CR-720: before and after

`<wt>` is the CR's worktree, `<work>` the CR's work folder. Before: `db8e5200` (base). After: `954f4eea` (head).

## Pair 1: the VS Code preview (C17)

| Image | SHA | What it shows |
| --- | --- | --- |
| `c17-before.png` | `db8e5200` | Three gray chips at the `markspec:` markers and one for the ordinary comment |
| `c17-after.png` | `954f4eea` | Only the chip of the ordinary comment; the markers leave no chip and no empty row |

Same document (`report.md`, made up: three `markspec:` markers around a table and a list, one comment
"a note for the reviewer") and same user settings in both, `preview.hiddenComments: ["markspec:"]`; the
base has no such setting and ignores it. The file is unchanged by both runs.

Reproduce, from `<work>/verifier/`, once per root (`<wt>`, then a detached worktree of `db8e5200` after
`npm ci`, `npm run compile` and `npm run bundle`):

    node probe-vscode-launch.cjs <root> <Code.exe 1.151.0> probe-before-after.cjs '{"markdownOkfSchemaStudio.preview.hiddenComments":["markspec:"]}' c17-before|c17-after

Outputs: `c17-before.log`, `c17-after.log` (in `<work>/verifier/`).

## Other captures, all at `954f4eea`

| Images | What they show | Reproduce (from `<work>/verifier/`) |
| --- | --- | --- |
| `embed-1-no-list.png`, `embed-2-markspec-list.png` | Sample embedded application in Chromium: no list, then the list `markspec:` at creation | `node probe-embed.cjs <wt> evidence` |
| `embed-3-after-setHiddenComments.png`, `embed-4-editor-open-list-changed.png` | `setHiddenComments` on a running Studio; a list change while a block editor is open | same |
| `vscode-1-not-set.png`, `vscode-2-markspec.png`, `vscode-3-settings-json-active.png` | Setting not set, then `["markspec:"]`, then a change made in `settings.json` as the active editor | `node probe-vscode-launch.cjs <wt> <Code.exe 1.151.0>` |
| `vscode-4-editor-open.png`, `vscode-5-comparison.png`, `vscode-6-review-comment.png` | Change with a block editor open; side-by-side comparison; review comment beside a hidden marker | same |

The embed run needs `npm run package:embed` then `node scripts/embed-sample.mjs` in `<wt>` first.

## Look

Each image was opened: none shows a username or a home folder. Window titles show the made-up folder
`notes`, the sample application page shows no path, and the comment author is "Reviewer".
