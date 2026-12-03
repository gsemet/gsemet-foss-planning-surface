# CR-564: before and after

- Before: base `0abd6260f56d0dfb950978a7dd407309fe5732a6` (detached worktree under scratch, removed after).
- After: pushed head `3964965854f22564d949b5efc48bad84abad5023`.

| Before | After | Shows |
| --- | --- | --- |
| `flow-before.txt` | `flow-after.txt` | run 7's CR-104 shape: accepted with the link only, then both refusals, nothing written, the complete text accepted with the same lease |
| `variants-before.txt` | `variants-after.txt` | each cause alone, the cases where nothing is refused, `--no-gate`, a dirty tree, a blocked CR's Driver |
| `matrix.txt` (both columns) | | the head test's inputs and two default-branch ones, through the real command on both |
| | `cards-help.txt` | the two cards as `help` prints them |
| | `pr-diagram-render.txt` | the description's diagram as rendered |

Reproduce: with the base worktree at `<CR folder>/work/scratch/v/base`, run from the CR worktree
`.venv/Scripts/python.exe -I <work folder>/verifier/harness.py flow|variants|matrix|cards`.
The forge is a fake `glab` on PATH; `ship`, `gate`, `verdict` and `handback` are the real commands.
No screenshot: no visual change.
