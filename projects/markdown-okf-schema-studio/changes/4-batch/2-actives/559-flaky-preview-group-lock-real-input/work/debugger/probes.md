# Probes (read only)

Workbench source: the installed VS Code of the same versions as CI (1.148.0 and 1.149.0), under
`%LOCALAPPDATA%/Programs/Microsoft VS Code/<commit>/resources/app/out/vs/workbench` (661626d0e7, fd90a6deb0).

- `grep -o ".\{100\}doCloseActiveEditor(e=this.\{900\}" workbench.desktop.main.js`
- `grep -o ".\{200\}removeGroup(e,t){let i.\{300\}" workbench.desktop.main.js`
- `grep -o "findGroup({direction:c},u);.\{100\}" workbench.desktop.main.js`
- `grep -o ".\{100\}focus(){this\.activeEditorPane.\{100\}" workbench.desktop.main.js`
- `grep -o ".\{100\}did-focus.\{100\}" workbench.desktop.main.js`
- `grep -n "trackFocus\|interval\|did-focus" contrib/webview/browser/pre/index.html`

Failing trace: `work/scratch/failed.log`, "recent focus moves". Gate: `just check` in the worktree.
