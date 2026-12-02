# CR-545 before and after (verifier)

Before: base 55f9b451 (the base client, `git archive` of 55f9b451 served with `serve --ui`; no worktree).
After: 314ae01c3bdddd1b4cda3bbf7154e79aec17650b (the worktree's client files).
Both served over a temp copy of the `docs/demo` fictional demo (never the live planning folder),
phone 375x812, touch, real touch gestures through CDP `Input.dispatchTouchEvent`.

Reproduce (from `work/verifier/`): `uv run --script vprobe.py <before|after> <phone|short|history|desktop> <outdir>`.
Logs: `work/verifier/runs/{before,after}-{phone,short,history,desktop}.log`.

| Pair | Before (55f9b451) | After (314ae01c) |
|---|---|---|
| `.app` height at 375x812 | 812, bar `position: fixed`, token 62 vs bar 73 | 739, bar 73 in flow (`position: relative`), token 73 |
| Triage fold at scroll (`.tri` scrollLeft 289) | `.tri` 289 -> 0 (jumps back), `mainSh` 1674 -> 1265 | `.tri` 289 -> 289, bodies [0,120,0] -> [0,120,0], `.main` kept |
| Batch `.board` scrollLeft across a redraw | 629 -> 0 | 629 -> 629 |
| Batch graph `.gscroll` scrollLeft across a redraw | 799 -> 0 | 799 -> 799 |
| Triage page height | 1674 (`.tri` 1321) | 739 (`.tri` 448) |
| Lane heads while a column body is scrolled | `position: static` | `position: sticky` |
| Last column's two lanes | 643 px each, no overflow, nothing scrolls | 207 px each, scroll in themselves (touch scrollTop 45 and 45) |
| Home tiles | five, 171 x 109, two columns | four, 82 x 108, one row |
| History day view height | 968 | 673 chronological, 706 by state |
| History switch | none | Chronological / By state, persisted (`historyView`) |
| Selection bar vs bar | -3 px (overlaps) | 8 px clear |
| Toast vs bar | 1 px | 12 px clear |

Not capturable here: a real phone's dynamic browser toolbar (headless Chromium has none), so the
`100vh` jump itself is not shown; the before's `.app` is 812 where the after's is 739 only because
the bar moved into the flow. The PR names this as a Known gap.

Screenshots kept (after only, from the demo, in `<CR folder>/evidence/`): home-phone, triage-sticky-heads-phone,
triage-last-column-phone, history-chronological-phone, history-by-state-phone, dashboard-bottom-phone.
Each was opened as an image: no username, home folder, network address or key.
