# CR-713 before and after: editing keys in an embedded Studio

- Before: ea03dd805c71f216b8ede60a1b3d13eb2f07a8aa (base of the CR).
- After: a784667d4cc288ef5a87a063675587639adfa3df (pushed head).

| Pair | What it shows |
| --- | --- |
| `keys-before.txt` / `keys-after.txt` | Value and selection of the focused block and table-cell text box after each editing key. Before: no key changes anything. After: undo, redo, delete line and select all act. In both, the application heard no Ctrl key. |
| `keys-before-ctrl-a.png` / `keys-after-ctrl-a.png` | The block text box after Ctrl+A. Before: no selection. After: the three lines selected. Made-up content. |

## Reproduce

In a checkout of the SHA, run `npm run compile`, `npm run bundle`, `npm run bundle:web-host`, then
`node --test ../keys-probe.cjs` (the probe is `work/verifier/keys-probe.cjs`) with `PROBE_ROOT` set to
the checkout and `PROBE_SHOT` to the PNG to write.
