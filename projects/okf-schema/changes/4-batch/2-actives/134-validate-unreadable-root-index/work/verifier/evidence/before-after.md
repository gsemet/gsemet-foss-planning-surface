# CR-134: before and after

- Before: `393404e834b816cf58457d974e9167d508fc55a2` (origin/main).
- After: `57f7d86eeca7115d0fbe01101389b151244fdb62` (PR 119 head).
- No screenshot: the change is command text output, and the project has no screenshot guideline.
- Each transcript marks its lines `[base]` or `[head]`; paths are relative.

| Pair | What it shows | Transcript |
|------|---------------|------------|
| Unreadable root index | before "conformant", after one W25 with cause and fix | `C1-C2.txt` |
| Date that does not exist | before a `ValueError` traceback, after W25 | `C3.txt` |
| `----` and `--- ` lines | before silent, after W26 with the line number | `C4.txt` |
| Index with no section | before silent, after W27 | `C5.txt` |
| Log with no date heading | before silent, after W28 | `C6.txt` |
| Exit codes | unchanged but for `validate --strict` | `C7.txt` |
| Last line of `validate` | no "conformant" with a new code | `C7b.txt` |
| `okfreq` | before traceback on a bad date, after W25, W26, W28; never W27 | `C7c.txt` |
| `lint` | prints the four, keeps the bytes | `C8.txt` |
| Existing findings | same output and exit codes on 23 bundles, new codes removed | `C13.txt` |

Head only: `C9-C10.txt` (fresh and shipped bundles), `C11-C12.txt` (documented cases),
`C14-targeted.txt` (tests and `okfreq` checks), `C1-edges-and-doc-examples.txt`.

## Reproduce

The scripts are kept in `../scripts/`. In a scratch folder `S`:

1. `git worktree add --detach S/w 393404e834b816cf58457d974e9167d508fc55a2`
2. `uv venv S/vb --python 3.12`, then `uv pip install --python S/vb/Scripts/python.exe S/w` (not editable).
3. `git -C S/w checkout --detach 57f7d86eeca7115d0fbe01101389b151244fdb62`
4. `uv sync --all-groups --python 3.12 --project S/w`
5. Copy the scripts into `S` and run each with `S/w/.venv/Scripts/python.exe`. They write their
   transcript to `../../verifier/evidence/` from `S`, so `S` sits two levels below `work/`.
