# CR-722 before and after

## Pair 1: a dropped address that leaves the workspace by an encoded `..`

| | File | Commit | What it shows |
| --- | --- | --- | --- |
| before | `before-cream-4-outside.png` | 954f4ee (base, with the head's integration test) | line 7 of the source holds `[Outside heading](../../../../../../studio-drop-outside-Ztcfwn/secret.md)`: the heading of a file outside the workspace was read and written |
| after | `after-cream-4-outside.png` | d8d5c68 (head) | the source holds only the two earlier drops; nothing was written for the third |

Both: Windows 11, real VS Code window, light theme. Both looked at: no user name, no home path.

The refusal notice is **not visible** in the after image, and cannot be: `.sphinx-preview-selection-status`
is visually hidden (1 px, `clip-path: inset(50%)`), a screen-reader live region. This is the behaviour of the base
too. The integration test asserts the notice's text.

## Reproduce

At the head, and in a detached worktree of 954f4eea that has the head's `test/integration/dropFiles.test.ts`
(the worktree needs a `node_modules`: `esbuild` imports fonts by a relative path):

```sh
export STUDIO_REAL_INPUT_SCENARIO=drop-files STUDIO_DROP_FILES_TAG=before   # or after
npm run test:integration -- --trusted-only
```

Screenshots: `out/reports/e2e/drop-files/<tag>-cream-4-outside.png`.
