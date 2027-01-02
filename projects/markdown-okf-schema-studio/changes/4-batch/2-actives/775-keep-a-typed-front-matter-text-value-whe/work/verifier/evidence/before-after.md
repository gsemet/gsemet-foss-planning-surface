# CR-775 before and after (Windows only, VS Code 1.151.0, isolated profile, light theme)

Before: base 76eab682b24606a7fd77b247fef72fecc8a866c2 (detached worktree of origin/main, removed after the captures).
After: head 622a1eab895acd4e50d46cad344cbef8cc16cb09.

Reproduce, with the scripts in `work/verifier/`, for a compiled and bundled worktree:
`node launch.mjs <worktree> <run dir> <port> "Default Light Modern"` (background), then
`node drive.mjs <worktree> <run dir> <port> before|after <out dir> light`, then `node close.mjs <worktree> <port>`.
The document has no schema; each edit is click the value, Ctrl+A, type, Enter, Ctrl+S.

| Pair | Before | After | Shows |
| --- | --- | --- | --- |
| Title editor, `Fix for bug #12` typed | before-light-1-title-editor.png | after-light-1-title-editor.png | YAML box (monospace) / text box (preview font) |
| Table after the four edits | before-light-2-table-saved.png | after-light-2-table-saved.png | `Fix for bug`, nested `Step 1: install`, `[draft] Ann`, `2` / the four texts as typed, `2.0` |
| File after the four edits | before-light-file.diff.txt | after-light-file.diff.txt | data lost / text kept |
| Object editor | before-light-3-object-editor.png | after-light-3-object-editor.png | YAML box, unchanged |
| Array editor | before-light-4-array-editor.png | after-light-4-array-editor.png | list item editor, unchanged |
| Table before any edit | before-light-0-table-before-edit.png | after-light-0-table-before-edit.png | same starting point |

The most useful pairs for the PR are the title editor and the saved table.
Not captured: dark theme (the change touches no colour), macOS and Linux.
