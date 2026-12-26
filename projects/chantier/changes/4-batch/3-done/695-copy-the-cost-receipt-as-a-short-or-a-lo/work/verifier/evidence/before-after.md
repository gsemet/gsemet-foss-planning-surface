# CR-695, before and after (Verifier)

Before: base `aa0946a`. After: head `cecd606`. Demo data of `docs/demo/`, served at 127.0.0.1, clock
fixed at 2026-06-18T10:30:00Z, Chromium. `mobile-app` is a closed batch, `shop-api` a running one.

| Before | After | Shows |
| --- | --- | --- |
| before-pc-mobile-app.png | after-pc-mobile-app.png | laptop: the button's area, then the menu open (`aa0946a` / `cecd606`) |
| before-pc-shop-api.png | after-pc-shop-api.png | laptop, running batch, with Recompute (`aa0946a` / `cecd606`) |
| before-phone-mobile-app.png | after-phone-mobile-app.png | phone: the menu inside the page (`aa0946a` / `cecd606`) |
| before-phone-shop-api.png | after-phone-shop-api.png | phone, button wrapped to its own line, as on the base |

Head `cecd606` only:

- `side-by-side-mobile-app.png`, `side-by-side-shop-api.png`: short and long images, from the clipboard.
- `short-phone-mobile-app.png`, `short-dpr3-shop-api.png`, `short-dpr125-shop-api.png`: the short image
  at other sizes.
- `menu-fr-320.png`, `menu-fr-1001.png`, `menu-edge-en-320.png`, `menu-edge-en-360.png`,
  `menu-edge-fr-375.png`: the menu at narrow and boundary widths.

The base's long image is not kept: it is byte for byte the head's (C3 in `verify.md`).

## Reproduce

    git worktree add --detach <base folder> aa0946a6832e2b9b0f77d89a1ff11a22c4c16d4f
    uv run --script ../probe.py <head checkout> <base folder> <scratch folder> <out folder> images
    uv run --script ../probe.py <head checkout> <base folder> <scratch folder> <out folder> behaviour
    uv run --script ../probe.py <head checkout> <base folder> <scratch folder> <out folder> widths
    git worktree remove --force <base folder>
