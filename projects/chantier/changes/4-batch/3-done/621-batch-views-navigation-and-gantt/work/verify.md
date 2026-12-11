# CR-621 verification

Head: dc60d6817c702d427ad5cad5bfb7b0da2dd9f1d6

Base `cc93c3f` (`origin/main`). Worktree clean; `git ls-remote origin` and PR 646 (draft, base
`main`) show `dc60d68`. The move since the first pass is `7fb7f77..dc60d68`, one commit, 5 files,
+47/-11: `css/shell.css`, `css/views/batch-views.css`, `css/views/triage.css`, `DESIGN.md`, one
test; no `.js`.

Probes ran on the demo board with the clock fixed, in headless Chromium. Scripts are in
`work/verifier/` (`uv run --script <file>`; outputs of the last ones in `*.out.log`). The base was a
detached worktree of `cc93c3f`, removed after the pass. Boxes are `[top, bottom]` and main areas
`[clientHeight, scrollHeight]`, in window pixels.

## The first pass's failures

### F1. The view on a short window: fixed (`dc60d68`)

- `low5.py`: 1280x600 Timeline, Gantt, Kanban boxes [326,600], main [600,600]; 844x390 and 812x375
  boxes [452,620], main [390, 620] and [375, 620]: it scrolls (at `7fb7f77` it could not).
- `low3.py` (main area and box scrolled to their end): 1400x700 box [326,700]; 1366x625 [326,625];
  1280x560 [326,560]; 812x375 main [375, 620], scrolled 245, box [207,375]; 667x375 main
  [302, 514], scrolled 212, box [134,302]; `lastLaneInWindow: True` at every size.
- `low4.py`, 812x375 with touch: finger swipes move the main area to 245, box [207,375].

### F2. "The main area then scrolls to them": true (`dc60d68`)

- `low.py`, 1400x420: main [420, 494], view 200px; 1400x300: main [300, 494], view 200px.
- `shell2.py`: 1400x300, PR column beside the view 200px, main [300, 494]; scrolled to its end the
  column ends at 269 and the view at 300.

### F3. Screenshots: taken at `dc60d68`

19 images in `work/verifier/evidence/{before,after}/` (`before-after.md`), `cc93c3f` against
`dc60d68`, laptop, phone, 1000px with the panel closed and open, 1280x560. Each opened: legible,
made-up data, no user name, no home folder. They show what the description says (attached to
the PR since; third pass below).

## What the move touches (`dc60d68`)

### The shell, shared by every page

- `shell.py`, 15 pages (Home for all and for one project, Inbox, Triage, the five Batch tabs, PRs,
  History, Costs, Dashboard, Configuration, Help), head against base: at 1400x860 the geometry is
  the same but on Timeline, Gantt and Kanban (the change itself); the shell has no sideways scroll
  at any size and the main area's sideways overflow equals the base's. At 667x375 and 375x812
  (main area not changed by the move there) only the three tabs differ, and Triage at 667x375
  (columns 87px at base, 200px now, main [302, 403]).
- `shell2.py`, real wheel turns over the main area until nothing moves, 1400x860, 1400x500,
  1000x400, 812x375, 761x600: on the 15 pages the end of the page is on the screen and the main
  area is still at the window's top. Output `none` at each size.
  (The desktop wheel readings of `shell.out.log`, "page end below floor", are void: that probe's
  pointer was over the sidebar. A later import of `shell2.py` read Configuration at 812x375 as not
  scrolled, its early stop having ended the loop before the page answered; `config_end.py`, three
  runs: main scrollTop 14275 = `14650 - 375`, shell 256, main top 0.)
- Sidebar reach, `shell.py`, wheel over the sidebar: its end is at 478 in a 500px window, 378 in
  400, 353 in 375, the main area staying at top 0; at base it stayed at 609 (unreachable).
- `low2.py`, 1400x500: main 500px (631 at base), shell `scrollTop` 131 reaches the sidebar's end,
  box [326,500].
- Fixed overlays (file panel, backdrop, dialog, toast, bottom bar) are outside `.main`
  (`index.html`, `js/ui/dialog.js:69`, `js/ui/toast.js:35`), so the sticky main area does not hold
  them.

### The PR panel (`shell2.py`, `panel0.out.log`)

- Open panel, 4 cards: 160px at 1000x500, 812x375, 375x500, its list scrolling (118 of 502 to
  577px), main [500, 710], [375, 746], [427, 653]; 250px at 1000x800 and 246px at 375x812. Main
  scrolled to its end shows the panel's end each time.
- Shorter content: no card left, 131px at 812x375, 1000x500, 1000x800 (the content's height, under
  160).

## Earlier claims, run again at `dc60d68`

- `geometry.py`: 1400x860 Timeline and Gantt boxes [280,326,968,860], Kanban [280,294,968,860],
  main `clientHeight = scrollHeight`, window `scrollY` 0, nothing under the box; line, buttons and
  read-out (`aria-live="polite"`) in the frame; PR column beside. 375x812 boxes [12,359,363,739],
  at the bottom bar. 1000x800 panel above the view, closed by default, opens and closes, stays open
  across a tab change, view ends at 800. Graph and time cards: same as base at 1400, 1000, 375.
  Console errors `[]`.
- `pan.py`, `misc.py`: drag, buttons, Left and Right keys, Shift+wheel (default prevented) move the
  three views where there is something to scroll; a bare vertical wheel is not turned; Kanban at
  1400 has hidden buttons. A drag opens nothing and a plain click opens; keys on heads, blocks and
  the tab bar unchanged; focus handed to the box when a button disables; one binding after tab
  changes; Gantt buttons shown at 900, 780, 761px.
- `shell2.py`, phone Kanban finger swipe: 0 -> 312 -> 575 -> 312, no file opened; `panel0.py`, from
  `pan.py`'s own point: 0 -> 312. (`pan.py` printed `0->0` for that one swipe in this pass; two
  other probes at three points move it.)
- `zoom.py`: Timeline 1928 -> 2856, 3647, 4662, mark under the pointer held (664.0, 663.5, 663.3),
  max 7496 (x4.000), min 686; Gantt 446 -> 1784 (x4); phone 349..7496 and 400..1600; kept across
  tab change, resize and live redraw, reset by a reload; no zoom on Kanban.
- `misc.py`: zoomed Gantt has scroll places with no axis label; a vertical-only Gantt drags
  (`scrollTop` 80) with cursor `auto`; phone hint cut (219 of 1463px and of 690px); French labels.
  These are the description's Known gaps and are true.
- `pinch.py`: a synthetic pinch leaves the canvas and the page scale unchanged.
- Carried from 7fb7f77: pen drag moves the Timeline (600 -> 450): no `.js` in
  `git diff 7fb7f77 dc60d68`.
- Carried from 7fb7f77: the PR panel's header counts PRs to review, not drafts (`0` with 4 drafts):
  `batch-prs.js` unchanged by the move.
- Carried from 7fb7f77: Human decisions match `02-answers.md` (views-Q3, Q4, Q6, Q7, Q8), none
  invented; the CR has no `issue:` line; web client, `docs/web-board.md` and tests only
  (`git diff --stat cc93c3f dc60d68`, 25 files, no server, protocol, record or CLI code).

## Description (third pass, as posted, judged at `dc60d68`)

Head unchanged (`git rev-parse HEAD`, PR `headRefOid`: `dc60d68`). No behaviour proof was run again.

- `gh pr view 646 --json title,body,...` (`work/verifier/pr646.json`) against `work/pr-body.md`,
  line ends aside: `posted==pr-body.md True`; no `STALE`.
- Render, `gh api repos/gsemet/chantier/pulls/646` as HTML: 1 table, 10 rows, 17 images, 1 fold,
  every section heading present.
- Statements match the diff and the proofs here. Both wordings of the second pass are applied
  ("except on a very low window"; "CI green" checked).
- Screenshot table: the 17 links answered `200 image/png`; each file's SHA-256 equals the file of
  the same side and name in `work/verifier/evidence/{before,after}/` (`same` 17 of 17), so before is
  `cc93c3f` and after `dc60d68`, as the column heads say. Each was opened: its row's view and window
  match, before and after are not swapped, the panel-open row is after only (no panel at the base),
  no user name and no home folder. Copies: `work/scratch/pr646-images/`.
- Test plan, every box checked, each with its proof: tests and local gates below; "Evidence" the
  images above; "Review: approved at `dc60d68`": `log CR-621` has `r3 inspector approved at 7fb7f77`
  and `r3 approved at 7fb7f77, committed`, `dc60d68` being that commit and the move's head;
  "Verified at `dc60d68`": `log CR-621` has `verdict result=VERIFIED head=dc60d68...` (11:20:03Z);
  "CI green": `gh pr checks 646` lists 8 checks, all `pass`.

## Tests and gates (`dc60d68`)

- `uv run --no-sync pytest .../test_board_pan_web.py .../test_board_design.py` -> `65 passed in
  0.44s`.
- Fail on the previous code: `git cat-file -e cc93c3f:.../js/ui/pan.js` -> exit 128 (the file the
  tests read is not there); the new shell test asserts `position: sticky;` and `height: 100dvh;` in
  `.main`, absent from `git show cc93c3f:.../css/shell.css` and from `7fb7f77`'s. (Read from git:
  the write guard refused a copy of the test into the base worktree, outside this agent's folders.)
- `just check-changed cc93c3f`: exit 0, Biome `No fixes applied`, 23 of 234 test files,
  `274 passed in 7.27s`, release notes ok (`work/verifier/check-changed.log`).
- Long gate: `work/gates/20261211-113257.log`, first line `gate CR-621 branch
  chantier/batch-35/cr-621-batch-views-fill-the-window-pan-and-zoom head
  dc60d6817c702d427ad5cad5bfb7b0da2dd9f1d6`, `just scenario`, `result: pass`; `handoff CR-621`:
  `[x] long gate passed`.
- CI, `gh pr checks 646` at `dc60d68` (read 2026-12-11T11:18Z): the 8 checks pass (`just check`
  ubuntu 7m17s, macos 1/2 and 2/2, windows 1/2 and 2/2; `eval-dry-run` ubuntu and windows;
  `scenario` ubuntu).

## UNVERIFIED

- Trackpad pinch on real hardware, Safari's `gesture*` path, a real finger (CDP touch emulation
  only), Shift+wheel on macOS, Firefox, a real two-finger pinch on a phone. The description's Known
  gaps names all of them.

VERIFIED
