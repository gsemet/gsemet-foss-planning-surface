# CR-568 rebase on origin/main

Old head 8eed4875 (base 25536a1c). New base d4bf3d96 (b888082f, d4bf3d96). New head
dc066d74d76570b70413c841275046313e1752c1: one commit, message unchanged, no merge commit,
worktree clean, not pushed.

## Conflicts

One file, one hunk: `test/integration/previewEditing.test.ts`, the wait "the relative Markdown
link to open at its fragment" in `run()`.

- main (d4bf3d96): adds a `.catch` that reports the active editor, the caret line and the visible
  editors, and still compares `fsPath === referencePath`.
- CR: compares through `isSameFilePath(...)`, with `?.` on the caret line.
- Choice: both. The CR's condition, followed by main's `.catch` unchanged. The wait's label and
  intent are unchanged.

Main's `await waitForCurrentPreview(document)` and its comment, just above, merged without
conflict and are kept. The file has no BOM and no CRLF line, as before.

## The CR's two rules on what main brought

- `previewEditing.test.ts` is the only file changed both by main (25536a1c..d4bf3d96) and by the CR.
- In it, the one new-side `fsPath` comparison is the hunk above. The `fsPath` values in main's
  `.catch` are only printed. A search of the file for direct `fsPath` comparisons and `rmSync`
  finds nothing.
- `trust-security.restricted.acceptance.ts`, which main changed, is not a file of the CR (the CR
  touches `trust-security.vsix.acceptance.ts`). Left as main has it.

## Fast gate

Command, run once at dc066d74 in the worktree, no added load: `fnm exec -- just check`
Result: `check: passed` (all 15 steps passed, total wall time 159.0 s). No failing line.

Not run: any VS Code window suite (so the resolved wait has not run in a real window), preflight.
