# CR-710: product fixes, before and after

- Before: base `1b846272f3541fd998c7fa98ca5a767a62d4823f` (detached worktree, removed afterwards).
- After: head `c85abb2ae1c7961c882ceb3440aeb757b2c739bd`.
- How: the walk bench of each tree (real preview session and built page, Chromium), pane 760 x 600.

| Pair | Before | After | What it shows |
|------|--------|-------|---------------|
| Grid card | `grid-card-base.png` | `grid-card-head.png` | Before: title above header. After: header, title, body, footer. |
| Alert between context tags, under a heading | `alert-in-context-base.png` | `alert-in-context-head.png` | Before: the panel, the note, the text after the tag and the next heading are gone. After: all shown. |
| Context tag opening a list item | `context-tight-in-list-base.png` | `context-tight-in-list-head.png` | Before: no panel. After: `<context>` panel inside the item. |

To reproduce, from the root of a tree after `npm run compile` and `npm run bundle`
(`<S>` = `../../scratch/verifier-ci`, `<label>` = `head` or `base`):

```
node --import ./scripts/register-myst-patches.mjs <S>/probe.js <tree root> <shots folder> <label>
node --import ./scripts/register-myst-patches.mjs <S>/probe2.js <tree root> <shots folder> <label>
```

The base tree also needed a copy of `node_modules/@excalidraw` for `npm run bundle`.
The Markdown of each case is in the two scripts; the printed text of each case is in
`<S>/probe-{head,base}.log` and `<S>/probe2-{head,base}.log`.

Look at each image (opened as an image): no login name, no home folder, no path; document
content and the preview toolbar only. Each shows what its row says.
