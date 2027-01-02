# CR-736 before and after

- Before: base `fe8faaf1a58dd2899e2b72b80afc0b94a6252eab` (detached worktree, removed after the pass).
- After: head `1c6a6a00f8bbd83d6593676adc912849bf3d4ee0`.
- Page: the fragment `renderPreviewDocument` gives for files on disk, with `out/bundle/preview.css` and the Light Modern variables of `test/visual/themes.ts`, in headless Chromium. The change touches no style.

| Pair | Document | Before shows | After shows |
| --- | --- | --- | --- |
| `case2-before.png`, `case2-after.png` | the example of case 2 | text, note, literal `</context>` | text, note |
| `card-before.png`, `card-after.png` | a card with an alert under a paragraph opening tag, then `After.` | text, card, literal `</context>`, `After.` | text, card, `After.` |
| `included-before.png`, `included-after.png` | an included part with blank lines around the alert | `Top.`, text, note, literal `</context>`, `Bottom.` | the same without the literal tag |

Reproduce, from the worktree, with the base built in `<base>` (`node node_modules/typescript/bin/tsc -p <base>`):

1. `node --import ./scripts/register-myst-patches.mjs <work>/verifier/probe.cjs . <base> <work>/scratch/probe`
2. `node <work>/verifier/shot.cjs . <work>/scratch/probe/docs <work>/verifier/evidence`
