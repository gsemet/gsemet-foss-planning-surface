# CR-695 verification: VERIFIED

Head: cecd6062dcad228b5d7c7c091e7f59c6658d66ab

open: none

C1 to C9 hold at this head (full pass, PR 756). Base: aa0946a. Proofs in `verifier/`.

## Claims

All judged at `cecd6062dcad228b5d7c7c091e7f59c6658d66ab`. `<head>` is the CR's worktree, `<base>` a
detached worktree of `aa0946a6832e2b9b0f77d89a1ff11a22c4c16d4f` (removed after the pass). Probes drive
Chromium on `docs/demo/` served at 127.0.0.1, fixed clock: `mobile-app` closed, `shop-api` running.
P = `uv run --script verifier/probe.py <head> <base> <scratch> verifier/evidence`.

C1: VERIFIED at cecd606. The click opens the menu, short then long, and copies nothing; each click asks again.
- `P behaviour` (`verifier/probe-behaviour.log`): `TOTAL 55 FAILED 0`.
- en and fr, on the first click, after a short copy, after a long copy and after a reload: both entries
  in order, focus on short, `aria-haspopup="menu"`, `aria-expanded="true"`, clipboard untouched, no
  toast, URL and local and session storage unchanged.

C2: VERIFIED at cecd606. The short image is the long one minus the detail, ends with barcode, thanks and scalloped
edge, with no blank area and nothing cut.
- `P images` (`verifier/probe-images.log`), PNG read back from the clipboard, both batches at laptop,
  phone, 3x and 1.25x (8 pairs); then `verifier/analyse.py` (`verifier/analyse.log`).
- Rows removed equal the page's detail height exactly: 264, 606, 264, 606, 396, 909, 264, 606.
  Between `.tfoot` and `.code` on the page: rule, eyebrow, CR rows, sum, and the rest on `shop-api`.
- With a tolerance of 8 levels out of 255, the short image's rows are all covered by the long image's
  top part and bottom part (`covered True`, 8 of 8). At tolerance 0, 5 pairs differ by rasterization,
  at most 2 levels on the bottom 200 rows.
- Short image: 0 clear rows at the bottom. `shop-api` carries the `NOT FINISHED` stamp.
- `probe-images.log` ends `FAILED 21 ['C2', 'C4']`: those are my first checks, too strict (exact row
  equality; screenshot diffs of a scrolled page). They are replaced by `analyse.py` here and by C4's
  second probe. No product fault behind them.

C3: VERIFIED at cecd606. The long image is today's.
- `P images`: `PASS C3 ... long PNG equals the base's PNG`, 8 of 8, byte for byte: (936, 1566),
  (936, 2332), (798, 1654), (798, 2326), (1404, 2349), (1404, 3498), (936, 1566), (936, 2332).

C4: VERIFIED at cecd606. The receipt on the page does not change.
- `P images`: the ticket's HTML during the short copy and after it equals the HTML before it.
- `verifier/probe_c4.py <head> <scratch>` (`probe-c4-tall.log`), windows tall enough not to scroll,
  laptop, phone and 3x, both batches, no action, redraw, short, second short, long: 30 screenshot
  comparisons, all `bbox None max 0`.
- `verifier/probe_c4b.py`: in a scrolled window the first copy moves the page's scroll; the head's short
  and long and the base's long give the same screenshot difference, and the HTML is the same.

C5: VERIFIED at cecd606. The menu closes with no copy, the keys work, a redraw keeps it.
- `P behaviour`, both batches: Enter and Space open it; ArrowDown and ArrowUp cycle; Escape closes it
  with focus on the button; a second click, a click on the bare page or on the receipt, leaving the
  page and the browser's Back close it; a click on the menu's padding keeps it; menu and focus survive
  a redraw, with new data on the running batch.
- Panel open (`shop-api`, CR-145): the first Escape closes the menu only, the second the panel.
- Enter on each entry copies that version (size checked), shuts the menu and refocuses the button.
  During a copy the button is disabled and reads "copying…". No console error.

C6: VERIFIED at cecd606. Where the page cannot copy, the button is greyed with its tooltip and there is no menu.
- `P behaviour`: no `ClipboardItem`, no `clipboard.write`, insecure context, each in en and fr: button
  disabled, tooltip visible with its words, no menu, no `aria-haspopup`.
- The CR changes this test file, so I ran it (the card's exception):
  `uv run --no-sync --project <head> python -m pytest -p no:cacheprovider -q <head>/skills/chantier/scripts/cli/tests/test_cost_shares_web.py`
  gives `37 passed in 7.21s`.
- The head's `test_cost_shares_web.py` and `web_cost_shares_render.mjs` run on the base client:
  `2 failed, 35 passed`; the failures are the open-menu test, en and fr. The greyed-button tests pass on
  the base too, as expected: the base already greys the button and has no menu. Their fixtures ask for
  the menu open, so a head that drew it on such a page would fail them.

C7: VERIFIED at cecd606. Same word keys in both languages, and the design test passes.
- Keys check: in the 37 passed above.
- `tests/test_board_design.py`: not run here (owed to CI). `gh pr view 756 --repo gsemet/chantier --json
  headRefOid,statusCheckRollup` at this head: `just check (ubuntu-latest)` SUCCESS, `just check
  (windows-latest, 1/2)` SUCCESS, `(2/2)` SUCCESS; `justfile`: `check: lint test release-notes`.

C8: VERIFIED at cecd606. Screenshots on the demo, in `verifier/evidence/` with `before-after.md`: the button's area
before and after with the menu open, laptop and phone, and short and long side by side.
- `P widths` (`probe-widths.log`), widths 320 to 1920, en and fr, both batches: 51 of 54 pass. The 3
  others are `mobile-app` at 320, 360 (en) and 375 (fr), where the menu reaches 12px into the page's
  side padding, past the Costs column. `verifier/probe_w.py` (`probe-edge.log`): the menu is inside the
  window (right edge 320 of 320, 355.6 of 360, 375 of 375), both entries clickable, no sideways scroll.
- The look, each kept image opened once: no username and no home folder; the only paths shown are the
  demo's made-up `/home/demo/tmp`. The menu's entries are whole in every image. The evidence
  plan asks for the CR's `evidence/`; my copies are in `verifier/evidence/`, as my card says.

C9: VERIFIED at cecd606. The gates pass at this head.
- Long gate, not rerun: `gates/20261226-195706.log`, first line `gate CR-695 branch
  chantier/batch-37/cr-695-copy-the-cost-receipt-as-a-short-or-a-lo head
  cecd6062dcad228b5d7c7c091e7f59c6658d66ab`, last `result: pass at cecd6062...`.
- `$CHANTIER handoff CR-695`: `[x] long gate passed`. It notes a first long gate at this head that
  failed (gates (github) 1 check, surface-board 7), judged load flakes by the Debugger; the pass above
  is the later run.
- Forge at this head: `just check` (ubuntu, windows 1/2 and 2/2), `just scenario (ubuntu-latest)` and
  `just eval-dry-run` (ubuntu, windows): 6 of 6 SUCCESS.

## Also checked

- `DESIGN.md` ("The Costs receipt", "Protected features", "The touch screen") and
  `docs/chantier-web.md` ("Copy as image") say what the specification asks.
- The long image keeps a clear band under its scalloped edge, as on the base; the short one does not.
- Not covered: Safari and Firefox (Chromium only).
- My demo boards were children of my foreground probe scripts, not host background tasks; each script
  stopped its own. A scratch copy was briefly locked (`PermissionError` WinError 32 on
  `board-forge.lock`) while a board exited; it is removed. No process was killed by name or pattern.
