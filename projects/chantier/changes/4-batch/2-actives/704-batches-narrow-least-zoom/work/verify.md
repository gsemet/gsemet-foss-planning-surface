# CR-704 verification

Result: VERIFIED, C1-C13 hold.
Head: f14594cfe6aecef8c675a35982b26a1812d51fbc
open: none
Not failed, to know: A (side columns empty on opening on short or 360px phones, partly from the new
clear-scroll), B (rest far off centre on busy batches), C (priority chip), in "Findings".

## Method

SHA judged for every claim: `f14594cfe6aecef8c675a35982b26a1812d51fbc` (short `f14594c`); before: `27bee4ccf92d50af5f7550b81d59b09606ae1270`.
The real board in Chromium (Playwright), made-up surface, fictional project names, fixed clock.
Command form (scripts in `verifier/probes/`, results in `verifier/logs/`, traceback noise and paths removed):
`uv run --script ver.py --checkout <tree> --surface <main|dense|two|one> --probe <probe>.py --out <dir>`.
"main" is six projects, one with 62/84 merged and one with a long name; "dense" is five with many CRs in progress.
Not mine to run and not run: the test suite and the fast gate (CI covers them, C13).

## Claims

C1 VERIFIED at f14594c. `p_measure.py` (main), windows 320 to 1024 wide, en and fr, no width kept, no `z=`.
Output (`measure-table.txt`, step 0 of each window): `zoom=off/on z=None st=None`; at 375x812 `inView=3 w=[116.3]`; at 700x900 `inView=5 w=[134.8]`.

C2 VERIFIED at f14594c. `p_behaviour.py` (main, 375x812), `beh.log`, box 349:
kept 180 gives `w 174.5, inView 2`; 260, 400, 540 give `w 349, inView 1` (540 is the filling column); 124, `''` and `999` give `w 116.3, inView 3, out:off`.
Kept 180 with `z=400`: `w 349`, stored stays `180`. Kept 540 with `z=124`: `inView 3`, stored stays `540` (the address drops the default `z`).
`+` twice then reload: `w 349, stored 540`.

C3 VERIFIED at f14594c. `p_measure.py`, every step up and then down. Columns by box width: 294: 2,1; 318: 3,2,1; 334: 3,2,1; 349: 3,2,1;
474: 4,3,2,1; 674: 5,4,3,2,1; 714 and 734: 6,4,3,2,1. In every line `sum` of widths = `box`, `cut=0`; `down-inView` rises at each `-` press.
`p_two.py` (surface two, `two.log`): two projects fill the box at `174.5+174.5=349` and `337+337=674`, dots hidden; one press gives one column, dots shown.

C4 VERIFIED at f14594c. `p_behaviour.py` and `p_swipe2.py`. `›` and `‹` presses: `cut []`, dots `111000, 001110, 000111, 011100, 111000`.
Touch drags dx -170, -60, -300, 250, 80, -200, -340, 340, and a diagonal one: `cut 0` each, dots follow (`swipe2.log`).
Window resized to 500, 344, 375 after a swipe, and full page: `cut []`.
Seen on base and head alike: a vertical synthetic drag after swipes can move one column sideways (`swipe3.log`, `swipe3b.log`); columns stay whole.

C5 VERIFIED at f14594c. `p_measure.py`: `H=[80.8]` for all heads, line tops `L=[[8, 29, 55]]`, mark `[16, before name, one line, ellipsis]`,
`titleHolds True` (the link's title has the project name), `62/84` whole in every line. Where the count does not fit, the word "merged" is cut off whole, never partly.

C6 VERIFIED at f14594c. `p_measure.py`: `bands=[0, 0, 0]` (tops differ by 0px) and `BAD={}` (card side spaces equal; no arrow or ring outside its column) at every window and step.

C7 VERIFIED at f14594c. `p_measure.py` and `p_dense.py`: `BAD={}` / `other={}`: state icon inside the card and on the number's line, burst cards included; titles 3 lines at most; no hyphenation.

C8 VERIFIED at f14594c. `p_measure.py`: no card crosses the lower edge of the heads on opening (`BAD={}`). `p_dense.py`, windows 320x568 to 780x800, five steps:
`under=0` in every line (`dense.log`). `p_follow.py`, after a drag that stops following then Recentre: `under: []`, `follow: true`; after live updates: `under: []`.
A drag too small to stop following leaves cards under the head until the next redraw: the user's own scroll, which the spec allows.

C9 VERIFIED at f14594c. `p_behaviour.py`, `beh.log`: opening `legend: false, expanded: "false", BUTTON "Legend"`; click unfolds 8 entries, second click folds;
Tab reaches the button, Enter opens, Space closes, Enter opens; after a live update (98 cards) still `legend: true, expanded: "true"`;
six dots, `111000` and following the swipes (C4); French: `Légende`, `glissez pour les autres projets`, French entries.

C10 VERIFIED at f14594c (before 27bee4c). `p_evidence.py`, `p_shots.py`; pairs in `verifier/evidence/before-after.md`.
Against `mock.html` and `screenshot-before.png`: three columns on the phone (before: one filling); heads of three short lines and equal height (before: unequal);
name on one line with ellipsis; `62/84 merged` on one line; number and icon on the first card row, title below, no clipping, no hyphenation;
no card under the head; dots, swipe hint and `Legend ▸` in place of the open legend. All match; the mark before the name is the specified addition.

C11 VERIFIED at f14594c (before 27bee4c). `p_shots.py` on both trees, then `diff.py before after`:
`batch-graph-{wide,phone,w700}.png identical`, `timecards-{wide,phone}.png identical`;
`batches-wide{1400,1180}*.png differs` only in a strip 8 to 10px high on the heads' count line (y 210-220, or 246-254 with Narrow columns), max channel difference 59: anti-aliasing, the same to the eye.

C12 VERIFIED at f14594c. `git diff 27bee4cc f14594cf` of `DESIGN.md` and `docs/chantier-web.md` read: least step on opening, column counts, three-line head,
card rows, clear-of-head placing ("may be a little off the centre"), dots and Legend are said. `batches-phone.png` at head shows two whole columns, three-line heads, folded Legend, `-` off.
One wording left imprecise: the older Widths sentence on the card's top row ("No step cuts the number, the state's icon or the chip") is not true of the chip on a narrow page (finding C).

C13 VERIFIED at f14594c by CI, not run here. `gh pr checks 765 --repo gsemet/chantier` (exit 0), `headRefOid f14594cf...`, `OPEN`, `MERGEABLE`:
`just check` ubuntu, windows 1/2, windows 2/2: pass; `just eval-dry-run` ubuntu and windows: pass; `just scenario (ubuntu-latest)`: pass.

Long gate, cited: `work/gates/gate-driver.log` first line `pass just scenario at f14594c`; its log `20261229-021942.log` first line
`gate CR-704 branch chantier/batch-38/cr-704-readable-narrow-batches-page-opened-at-t head f14594cfe6aecef8c675a35982b26a1812d51fbc`;
`chantier handoff CR-704`: `[x] long gate passed`.

## Findings (no claim failed)

A. Side columns can be completely empty on opening. Main surface: both side columns empty at 360x640, 360x740, 360x800 and 375x667, one at 320x640; cards show at 375x812 and taller.
`p_empty.py` (`empty.log`): at the plain centred scroll docs-portal would show CR-102 there (and invoice CR-24 except at 360x640). The new clear-of-head placing moves further down and
pushes them out. So the PR's "That rule for where the page rests is unchanged" is not accurate for this symptom. Possible follow-up: prefer the clear place that keeps cards in view.

B. "A little off the centre" can be large: 107px of a 413px view at 375x812 (main); on the dense surface 381px at 375x812 and up to 494px at 320x568, resting at the top of the
In progress band (`shift.log`, `shiftb.log`, `dense.log`). The view stays inside In progress and no card is under the head. Cards of columns out of view count in the placing too.

C. Priority chip: at windows of 761-800px, and about 1001-1040px with the sidebar, at steps 124 and 180 it wraps out of view; at 260 and 400 it sits after the state icon (`chip.log`,
`after-w780x800-step260.png`). The PR's Known gaps says it for 761-800px only.

Outside the CR: with one project the Batches address shows Home, on base and head (`one.log`).

## Images

All 18 PNG looked at (17 in `verifier/evidence/`, and `docs/chantier-web/batches-phone.png` at head), each opened as an image (a few from the identical original before copying):
each shows what `before-after.md` says; no username, no home folder (board paths show a made-up `/home/demo`); project names are made up.
The PR body carries no image yet.
