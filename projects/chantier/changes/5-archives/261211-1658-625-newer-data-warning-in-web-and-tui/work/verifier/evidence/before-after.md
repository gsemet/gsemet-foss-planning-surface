# CR-625: before and after

- Before: base `6a0e121` (6a0e1218b2935fce9c88f72c9c641bd601cdf916).
- After: pushed head `0d41fc7` (0d41fc79128a0cff61da38de7b33908be02cdeed).

All images are on the fictional demo folder (`docs/demo/`), with made-up paths and a fixed clock.
Each was opened and holds no username and no home folder.

## Pairs

| Pair | Before (`6a0e121`) | After (`0d41fc7`) | What it shows |
|---|---|---|---|
| Home, laptop | `before-home-pc.png` | `after-home-pc.png` | Newer build on disk: no sign before; the banner in the header after |
| Triage, laptop | `before-triage-pc.png` | `after-triage-pc.png` | Before, every write control is enabled; after, the banner and the disabled controls |
| Configuration, laptop | `before-config-pc.png` | `after-config-pc.png` | Before, the fields are editable; after, the banner and every field disabled |
| Home, phone | `before-home-phone.png` | `after-home-phone.png` | The same banner at phone width |
| `chantier live --once` | `before-tui-live-once.png` | `after-tui-live-once.png` | Before, no warning; after, the "newer data:" line first, above the panels |

`after-tui-own-older.png` (`0d41fc7`) has no before: it is the TUI's own check (the TUI runs 0.17.0,
the board 0.18.0), a line the base does not have.

## Cause shown in each after

- Web pairs: the throwaway checkout's `__version__` raised by hand from 0.17.0 to 0.18.0 under a
  running board.
- `after-tui-live-once.png`: a private-key client declaring `chantier-live/99.0.0`.
- Before pairs: the base checkout's `__version__` raised the same way, with at least 90 s of watching.

The "forge: gh api graphql" line in the TUI's ready panel is there in the before and the after
alike: the probe points `gh` at an empty configuration folder. It is not part of the change.

## Suggested captions for the PR's Deliverables

- Home page (before `6a0e121`, after `0d41fc7`)
- Triage page (before `6a0e121`, after `0d41fc7`)
- Configuration page (before `6a0e121`, after `0d41fc7`)
- Phone width (before `6a0e121`, after `0d41fc7`)
- `chantier live` (before `6a0e121`, after `0d41fc7`)

## How to reproduce

The probe scripts are in `work/verifier/`; `<s>` is a throwaway folder under `work/scratch`.

1. A throwaway checkout of each side: a clone of the head, a detached worktree of the base. Never
   the main checkout.
2. `setup.py <checkout> <s>`: a scratch surface made from `docs/demo/` as
   `scripts/docs_screenshots.py` makes it.
3. `board.py <checkout> <s>/surface --port 0`, as a host background task: `chantier serve` of that
   checkout, with `HOME` and `CHANTIER_CONFIG_HOME` in `<s>`.
4. `uv run --script flow.py <checkout> <s>/surface <out> before|after 0.18.0`: the web images and
   the written results.
5. `uv run --script tui.py <checkout> <s>/surface <image>`: the terminal image (for the after image,
   first `uv run --script clients.py <s>/surface ws`: the private-key client of a higher version).
6. `stop.py <s>/surface`: stops the board with its own `server.stop`.
