# CR-702, before and after

- Before: `e7160890ed4b6ed36c81595befc79424f4b8c70f` (origin/main, a detached worktree).
- After: `7cad3829d367d074e9879841561500a95354e2a3` (the pushed head).
- Each file is one command's output by the real CLI of its side, on a fresh throwaway copy of
  `docs/demo` outside any repository. Keys are `<private key>` and `<read key>`, paths are made up.
  Each side ran its own Board on its own free port, so the port differs within a pair.

| pair | files | what it shows |
|---|---|---|
| `open`, `CHANTIER_HOST=t3code` | `before-t3code-open.txt`, `after-t3code-open.txt` | the two lines, before the CR list; nothing else changes |
| `board`, started | `before-t3code-board-started.txt`, `after-t3code-board-started.txt` | the two lines after `read-only:` |
| `board`, already running | `before-t3code-board-already-running.txt`, `after-t3code-board-already-running.txt` | the two lines after `read-only:` |
| `seat take`, batch running | `before-t3code-seat-take.txt`, `after-t3code-seat-take.txt` | the two lines among the arrival lines |
| `open`, `CHANTIER_HOST=claude` | `before-claude-open.txt`, `after-claude-open.txt` | identical: another host is unchanged |
| C7, a real browser | `c7-progress-link.png` (after only) | the page the printed address opens, this machine's paths rewritten to `C:/demo` in the page |

How to reproduce: on a copy of `docs/demo` in its own git repositories with an `origin`, run at each
side `board --stop-idle`, `open projects/mobile-app/changes/3-ready/barcode-scan --default-branch
main`, `board`, then `seat take session-1`, with `CHANTIER_HOST` set as named. The probe that did it
is `../evidence.py`, section `pair`; `../pairs.py` cut these files out of its log
(`../../gates/verifier-full-pair.txt`); `../browser.py` took the image.
