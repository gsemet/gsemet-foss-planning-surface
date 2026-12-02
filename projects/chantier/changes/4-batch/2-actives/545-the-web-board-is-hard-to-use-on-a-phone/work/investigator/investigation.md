# CR-545 investigation: the web board on a phone

Everything below was read at the worktree's head (base CR-540) and, where marked "probed", run on the
demo (`docs/demo/`) at 375 x 812 (touch, mobile) and 1400 x 860, through `scripts/docs_screenshots.py`'s
own functions (`make_surface`, `start_board`, `fix_board_*`, `goto`, `stop`), imported not copied. The probe
scripts are in `work/scratch/` (`probe.py` .. `probe5.py`), not in the worktree. All web paths below are
under `skills/chantier/scripts/cli/src/chantier/clients/web/`; tests under `skills/chantier/scripts/cli/tests/`
(not a top-level `tests/`: the spec's `tests/test_board_*.py` means these).

## 1. The root fix: `js/core/paint.js` (one file)

Probed (Triage, phone): scroll `.main` 250, swipe `.tri` to scrollLeft 289, click the P1 head. After: `.main`
250 (kept: it is the ancestor of `#view`, never replaced), `.tri` scrollLeft 0 (LOST: the jump to the left),
`.tri` height 1321 -> 912. `.column-body` never scrolls today (its height is its content, see 4), so it is not
lost yet, but it will be once Triage is height-bound, and it is a new element after `setHtml` (starts at 0).
Batch view (phone, default tab): the only horizontal scroller is `.board`; the graph tab has `.gscroll`
(scrollWidth 1182 / client 383); the Gantt tab's `.gscroll` has `data-scroll="gantt"`. `.board` and the graph's
`.gscroll` carry none: lost at each repaint. The batch view repainted 0 times in 30 s idle: the "regular"
jumps come from live data events (`refresh.js` `update` on each `project` event), not from a timer.
The headless run cannot show a `.main` scrollTop loss; the owner's top jump on a real phone is then most
likely the browser clamping `.main` when the content shrinks or the toolbar resizes (see 2), which the fix of
2 and the stable height of 4 remove; the Driver says so in the PR, with what it measured.

Smallest change: `scrollsOf(root)` / `restore()` replaced by a generic pass.
- Capture: the root, its scrolling ancestors (walk `parentElement`; any with scrollTop/scrollLeft > 0, `.main`
  first), and every descendant of `root` with scrollTop or scrollLeft > 0 (`$$('*', root).filter(...)`; only the
  non-zero ones are kept, so the cost is one query per paint that really draws).
- Identity of a descendant, the same means as focus: its own `data-key`, else the nearest `data-key` ancestor's
  key plus its tag and index among that ancestor's descendants of the same tag/class (its place). Ancestors and the
  root are restored by reference (they are not replaced).
- Restore after `setHtml` + `applyVars`: set scrollLeft/scrollTop on each found element (ancestors, inner scrollers
  deepest-last). Keep the `data-scroll` branch or remove it (3 users: `journal/journal.js`, `panel/panel.js`,
  `views/batch-gantt.js`): with the generic pass it becomes redundant; removing it leaves DESIGN.md true more simply,
  but a keyed scroller (`data-key`) must exist on each (journal `ul`, panel `tree`/`doc`, gantt `gscroll`) or the
  fallback by place applies. Smallest and safest: keep `data-scroll` as a name that wins, add the generic pass.
- Risks: (a) `.tri` has `scroll-snap-type: x mandatory`: a programmatic scrollLeft snaps to the nearest column,
  fine since the saved value was a snap point; (b) restoring a larger scrollTop than the new content allows is
  clamped by the browser: expected; (c) a keyed scroller whose key changes (e.g. `tri-last` halves) is not matched
  and starts at 0: acceptable, say it; (d) `paint()` is also used for the shell pieces (`#crumbs`, `#head`...),
  all small, no scroller; (e) `main.js`'s `draw` still sets `.main.scrollTop = 0` on a view or project change: the
  order is draw -> reset -> paint, keep it; (f) `forget()` on a view change must also drop what was captured
  (nothing is stored across paints, so nothing to do).

## 2. Notifications, PR, Dashboard (shell)

Probed: in the demo, Notifications and PRs do not overflow at 375 x 812 (`.main` scrollHeight 812 = client), the
Dashboard overflows (1631) and scrolls to its end. So "cannot scroll" is not reproducible headless with demo data.
Facts found, which fit the owner's three symptoms:
- `css/shell.css` `.app { height: 100vh }` and `html, body { overflow: hidden }` (`css/base.css`). On a phone `vh`
  is the large viewport (browser toolbar hidden). With the toolbar shown, the bottom of `.main` (and so of its last
  item) is `toolbar height` px below what is visible, and a page that fits in 100vh has nothing to scroll while its
  last cards sit under the toolbar: "I cannot scroll" (Notifications, PR: short lists) and "I can scroll but not go
  to the bottom" (Dashboard: long). Headless Chromium has no dynamic toolbar, so `100vh` = the window and this
  cannot be shown by a screenshot; it is shown by reading the computed height of `.app` against
  `window.visualViewport.height` (equal in headless) and by the CSS test below. Say so in the PR.
- `.main { padding-bottom: var(--bar-height) }` (62px) on a phone, but the fixed `.bnav` is 73px tall measured on
  every page (buttons 56 + padding 6 + 10 + a 1px horizontal scrollbar; it scrolls sideways: scrollWidth 555 >
  375). So 11px of the last item's area is under the bar, absorbed only by `.view`'s 12px bottom padding (the last
  item ends 1px above the bar in the probe, nothing to spare).
Smallest change, shared shell only (no page rule): replace the `vh` height by a unit that follows the visible
viewport: `.app { height: 100dvh }` (or `html, body, .app { height: 100% }`, whose containing block is the small
viewport and needs no new unit); and give the bar's height one source of truth: make `.bnav` take the room in
the flow (phone: `body` a flex column, `.app` `flex: 1; min-height: 0`, `.bnav` `position: static`, and drop
`.main`'s `padding-bottom`), which removes the 62 vs 73 mismatch for any bar height; the alternative is raising
`--bar-height` to the bar's real height (DESIGN.md token table row + `tokens.css`, the design test checks both).
`.bnav` also has `z-index: 6` and other fixed layers (`components.css` 132/154, `dialog.css`, `postit.css`
selection bar at 130, `writer.css` 182) which may assume `bottom: 0` of the viewport: check the selection bar
(Triage's `.selbar`) and the writer popover still sit above the bar. `dvh` is not a token and not a length of
the token rules (`vh` is already written literally in shell.css; the design test must still pass: read
`tests/test_board_design.py` for the literal-value rule before choosing).
Test: shipped `shell.css` has no `100vh` on `.app` (the spec's "shell's height unit").

## 3. Home tiles

`js/views/home.js`: delete `writtenTile`, its entry in `TILES` (five -> four) and the `countOf` import (only user in
that file). Keys to remove from `js/i18n/en-write.js` and `fr-write.js`: `home.written`, `home.written_sub`,
`home.written_none` (lines 88-90 of each; no other user: searched `home.written`, `writtenTile`, `TILES`
across `.js`, `.py`, `.md`). `css/views/home.css`: at 760px or less `.home .tiles` is `1fr 1fr`; make it
`repeat(4, 1fr)` on phone with the tile's own content tightened (a `kpi` is the shared component of
`js/ui/parts.js` and `css/components/*`: the page sheet may only place it; if a 375px tile (about 84px wide)
cannot hold label + figure + sub-line, the sub-line is hidden or shortened by wording, in both languages, as the
spec allows; the sub-line texts are `home.review_go/none`, `home.waiting_sub`, `home.grill_sub`, `home.next_sub`).
Check also `docs/` and the demo screenshots (`docs/web-board/home-*.png`) mention five tiles; regenerating
screenshots is not owed unless a doc text says "five".

## 4. Triage

Probed (phone): `.main` scrollHeight 1674; `#view` 1497; `.tri` 1321; every `.column-body`'s scrollHeight equals
its clientHeight (nothing scrolls inside a column), and `.column-head` is `position: static`. Cause:
`.view { flex: 1 0 auto }` has a content-sized height, so `.triage { height: 100% }` and `.tri { flex: 1; min-height:
0 }` give nothing to bound them. Desktop (1400 x 860, probed) is the same: `.tri` 1273 > the window, `.main`
scrolls 1491, the last column's halves do not scroll in themselves. So the "existing desktop rule" of
`.tri > .column[data-key="tri-last"] ... { flex: 1 1 0; overflow-y: auto }` is already dead at desktop too; a fix that
bounds Triage's height serves both widths (the spec allows: "where one rule serves both widths it serves both").
Smallest change (phone block of `css/views/triage.css` and the shell):
- Bound Triage to the visible height: the `.view` that holds a `.triage` must stop growing past `.main`: with CSS
  only, `.view:has(> .triage) { flex: 1 1 0; min-height: 0; display: flex; flex-direction: column }` in
  `css/shell.css`'s phone block (`:has` is in every current phone browser; the other views keep `flex: 1 0 auto`)
  and `.triage { height: auto; flex: 1 }`. Without `:has`, the alternative is `js/views/triage.js` rendering a class on
  `#view` (the shell is not painted by the view: no). `.head` sticky (z-index 5) and `.titlerow` stay above;
  `.main` then no longer scrolls on Triage (its content is exactly its height), the columns do.
- Column heads sticky in `css/components/column.css` (the component's sheet, as the spec asks, and as the design
  rule requires): `.column-head { position: sticky; top: 0; background: var(--col-fill); z-index: 1 }` for the
  Backlog lane heads inside `.column-body` (each lane's own head; its scroller is the `.column-body`, so `top: 0`
  is the body's top) and, for a column's own head, the head sits outside the scrolling `.column-body` already
  (the column is flex column, the body scrolls): it needs no sticky, only the bound height. So the sticky is
  really for the lane heads (P1..P4, Running batch/Next batch inside `tri-last`) over their post-its, and the
  `column-lane`'s own sticky must not leave its lane (sticky acts within the lane's box: good).
  Note `.column-body` has `margin: calc(-1 * var(--space-2)) calc(-1 * var(--space-3))` and a padding: a sticky
  head with `top: 0` sticks at the padding edge: give it a background and, if a gap shows, `top:
  calc(-1 * var(--space-2))`.
- The last column on a phone: `tri-last`'s two lanes need `flex: 1 1 0; min-height: 0` (the rule is already in
  `triage.css`) and `.column-lane` is `flex: none` in `column.css`: the rule that wins for `tri-last` is the more
  specific `triage.css` one; check that the inner `.column-body { overflow-y: auto }` rule applies on phone (it
  does: it is not in a media query).
- The fold keeps the place: through 1 (the `.tri` scrollLeft was the lost one) plus the bounded height: no `.main`
  shrink on a fold. Check the swiped column's own `.column-body` scrollTop (restored by 1, identified by the
  column's `data-key`: `column()` gives `data-key` through `ui/column.js`? verify, the focus identity uses
  `data-key` and a column without one falls back to its place among siblings: acceptable).
- Risks: the selection bar (`selectionBar`, `postit.css:130` fixed at the viewport's bottom) and the bar's height
  (2); `scroll-snap` columns 86% wide; a drag (`js/triage/drag.js`) auto-scroll uses `.main`? grep before the
  change; HTML5 drag on a phone is not the owner's flow.

## 5. History

`js/views/history.js`: add the switch to `head()` (two `periodChip`-shaped buttons, `data-hv="chrono|state"`,
`aria-pressed`), `body()` choose `dayBlock` list or a new `stateBlocks(page, state)`: four groups in order
`merged`, `opened`, `dropped`, `releases` over the same `page.days[].items` flattened and grouped (each group
`<section class="hday">` with the h3 and the count `t(COUNT_WORDS[kind])`; reuse `event()` unchanged; rows
time-ordered within a group: the days come in the order the server sends, keep it and sort by `e.at`
descending/ascending to match the Chronological order: read `history-feed.js`/`model/history.js` for the order).
Preference: `pref('historyView')` read in `render`, written by `setPref` in a delegated click that also
`update({ historyViewTick })` (or any store key) so the page redraws: a pref write alone does not notify the
store (`store.js` `pref/setPref` are plain localStorage), so the click must `update(...)` something; the
fold does the same (`update({ triageFolded })`). Decide: the cleanest is a store field `historyView` initialised
from `pref`, like `triageFolded` (`foldedOf` reads state then pref); any value but `state` reads as `chronological`.
Words: `history.releases` ALREADY exists ('Releases' in both languages, used by the filter chips and the count
figure), so no new key for the fourth group; the other three group words, if they use the state-chip words
(`history.kind.merged` 'merged', `history.kind.opened` 'PR opened', `history.kind.dropped` 'dropped'), differ from
the owner's "mergée, à revoir, clos" (to review, closed): see Questions. New keys: the switch's label, the two
buttons' words (both languages; the keys list is test-checked sorted-equal between `en-history.js` and
`fr-history.js`).
Phone layout (`css/views/history.css`, a `@media (max-width: 760px)` block): measured 968px of `#view` at 375 wide with
the demo. Candidates: `.hkpis` 5 figures in one row or 3+2 compact (today `1fr 1fr`; the figures are the `kpi`
component, shown through the shared sheet), `.hrow` from three stacked lines to a two-line grid (time + chip + CR
on line 1, title + facts line 2) with the row's title on one line (existing rule), the head's chips and buttons on one
line (`.hhead` wrap gap), the filters' chips on one scrolling line (`overflow-x: auto`, no wrap). The before/after
number to record: `#view` height and `.main` scrollHeight at 375 x 812 on the demo's `week`/`day` period.
Note the page's repaint also restores scrolls through 1.

## 6. Tests and DESIGN.md

- Existing: `tests/test_board_history_client.py` (words same keys in both languages, `used <= keys` check: new
  `t()` keys are caught), `tests/test_board_design.py` (tokens table vs `tokens.css`; rules). Read
  `test_board_design.py` first for what it parses from CSS (a new `position: sticky`, `:has`, `dvh`, `repeat(4,
  1fr)` and a literal `0`/`calc()` all must pass its literal-value rule).
- The area-6 parametrized client-files test goes into one existing file (history client's or the design one), reading
  the shipped files: `paint.js` (covers `.main`/ancestors and unkeyed scrollers: assert the generic capture, e.g.
  `parentElement`/`scrollTop` pass and no dependency on `data-scroll`), `shell.css` (no `100vh`), `home.js` (no
  `writtenTile`, `TILES` has four), `column.css` (`position: sticky`), `history.js` (switch buttons, four kinds in
  order, pref key `historyView`), both i18n files (no `home.written*`, new keys equal).
  "Red before, green after" holds for each by construction.
- DESIGN.md sections to touch: "Rules" (a redraw keeps every scroll; the shell's height/scroll rule), "The last
  column of Triage", "Triage: folded rows and the writes count", "History". Token table only if a token is added
  (`--bar-height` change or a new size).

## 7. Risks across the change

- Values derived from what moves: `--bar-height` (62) is read by `css/shell.css` (`.main` padding-bottom), possibly
  `postit.css`/`writer.css`/`components.css`/`dialog.css` bottom offsets: search `bar-height` before changing it
  (I did not run that search on `postit.css`, `writer.css`, `components.css`, `dialog.css`: the Driver does).
  `100vh` also appears once, `shell.css:5` (searched `100vh|100dvh|100svh` across `css/`: dialog's `100vw` is not
  concerned).
- `:has()` and `dvh`: any other browser than a current phone one is not a target; AGENTS.md "no fallback" says do
  not write a second rule for an old browser.
- Packaging of tests: the eval kit (`just eval-dry-run`) is owed (change under `src/`).

## Questions only the user can answer

- History's group names: the page's state-chip words are "merged", "PR opened", "dropped" (`history.kind.*`); the
  owner said "mergée, à revoir, clos". The spec says use the chips' words. Keep them (my reading), or word the
  groups "to review" / "closed"? Low stakes, the Driver can follow the spec and the owner can ask a rename later.
- Whether the bounded Triage height may also apply at desktop (it is the only way the "existing desktop rule" can
  ever work; the spec says desktop unchanged "except where one rule serves both"). My reading: yes, serve both, since a
  phone-only `:has` rule would leave desktop as today. Not a question for the owner unless the Chief of Staff wants
  desktop strictly untouched.
- Cannot be shown without the owner or a real phone: the dynamic-toolbar effect of `100vh` (2).

## Evidence plan

Kind: a UI behaviour and layout change on a web client, plus CSS/JS tests.
- Harness: `scripts/docs_screenshots.py`'s own functions imported (the board on `docs/demo/`, fixed clock, mobile
  context 375 x 812 with touch), a `work/scratch/` script like `probe.py`..`probe5.py` that the Driver reruns before
  and after (the Driver reuses mine or rewrites them). `uv run --script`, Playwright >= 1.49; the first run needs
  `python -m playwright install chromium` (the harness does it; my run downloaded chromium-1255 for the pinned
  playwright, a download of the browser only, outside the repository).
- Before/after numbers (printed, pasted into the PR): `.main`/`#view`/`.tri` heights; for each of Notifications, PRs,
  Dashboard: `.app` computed height, `.bnav` height, `.main` padding-bottom, the last item's bottom against the bar's
  top after scrolling to the end; Triage: `.main`, `.tri`, swiped `.tri` scrollLeft and each `.column-body` scrollTop
  before and after a P1 fold click (equal), `position` of the lane heads; Batch: `.board`/`.gscroll` scrollLeft
  before and after a forced redraw (a data event: change the demo file or call the store's `update` through the
  page; the harness can edit the demo copy's project file and wait for the `project` event); History: `#view` height
  before/after, the switch click, the four groups, `localStorage['chantier.historyView']` after a reload.
- Screenshots (phone, from that run, the demo only: no user name, home folder, address or key; the harness already
  rewrites the path/origin): Home (four tiles on one row), Triage (sticky heads, the two halves), History (both
  views), Dashboard bottom, captioned with the head SHA (seven characters) in the PR's Deliverables. The scroll to
  the end by touch: Playwright has no touch-scroll API on the page; use a CDP `Input.synthesizeScrollGesture`
  (touch) or set `scrollTop`, and say which was used.
- Tests: the area-6 parametrized tests red before, green after; `tests/test_board_design.py`; `just check`,
  `just eval-dry-run`.
- What cannot be shown: the real mobile browser's dynamic toolbar (100vh versus visible height) and the owner's
  live data (many notifications/PRs); a headless run shows the computed heights and the CSS, not a toolbar. The
  PR's Known gaps names it.
