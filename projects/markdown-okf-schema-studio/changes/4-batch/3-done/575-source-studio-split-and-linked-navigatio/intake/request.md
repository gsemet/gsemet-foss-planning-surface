# Source/Studio split and linked document navigation

Origin: verbal bug report from the owner, 2026-12-08. No tracker issue.
Status: intake and grill only; no implementation requested.

## Owner's report

Markdown OKF-Schema Studio is the default editor for Markdown files in VS Code.
Opening a Markdown file therefore opens its rendered Studio view.

The owner expects entering split view to show raw Markdown on the left and Studio
on the right. Instead, two rendered Studio views appear. Manually switching the
left editor to Text Editor produces the desired layout.

The source and rendered view can scroll together. However, opening another
Markdown file changes only the active editor group, leaving the other pane on the
previous document. The owner expects both panes to follow the newly opened file
while preserving their respective source and Studio roles.

The owner supplied five screenshots illustrating the default editor association,
the split action, the duplicated Studio views, the manually recovered layout,
and the scroll-link control.

## Live reproduction

Reproduced on 2026-12-08 in a real VS Code Extension Development Host, launched
using the project's existing debug configuration.

- Local revision: `0577cefc`; extension manifest version: `1.15.1`.
- Restored missing Node dependencies with `npm ci`, then successfully ran
  `npm run compile` and `npm run bundle`. No product source or tracked
  configuration was changed.
- Other installed extensions were present in this host. This was not an
  extensions-disabled isolation run.

Steps and observed results:

1. Open the repository's `README.md`: it opens in Markdown OKF-Schema Studio.
2. Invoke VS Code's **Split Editor Right**: both editor groups display
   `README.md` in Studio.
3. Focus the left group and run **Markdown OKF-Schema Studio: Open as Text**:
   the left group becomes Text Editor; the right group remains Studio.
4. Open Studio's view controls and confirm **Anchor preview to text editor**
   is enabled (`Value: 1`, help text: "Preview and text editor scroll together").
5. With the right Studio group last active, click `CHANGELOG.md` in the Explorer.
6. The right group opens `CHANGELOG.md` in Studio, with the rendered heading
   "Changelog". The left group still displays `README.md` in Text Editor.

Additional live checks on the same day:

- **Source group active:** focus the raw `README.md` editor on the left, then
  click `CONTRIBUTING.md` in the Explorer. The left group opens that document in
  Studio, losing the visible source role; the right group remains on
  `CHANGELOG.md` in Studio.
- **Source-to-Studio scroll:** restore raw `README.md` on the left and Studio
  `README.md` on the right, with **Anchor preview to text editor** enabled.
  Scrolling the source moves Studio to the corresponding content, including
  "Edit schema-aware properties".
- **Studio-to-source scroll:** scrolling Studio farther down moves the source
  viewport from approximately lines 95-110 to lines 111-127. The source and
  rendered panes show the corresponding "Read wide tables and text" and
  "See what changed since the last commit" sections.
- **Local Markdown link:** from Studio `README.md` on the right, follow its
  `CONTRIBUTING.md` documentation link. An existing Studio tab for that target
  becomes active on the left, while the right stays on `README.md`. This does
  not preserve a source/Studio pair. The target Studio tab was already open;
  this does not establish how a target without an existing tab opens.
- **Original split screenshot:** the arrow points at the split-columns icon
  immediately before More Actions, visually matching the native split control.
  The original image does not expose a tooltip or command identifier.

### Isolated CLI/API reproduction

The owner requested a second reproduction without Computer Use. A focused
[probe](../work/reproduce-host.cjs) was run through the already installed
`@vscode/test-electron` library against the local VS Code executable, with a
fresh profile, empty extensions directory and synthetic Markdown workspace.
The profile associates `*.md` with Studio. No production code, project
configuration or personal VS Code settings were changed.

- Product revision: `0577cefc20b2296e6a1da14a7c60d6bb57009ce7`.
- VS Code: `1.149.0`; extension: `1.15.1`.
- Scenario duration: **3499 ms**; runner duration including host startup and
  exit: **5410 ms**. These are one measured run, not a performance guarantee.
- The probe uses `vscode.openWith`, native `splitEditorRight`, the extension's
  real `openAsText` command, group-focus commands and `vscode.open`.
- Snapshots from `vscode.window.tabGroups` confirm:
  1. Native split yields two Studio tabs of `source.md`.
  2. Open as Text restores raw `source.md` left and Studio `source.md` right.
  3. With Studio active, opening `other.md` leaves raw `source.md` on the left.
  4. With the source active, opening `third.md` shows Studio there instead of
     raw text, while the right Studio stays on `source.md`.
- The [machine-readable result](../work/host-probe-result.json) records all six
  snapshots and `bugReproduced: true`. Exit code 0 means the reported failure
  was reproduced; it does not mean the requested linked workflow works.
- The isolated host exited and its temporary workspace/profile were removed.
  The pre-existing product worktree entry `.codemender/` was left untouched.

To repeat from this CR's folder, with the product dependencies and compiled
bundle available:

```sh
fnm exec --using 24 -- node work/reproduce-host.cjs \
  /path/to/markdown-okf-schema-studio work/host-probe-result.json
```

This is an API-level reproduction of native editor commands and default-editor
routing, not a simulated Explorer mouse click or a webview rendering/scroll
test. The earlier live UI observations remain separate evidence.

The requested tooling and agent-guidance update has its own
[CLI/MCP debugging intake](../../direct-extension-host-debugging-cli-mcp/intake/request.md).

Limits of this reproduction:

- The split command tested was VS Code's native **Split Editor Right**. The exact
  command in the original screenshot is attributed by its icon and position,
  not by an observed tooltip; other preview/split buttons remain distinct.
- Back / Next has not been verified: the attempted Back action was interrupted
  by the UI automation tool. UI testing was then paused at the owner's request
  to research faster direct Extension Host debugging.
- Quick Open, search, links from the raw source, and a Markdown link whose target
  has no existing tab have not been tested.

## Behaviour to grill

Two related expectations need a product decision:

1. **Creating the pair:** provide an explicit source-left/Studio-right action,
   or also change what splitting a Studio editor does. Preserve the ability to
   open independent views deliberately.
2. **Following documents:** decide whether a source/Studio pair follows newly
   opened Markdown files automatically, follows only when an explicit navigation
   link is enabled, or remains independent.

Scroll synchronization and document-navigation synchronization must be described
separately. A scroll-link icon alone must not leave the document-following
behaviour ambiguous.

Further grill should settle which opening paths follow the pair, what happens
with multiple pairs or more than two groups, how a user detaches or pins one
pane, and how unsaved edits are preserved when navigating.

The owner selected a dedicated paired action, preserving native splits, with
document following enabled by default and an unlink option. See
[the interview answers](../02-answers.md). The remaining scope is still being
grilled; no implementation or specification has started.
