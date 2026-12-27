# CR-131 before and after

- Before: `011a1c0fc24e085793e37ee750210e69da39fff9` (base, `origin/main`).
- After: `f49f4bdc0b07f48ac65215710dfc9befefd8767c` (head).
- Images: headless Chromium (Playwright of the worktree's environment), reports served on 127.0.0.1,
  widths 1280 and 390 px. No image shows a user name or a home folder.

## Pairs (checked-in example, scope `Core`)

| Before | After | What it shows |
|---|---|---|
| `before-area-1280.png` | `after-area-1280.png` | Area page: the new section between the facts and "Use cases", one deviation |
| `before-area-390.png` | `after-area-390.png` | The same, narrow |
| `before-requirement-1280.png` | `after-requirement-1280.png` | Requirement page: "Known deviation from RFC 4180 October 2005" |
| `before-requirement-390.png` | `after-requirement-390.png` | The same, narrow |
| `before-onepage-1280.png` | `after-onepage-1280.png` | One-page report: "Standards followed" |
| `before-onepage-390.png` | `after-onepage-390.png` | The same, narrow |

## Other states of the head

- `none-*`: a disposable bundle, scope `markdown` follows GFM 0.29 with no deviation.
- `five-*`: `requirements/` of the head, scope `core` follows OKF 0.3 with five deviations.
- `before-narrow-use-case-card.png` and `five-narrow-use-case-card.png`: the use-case card that the
  overlap measure flags at 390 px. It reads the same at base and head, with no visible overlap.

The footer of a `before-*`, `after-area-*` or `none-*` page may show another commit than the ones
above: those bundles sit inside the planning repository, and the footer names the commit of the
repository that holds the bundle.

## Logs

- `probe.log`: C1 to C11 through the `okfreq` CLI on disposable bundles (235 PASS, 0 FAIL).
- `browser.log`: what the browser read, link checks, and the one overlap flag.

## Reproduce

1. In an empty scratch folder, copy `../h.py`, `../run.py` and `../shot.py`.
2. Beside them, put `b/`: `git archive 011a1c0 src requirements tests examples skills docs/spec`,
   and `o/`: `git archive 5bfe42a src`.
3. From the head's worktree: `uv run --project <worktree> --python 3.12 --no-sync -- python <scratch>/h.py`.
4. Images: set `WORKTREE` to the worktree's path, then run `<scratch>/shot.py` the same way.
