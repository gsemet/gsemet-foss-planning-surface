# CR-661: before and after

Before: the base, `1c95153`. After: the pushed head, `4430b71`. Both in one detached worktree, removed afterwards. No screenshot: nothing to see beyond command text.

| Pair | Shows | Reproduce |
|---|---|---|
| `matrix-before.txt` (1c95153) / `matrix-after.txt` (4430b71) | One scratch change at a time (13 edited paths of the rule, one added topic, one deleted card, one renamed card, 3 control paths): before, neither byte test is selected; after, both are, and the controls select neither | `python select_matrix.py <worktree>`: per change, `just test-changed HEAD --list`, so the scratch change is the whole diff |

After only (`4430b71`):

- `red.txt`: a scratch edit of `references/coder.md` and `references/topics/lease.md` fails `just test-changed HEAD` with the three messages.
- `green.txt`: with exactly the figures they name, the same command passes.
- `selection-tests.txt`: `test_changed_tests.py` passes, and its two new tests fail on the base's script.
