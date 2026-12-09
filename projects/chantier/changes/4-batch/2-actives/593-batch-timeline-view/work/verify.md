Head: 604915bf0b6f32110c6ced9191dbea070dee4acb

Verifier notes, CR-593, PR #600. Judged SHA of every claim below: 604915b (604915bf0b6f32110c6ced9191dbea070dee4acb).
Probe: work/verifier/probe.py (Playwright/Chromium, run as a host background task against a scratch copy of docs/demo in work/scratch/probe, clock 12:30Z, its own `chantier serve` on a loopback port, stopped by the script; afterwards no process with `--clock 2026-06-18T12:30:00Z` remains). Full output: work/verifier/probe-run.log. Prepared data: demo + a 2 h pause, a 20 min pause, a QA run O-1, CR-147 with 3 steps of 4 s, a coder, a 30 s rebase, a running CI; CR-146 blocked and waiting.

## Tests (604915b)
- `uv run --no-sync --project . python -m pytest tests/test_board_times.py tests/test_board_timeline_web.py tests/test_board_design.py -q` -> `67 passed in 1.08s`. PASS.
- Spec Evidence list of test_board_times.py (start/steps/return, step ended by next, open run/step, second take after blocked, cancel with no hand-back, stack/QA via agent events, pause with reopen and open, no event): all present as the cases of TIMELINES (start-steps-return, open-run-open-step, second-take-after-blocked, cancelled-no-handback, stack-and-qa-runs, pauses, no-event). PASS.
- Shipped-files test: tab after graph, Graph default on phone, keys in both languages, sheet linked, six contrast pairs: test_board_timeline_web.py, passed above. PASS.
- Driver notes, cited not re-run: `before first push at 604915bf: just check: pass`, `just eval-dry-run: pass (35 of 35)`; `gh pr checks 600`: all 8 pass incl. `just scenario (ubuntu-latest) pass 9m33s`. Long gate: log 20261209-091501.log first line `gate CR-593 branch chantier/batch-34/cr-593-... head 604915bf0b6f32110c6ced9191dbea070dee4acb`, result `pass at 604915bf0b6f32110c6ced9191dbea070dee4acb` (handoff CR-593). PASS.

## Browser, desktop 1400 and phone 390 (both runs, probe-run.log)
- Five tabs `['Kanban','Graph','Timeline','Gantt','Time cards']`. PASS.
- Page does not scroll sideways: desktop [1400,1400,1400], phone [390,390,390] (documentElement.scrollWidth, innerWidth, body.scrollWidth). PASS.
- Opens on "now": scrollLeft+clientWidth >= scrollWidth (1392/686/2078; 1714/364/2078); `now ->` chip hidden there; after scrollLeft=0 it appears; clicking it returns to the right end and hides it. PASS both sizes.
- Lane heads hold at the left edge: at mid scroll, 5 (desktop) and 6 (phone) heads sit 5 px from the box's left edge; heads of lanes not started yet are further right as designed. PASS.
- Blocks: 39 blocks, every shown text a whole form that fits (no clip): Driver, Inspector, Verifier, Coder r1/r2, r2, r3, CI, Cdr, 50 min, 7 min, 2 h 36, count `4`; 5 blocks no text (widths 4,4,6,6,15 px). Very short steps: the three 4 s steps are one count block `4`, widths as specified is not asserted pixel by pixel. PASS (the `Cdr` hit was my regex, it is the short form of a plain Coder).
- Pause over 30 minutes folded: `.pause.fold` width 150 px ("paused 2 h 00 · 09:15 -> 11:15"); the 20 min pause keeps 240 px (20 x 12). Hatched (repeating-linear-gradient). PASS both sizes.
- Blocked wait: CR-146 shows `blocked` badge, dashed line, `waiting 18 min` up to now; ready CRs `waiting 31 min`, `waiting 24 min`; `waited 9 min` on a merged CR. PASS.
- Read-out: click on the running block -> `Stack driver · Run · 11:40 → now · 50 min`; multi-step block lists steps; `aria-live="polite"`. PASS both.
- Keyboard: exactly 1 of 47 blocks/heads has tabindex 0; Tab from the tab bar lands in the view; arrows move block to block and to lane heads; focus ring `solid 2px rgb(29,92,99)` (accent); next Tab on desktop leaves the view. On phone the next Tab lands on the `now ->` chip (visible after scrolling), a button of the view by design (spec 7 gives it a focus ring), not a second block/head stop. PASS.
- CR heads: `role=link`, `data-open=c:CR-141`. PASS.
- Running point pulses: `animation tl-pulse 2.4s`; with prefers-reduced-motion: `animation none`. PASS.
- Hover on a lane lights its curves (`.curve.lit` 2, svg `.lighting`). PASS.
- Graph tab still renders at both sizes; phone fresh device with no `t=` opens `Graph`; desktop fresh opens `Kanban`. PASS.
- Phone tab bar: `overflow-x: auto`; at 390 px the five tabs fit (366/366); at 320 px scrollWidth 335 > clientWidth 296, page 320/320 (no sideways page scroll), the open Timeline tab is inside the bar after opening. PASS.
- Closed batch (mobile-app batch-02, `&t=timeline`): `.tl` count 0 and the note `This batch's record keeps no times.`. PASS.
- No page or console errors both sizes. PASS.
- No `style=` in the view's markup: `grep -n "style=" js/views/batch-timeline*.js js/model/timeline.js` -> no match; positions go through data-vars (dom.js `style.setProperty`, CSSOM). PASS.

## Failed
- Spec 5, "Running block": "The open block touches the "now" line with square right corners". Measured `getComputedStyle(.tl .blk.run)` border-top-right-radius / border-bottom-right-radius: `['4px', '4px']` at both sizes (probe-run.log: `FAIL: [desktop] running block has square right corners: ['4px', '4px']`, same for phone). `css/views/batch-timeline-blocks.css` `.blk` sets `border-radius: var(--radius-off-4)` and `.blk.run` only adds the hatch; no rule squares the right corners. The screenshot evidence/timeline-desktop.png shows the rounded ends at the now line. Neither the unit test nor DESIGN.md catches it.

## Screenshots
- docs/web-board/batch-timeline-pc.png opened: shows `shop-api`, `batch-03`, no username, no home folder (the sidebar shows demo names only). PASS.
- Kept in work/verifier/evidence/: timeline-desktop.png, timeline-phone.png, timeline-desktop-scrolled-mid.png, graph-desktop.png, graph-phone.png; each opened, none shows a username or home folder.

NOT VERIFIED
