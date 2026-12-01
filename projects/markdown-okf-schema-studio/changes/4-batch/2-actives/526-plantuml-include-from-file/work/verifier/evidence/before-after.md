# Before and after

- Before: base `860e9424f0c164ab30822a7a6b07d94af8b8b5b9`, built in a detached worktree.
- After: head `1ea4cd7b0df8840d9a1ebb1bcaffa42e0f729c39`.
- Same script and made-up documents on both sides; built-in PlantUML engine, trusted workspace, light theme,
  headless Chromium. The real preview manager, render worker, page bundles and host handlers run; the editor
  host is a stand-in, so the pictures show the preview content, not an editor window.

| Case | Before | After | Caption |
| --- | --- | --- | --- |
| `{uml} diagrams/flow.puml`, the file includes `participants.puml` | `before-uml-file.png` | `after-uml-file.png` | A diagram file with `!include`: before, "PlantUML file participants.puml could not be read."; after, the Writer and Reviewer sequence diagram is drawn. |
| `handbook.md` pulls `chapters/review.md` with `{include}`; its diagram includes `roles.puml` | `before-included-doc.png` | `after-included-doc.png` | A diagram of an included document with `!include`: before, "PlantUML file roles.puml could not be read."; after, the Author and Editor sequence diagram is drawn. |

All four pictures were opened and looked at: made-up paths only, no account name, no home folder.

## Reproduce

In a built tree (`npm run compile`, `npm run bundle`) of the base, then of the head:

```
node --import ./scripts/register-myst-patches.mjs <CR folder>/work/verifier/harness.cjs <tree> <empty output folder> ac1-uml ac1-included
```

The output folder receives `uml-file.png` and `included-doc.png`. Logs: `../run-base-ac1.log`, `../run-head-ac1.log`.
