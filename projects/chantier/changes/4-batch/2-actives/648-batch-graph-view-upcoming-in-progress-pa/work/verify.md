# Verifier: CR-648, PR 680

Head: c5688835351a9b78f10a475a95956aedf61f9e74
Base: origin/main f3b9b2b8. Verdict: NOT VERIFIED (two defects). Proof scripts: `verifier/p*.py`, `vlib.py`, `serve.py`.
Every browser claim below was judged at the head SHA above, on the demo board served from the worktree
(`uv run --script verifier/serve.py <checkout> ...`), Playwright Chromium, probe command `uv run --script verifier/pN.py`.

## Checks cited, not run
- Forge checks at the head (`gh pr checks 680`): `just check` macos 1/2 and 2/2, ubuntu, windows 1/2 and 2/2: pass;
  `just eval-dry-run` ubuntu and windows: pass; `just scenario (ubuntu-latest)`: pass (run 49900587921).

## Failed claims
1. Narrow columns (item 6, spec section 7, Q17): at 180 px and 124 px the cards are cut. p-probe `p12.py`/`p13.py`:
   at 180 the state icon is clipped (29 to 61 px past the card edge) on every card with a stage chip; at 124 the CR number is
   clipped too (33 to 45 px) and the icon 85 to 117 px, titles wrap to 5 to 7 lines with mid-word breaks. Cause: the stage chip
   (`card-drop`, "2-actives") stays in `.card-top` and pushes number and icon out. Images: after/batches-width-180-pc.png,
   after/batches-narrow-124-pc.png. 260 px is fine.
2. Dashed arrows (item 10, also items 3 and 7 "met" arrows): `batch-graph.js` `path()` builds `const klass = met ? ' class="met"' : ''`
   and renders `html\`<path${klass} ...\``; the DOM class becomes the literal `"met"` (quotes included), so `path.met` never matches.
   `p16.py`: live shop-api arrow CR-141>CR-148 `class="\"met\""`, stroke-dasharray `none`; closed mobile-app CR-31>CR-32 likewise
   (a dependency recorded in the throwaway temp surface). The recorded dependencies of a closed batch (Q19) are not dashed.
   Image: after/batch-closed-pc-dashed.png (solid arrow).

## Proved (head c5688835)
- Item 1 centring: Batches 1400x860 delta -0.5 px, Batch Graph tab 0.0, at 1100 and 900 windows 0 to 0.2 (p1.py, p2.py).
- Item 2 band tops across columns spread 0 px for all three bands, at load, after state changes, at every width step (p2.py, p6.py).
- Item 3 follow/stop/Recentre: state change re-centres while following; vertical wheel and vertical drag stop and show Recentre;
  stopped keeps the band on screen; Recentre re-centres; sideways drag keeps following (p3.py, p4.py).
- Item 4 background drag moves both ways; press on a card, head link or "Narrow columns" moves nothing and opens nothing (p4.py).
- Item 5 shadows: off/top/end/"top end" by scroll position; none in page-scroll mode (p5.py).
- Item 6, apart from the cut cards: width steps (many 400,260,180,124, up to 540; one 280..960 capped at the box), "Narrow columns"
  toggle, Ctrl+wheel (default prevented, page scale 1), width kept after reload (`chantier.batchGraphWidthMany/One`), one-project
  `+` grey at the cap, no column head, no `‹ ›` (p6.py, p7.py). Arrow endpoints on cards at every width.
- Item 7 hover/focus dims and highlights in one column only, arrows lit, cleared on leave (p8.py).
- Item 8 page at or under 960 px (375 touch, 900, 1100, 1200 windows): page scroll, PR list below, no thin bar, opens centred,
  stop/Recentre by wheel and touch swipe, resize toggles correctly (p10.py, p11.py, p14.py).
- Item 9 phone Batches page: snap x mandatory, 349 px columns, no zoom buttons, bands aligned (p14.py).
- Item 10 apart from dashing: Finished band only, opened at the top, note shown, a card click changes no URL and opens nothing (p15.py).
- Item 13 `scripts/web_narrow_audit.py --widths 375,600,760,900,1100 --lang en --views batches,batch-graph,batch-closed,batch`:
  20 pairs, 0 defects (verifier/audit-after.md).

## UNVERIFIED
- Item 11 refused column and a batch with no CR: no demo batch fails or is empty and I did not force one. The "Loading..." column was seen in the In progress band.
- Item 12 Gantt: not compared in the browser. `git diff f3b9b2b8 HEAD --stat` touches no gantt or timeline file (shared card.css and tokens.css do change).
- One-project five-step ladder at a wide window (2200) and "column stays in place after a width change": not tested.

## Known gaps for the PR body
- `scripts/docs_screenshots.py`: `settle()`/the wait on `.batches .bcol .graph` does not wait for the "Loading..." sentence; a fresh `batches-pc.png` captured "Loading..." in both columns (the committed `docs/chantier-web/batches-*.png` were not checked by me).
- Defects 1 and 2 above, unless fixed.
- Item 11, 12 and the two untested one-project cases not proved in the browser.

## Images
See verifier/evidence/before-after.md; each image opened once, none shows a username or home folder.
Cleanup: board task ended (port 63046 silent), base worktree removed, state file with key deleted.
