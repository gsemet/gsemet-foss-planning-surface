Head: 65ca9195f897b7c62260d0b1da51e13cb63f4fa0

Verifier notes, CR-593, PR #600. Judged SHA of every claim below: 65ca919 unless it says `carried from`.
Probe: work/verifier/probe3.py (scratch copy of probe.py, plus a left-radius check), Playwright/Chromium against a scratch copy of docs/demo (work/scratch/probe), clock 12:30Z, its own scratch surface and `chantier serve` on a loopback port, stopped by the script (`ds.stop`). Full output: work/verifier/probe-run.log. After the run no process carries the probe's clock flag; the `chantier serve --seat` processes still running are the user's live board, not mine.

## Round-3 fix (the one earlier failure)
- Running block right corners, 1400 px: probe-run.log `PASS: [desktop] running block has square right corners: ['0px', '0px']`; left corners kept: `PASS: [desktop] running block keeps left radius: ['4px', '4px']`. PASS.
- Same at 390 px: `PASS: [phone] running block has square right corners: ['0px', '0px']`, `PASS: [phone] running block keeps left radius: ['4px', '4px']`. PASS.
- Screenshots evidence/timeline-desktop.png (the hatched "50 min" block ends square at the now line) and evidence/timeline-phone.png opened: square right end, no username or home folder. PASS.
- The change: `git show 65ca9195 --stat`: DESIGN.md (1 line), batch-timeline-blocks.css (+1), test_board_timeline_web.py (+8).

## Tests (65ca919)
- `uv run --no-sync python -m pytest tests/test_board_times.py tests/test_board_timeline_web.py tests/test_board_design.py -q` (in skills/chantier/scripts/cli) -> `68 passed in 0.50s` (67 before, plus the corner test). PASS.
- Driver notes, cited not re-run: `before first push at 604915bf: just check: pass`, `just eval-dry-run: pass (35 of 35)` (earlier SHA; the moves since are the corner fix and rebases). `gh pr checks 600` now: all 8 pass (just check on macOS 2, Ubuntu, Windows 2; just eval-dry-run Ubuntu and Windows; just scenario (ubuntu-latest) pass 8m52s). Long gate: log 20261209-091501.log first line names head 604915bf0b6f32110c6ced9191dbea070dee4acb, result pass at that SHA: carried from 604915b: the later commit changes one CSS rule, a test line and a DESIGN.md line, and CI's scenario job is green at the new head.

## Spot checks with CR-589's editor below (probe-run.log, both sizes unless noted)
- Five tabs `['Kanban','Graph','Timeline','Gantt','Time cards']`, Timeline right after Graph. PASS.
- Phone fresh device with no t=: `open tab is 'Graph'`; desktop fresh opens Kanban; Graph tab renders. PASS.
- No sideways page scroll: desktop [1400,1400,1400]; phone checks pass (390 px bar [366,366,'auto',390,390]; 320 px page 320/320). PASS.
- Opens on now (scrollLeft+clientWidth >= scrollWidth), `now ->` chip hidden, appears after scrolling back, returns and hides. PASS.
- Lane heads hold at the left edge when scrolled. PASS.
- Pause over 30 min folded to 150 px, the 20 min pause keeps 240 px, hatched. PASS.
- Read-out on click, aria-live polite. PASS.
- One tab stop among 47 blocks/heads: `1`; Tab from the tab bar reaches the view; arrows move. Desktop: next Tab leaves the view. Phone: the probe printed `FAIL: [phone] one more Tab leaves the view`; the focused element is `<button class="tag off tl-jump">now ->`, the view's own chip button (visible after the scroll steps), not a second block/head stop. Same finding as in the 604915b judgment, accepted there as by design (spec gives the chip a focus ring). Not a failure of the spec.
- Pulse `tl-pulse 2.4s`; prefers-reduced-motion: `['none','0s']` both sizes. PASS.
- Hover lights curves; closed batch shows the note and no `.tl`; no page or console errors. PASS.
- Asyncio `ConnectionResetError` tracebacks in the log come from Playwright on Windows at context close, not from the page.

VERIFIED
