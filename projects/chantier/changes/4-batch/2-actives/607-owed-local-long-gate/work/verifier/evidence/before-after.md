# CR-607 before and after: the web board's long gate cell

Before: base `232d91e` (origin/main). After: head `9c1d894`. Visible change: the "Long gate" cell of
the Batch page's PR list. Phone is included because the `white-space: normal` rule applies there too.

| Pair | Files | Before shows | After shows |
| --- | --- | --- | --- |
| Top that crossed an inserted CR, desktop 1400x860 | `gate-before-top-pc.png`, `gate-after-top-pc.png` | CR-103 `carried from 0bc5f71` | CR-103 `carried from 0bc5f71; run owed (across CR-102)` |
| Same state, phone 375x812 | `gate-before-top-phone.png`, `gate-after-top-phone.png` | same words | same words, on two lines, nothing cut |
| Stack handed back, desktop | `gate-before-ready-pc.png`, `gate-after-ready-pc.png` | CR-104 `carried from f50963c`, CR-103 `carried from a4980b4` | CR-104 `carried from f50963c; run owed (what it crossed could not be read)`, CR-103 `carried from a4980b4 (across CR-102)` |
| Same state, phone | `gate-before-ready-phone.png`, `gate-after-ready-phone.png` | same words | same words, wrapped, nothing cut |

All eight were opened: legible, made-up project `proj` and CRs, no username, home folder or local path.

## How to reproduce

- Worlds (throwaway project, fake `gh`): `<WT>/.venv/Scripts/python.exe work/verifier/harness/h.py <WT> <world> stack`
  (the "ready" pairs) and `.../h_next.py <WT> <world>` (the "top" pairs).
- Capture: `uv run --script work/verifier/harness/shot.py <WT> <source root> <world> <out dir> <label>`.
  Source root: `<WT>` for the after; for the before, the base's `skills/chantier` extracted with
  `git archive 232d91e5 skills/chantier` (no detached worktree was created). Both builds serve the
  same world. The script starts `serve --port 0 --stop-idle`, reads the DOM texts and stops the board
  with `POST /api/v1/call/server.stop` (key `<key>`, never written down).

## The Coder's captures (`evidence/before`, `evidence/after` of the CR folder)

The desktop pair shows the gate cells on the demo. The phone pair (`gate-phone.png`, before and after)
shows no gate cell at all (the graph's cards only): it does not show the change, do not attach it.
