# CR-680: before and after

Before: the CR's base `b0979ffb`. After: the pushed head `59ecf6a`. Nothing here can be seen (rules, docstring, tests): no screenshot.

| pair | shows | reproduce |
|---|---|---|
| `c5-rules-before.txt`, `c5-rules-after.txt` | `chantier rules` lists the same nine files, `AGENTS.md` 155 lines then 94, `CONSTITUTION.md` in neither | `git archive <sha> -- '*.md'` into two scratch repositories, then `chantier --project <scratch repository> rules` |
| `c1-c4-check-move.txt` | the two bullets against the two sections word by word, and the sizes 16,914 then 8,084 bytes | `python -X utf8 ../check_move.py <worktree> b0979ffb 59ecf6a pr-729-body.md` |

After only: `c4-rename.txt` (`../rename.py`), `c6-search.txt` (`../search.py`), `c7-tests.txt`, `pr-729-body.md` (the description as read from the forge).
