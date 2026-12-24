# CR-677: before and after, taken by the Verifier

- before (base): `2ad92058611a341eb5c810e127b5763cb5f01bc6`
- after (head): `a5db4e55e4b0d6f50fa705dd29d338fbbafb5664`
- headless Chromium 160.0.8195.19 on Windows, window 800x600, made-up page content only
- script: `../probe.test.cjs`; its full figures: `../probe-all.md`, reruns in `../probe-run2.md`

| pair | what it shows | before | after |
|---|---|---|---|
| `find-escape-base.png` / `find-escape-head.png` | real Escape in the find bar, the block focused before Ctrl+F far from the match | page jumps 1543 -> 41, match out of the window | page stays at 1543, match in the window, block has the focus |
| `dialog-cancel-base.png` / `dialog-cancel-head.png` | `previewConfirm` closed by Cancel, focused block out of the window | 1500 -> 41 | 1500 -> 1500, focus given back |
| `radio-arrow-height-change-base.png` / `radio-arrow-height-change-head.png` | ArrowDown in a radio group taller than the window, height change in the same frame | 575 -> 550, focused option out of the window, not reported | 575 -> 55, focused option in the window, reported |
| `list-enter-height-change-base.png` / `list-enter-height-change-head.png` | Enter in a list field taller than the window, height change in the same frame | 1500 -> 1154, new input out of the window, not reported | 1500 -> 32, new input in the window, reported |

## Reproduce

From the worktree at the head:

1. `node node_modules/typescript/bin/tsc -p .`
2. Base copy in `out/verifier-base/`: `git archive 2ad92058 src scripts test tsconfig.json package.json` extracted there,
   the head's `test/` copied over it, then `tsc -p .` in that folder.
3. `node --import ./scripts/register-myst-patches.mjs --test <path of probe.test.cjs>`
   It writes the figures to `probe-all.md` and these images to `evidence/`.

The base copy was removed after the runs.
