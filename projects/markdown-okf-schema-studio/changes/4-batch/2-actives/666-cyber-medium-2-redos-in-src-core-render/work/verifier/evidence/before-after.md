# CR-666 before and after

Before: b25bc32e246e87be9db095bb6e24e6c27063eb17 (base). After: b39fc268f29a68b487fef89b87fc1ae8a1a5caa1 (head).
Node v24.22.2, Windows. No screenshot: the change claims no visual change.

How to reproduce, from the worktree at the head:

- base: `git archive b25bc32e src test tsconfig.json package.json scripts` unpacked into
  `out/verifier-base/` and compiled with `tsc` to `out/verifier-base/out`;
- head: `tsc` with `--outDir out/verifier-head`;
- each probe: `node --import ./scripts/register-myst-patches.mjs <work>/verifier/<probe>.cjs <arguments>`.

| Pair or result | Shows | Probe and arguments |
|---|---|---|
| `rows-base.txt`, `rows-head.txt` | each row of the specification's table: time and result digest | `rows.cjs <out folder>` |
| `whole-base.txt`, `whole-head.txt` | crafted documents through `renderPreviewSource`, and the accepted exception | `whole.cjs <out folder> <scratch folder>` |
| `extensions-base.txt`, `extensions-head.txt` | the syntax-check scans through the render | `extensions.cjs <out folder>` |
| `hostile-base.txt`, `hostile-head.txt` | the new `linearScans` tests, red then green | `node --import ./scripts/register-myst-patches.mjs --test <out folder>/test/core/render/linearScans.test.js` |
| `disallowedHtml-base.txt`, `changed-tests-head.txt` | the tests the change edits or adds | same, on the compiled test files |
| `differential.txt`, `tags.txt` | random inputs, base against head in one process | `differential.cjs <base out> <head out>`, `tags.cjs <base out> <head out>` |
| `pages.txt` | the repository's Markdown, base HTML against head HTML | `pages.cjs <base out> <head out>` |
| `scaling-head.txt`, `known-issues-head.txt`, `known-issues-bare.txt` | the figures of the requirement scenarios and known issues | `claims.cjs <out folder> <scratch folder> <mode> [shape count]` |

The home folder is written `<home>` in the saved outputs.
