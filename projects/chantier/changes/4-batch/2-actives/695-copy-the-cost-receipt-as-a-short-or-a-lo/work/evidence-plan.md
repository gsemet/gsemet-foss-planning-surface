# Evidence plan (CR-695)

Real flow: Chantier Web on the demo (`docs/demo/README.md`) served at 127.0.0.1, Costs page, Chromium, batches `mobile-app` (closed) and `shop-api` (not closed). Scratch folder for every board write: the CR's `work/scratch`. A probe from the Coder exists: `work/scratch/probe.py <worktree> <shots folder>`; write your own or check it before trusting it.

- C1: click opens a two-entry menu (short, then long); clipboard untouched; after a copy and after a reload the next click asks again.
- C2: the short PNG read back from the clipboard holds head, stamp (shop-api), shares, groups, split, total, budget block, barcode, thanks, scalloped edge; no per-CR detail, no blank area, nothing cut. Look at the image.
- C3: long PNG has the same size and pixels as with origin/main's web client, both batches.
- C4: the on-page receipt is unchanged before, during and after a short copy.
- C5: Escape (focus back on button; an open panel stays open), outside click, second click, arrows, Enter; menu survives a page redraw; leaving the page closes it.
- C6, C7: run `tests/test_cost_shares_web.py` and `tests/test_board_design.py`.
- C8: screenshots by `.agents/guidelines/screenshots.guidelines.md`: the button's area before and after with the menu open, laptop and phone sizes; the short and long images side by side. Save under the CR's `evidence/`. `shop-api`'s ticket can print a transcript path holding the user name: scrub it in the page, through redraws, before any shot; no image may show a username or home folder.
- C9: the long gate is the Driver's; do not run it.
- Tests: show that the new or changed tests of `tests/test_cost_shares_web.py` fail with origin/main's web client.
