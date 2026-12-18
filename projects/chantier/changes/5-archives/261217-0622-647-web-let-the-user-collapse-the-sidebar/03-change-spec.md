# Change Specification: collapse Chantier Web's sidebar to icons

Short name: `web-sidebar`. Read at chantier `main` d0979f60.

## Goal

Chantier Web's left sidebar is always 248px wide. In a half-screen window it takes about a quarter
of the width, and the page beside it is squeezed (`intake/sidebar-triage.png`, taken on Triage).
The user wants a way to reduce it.

After this change:

- on a wide screen, a control collapses the sidebar to a thin strip of icons and expands it again.
  Every view stays one click away, and the page gets the width;
- the browser remembers the choice, the same for every project;
- on a narrower window, the menu moves to the bottom of the screen at 1000px instead of 760px.
  Nothing collapses by itself.

## Decisions (from `02-answers.md`, the user, Q1 to Q8 on 2026-12-15, Q9 and Q10 on 2026-12-16)

| # | Decision |
|---|---|
| Q1 | Collapsed, the sidebar is a thin strip of icons. The views stay one click away, each with its name as a tooltip. The project switcher and the sync state become small icons. |
| Q2 | The choice is remembered in the browser, the same for every project. |
| Q3 | No automatic collapse. The menu moves to the bottom of the screen (the existing narrow layout) at a wider threshold than 760px. The collapse control is for wide screens. The exact threshold comes from the narrow-screen audit CR. |
| Q4 | Grilled enough. Destination: the running batch. |
| Q5 | This CR waits for the audit's threshold; the menu's move (section 4) is not split off. |
| Q6 | At the new threshold the menu only moves. The pages keep their wide layout; their case is the audit's subject. |
| Q7 | Screenshots in light only: the board has no dark theme. This replaces "light and dark" in `01-intent.md`. |
| Q8 | The counts go in the tooltips, with a small mark on Notifications when its count is not zero. The data-age line is hidden, with "unreachable" kept as an icon whose tooltip is the line. The language button is kept as an icon. The control is at the top of the sidebar, by the project switcher. No keyboard shortcut: a button usable with the keyboard. |
| Q9 | The file panel and the title row's mode switch stay at 760px. `DESIGN.md`'s list of what the menu holds is corrected. |
| Q10 | Collapsed, "Chantier Board upgraded: reload the page" is kept as an icon, like "unreachable", with the text as its tooltip. "No data yet" stays hidden. |

**The threshold is 1000px.** The audit (CR-634 `web-audit`, merged 2026-12-15 as PR #664) recommends
it in `work/audit/report.md`, and `DESIGN.md`, "The menu", names `web-sidebar` as the CR that applies
it. At 1000px of window and below, the menu is at the bottom; from 1001px, it is the sidebar.

From `01-intent.md`: `DESIGN.md` is kept true, and the PR shows before and after screenshots.

## What changes

Paths are under `skills/chantier/scripts/cli/src/chantier/clients/web/` unless said otherwise. File
names say where the behaviour lives today; the split of the code is the Coder's. Read `DESIGN.md`
first.

### 1. The collapsed strip (1001px of window and more)

Files: `index.html`, `css/tokens.css`, `css/shell.css`, `css/sidebar.css`, `css/picker.css`,
`css/plansync.css`, `js/ui/sidebar.js`, `js/ui/picker.js`, `js/ui/plansync.js`, `js/ui/icons.js`,
`js/main.js`.

- **Width.** The first column of `.app` goes from `--side-width` (248px) to the strip's width, a
  new token of `css/tokens.css`, also in `DESIGN.md`'s token table (`test_board_design.py` compares
  the two). The main area takes the freed width, and the pages lay out by it through their existing
  container steps.
- **Views.** Each button of `#side-nav` shows its icon only, in the same order, with the same click
  and the same mark on the current view (`aria-current` stays). Its tooltip and accessible name are
  the view's name, with its count when it has one.
- **Notifications** also carries a small mark on its icon when its count is not zero, and none when
  it is zero. No other view has a mark.
- **Project switcher.** It shows the project's mark only (on "All projects", its overview mark),
  with the name as tooltip and accessible name. With several projects, a click opens today's menu,
  whole and readable: at least 260px wide, it extends over the main area and is not clipped by the
  strip. With one project it is not a button, as today.
- **Sync state.** The planning sync's pill becomes a small icon that keeps the state's colour and
  names the state in its tooltip and accessible name, as the phone bar's `dot` in
  `js/ui/plansync.js` already does. A click opens today's panel (300px wide), whole and unclipped,
  with **Sync now**. A project with no planning surface has no pill today, and has no icon.
- **The data line** (`#heard`) is hidden, "No data yet" (`foot.never`) included, but for two states,
  where an icon stands in its place with the whole line as tooltip and accessible name:
  - the Chantier Board is unreachable (`foot.unreachable`); the icon goes when the Board answers
    again;
  - the Chantier Board was upgraded, "Chantier Board upgraded: reload the page" (`foot.upgraded`);
    the icon stays as long as the line does today.

  One icon at a time: when both are true, the upgraded one, the order `heard` in `js/ui/sidebar.js`
  already follows.
- **The language button** shows its icon only. Its tooltip and accessible name are the word it
  shows today, and a click does what it does today.
- **The section words** (`#views-label`, `#sync-label`) are not shown. The `nav` keeps its
  accessible name.
- **New icons** (the control, unreachable, upgraded) go in `js/ui/icons.js` where it has none that
  fits.
- **Expanded** is today's sidebar, unchanged but for the control.

### 2. The control

- One real `<button>` at the top of the sidebar, by the project switcher, present expanded and
  collapsed. It is reached and pressed with the keyboard like any button. There is no shortcut.
- Its tooltip and accessible name say what a press does: collapse the sidebar, or expand it. The
  pattern to follow is the Batch page's CR column button (`js/ui/cr-column.js`). Focus stays on it
  after a press.
- It exists only where the sidebar does: not at 1000px of window and below.
- Its words, and any other new word, are in both `js/i18n/en.js` and `js/i18n/fr.js`.

### 3. The remembered choice

- It is kept through `pref` and `setPref` of `js/core/store.js`, under one key that names no
  project. No new module touches `localStorage` (`test_board_key_page.py` guards this).
- With nothing kept, the sidebar is expanded, as today.
- It holds through a reload, a change of view and a change of project, "All projects" included. The
  page opens in the kept state, with no visible jump from expanded to collapsed.
- If the browser refuses storage, the control still works for the life of the page.
- No window width changes the kept choice. At 1000px and below it has no effect; back on a wider
  window, the sidebar returns as the user left it.

### 4. The menu moves to the bottom at 1000px

At any width, exactly one of the sidebar and the bottom bar is visible. A custom property cannot be
used in a media query, so the value is written in each rule, and a test keeps them equal (section 7).

**Rules that follow the menu: `@media (max-width: 760px)` becomes `1000px`**

| File | What the rule does |
|---|---|
| `css/shell.css` | one grid column, `aside.side` hidden, `.phonebar` and `.bnav` shown, `.crumbs` hidden, the page's scroller (`.app`, `.main`) and the header's place |
| `css/sidebar.css` | the sidebar's own narrow rules |
| `css/crumbs.css` | `.crumbs` hidden: the phone bar takes its place |
| `css/plansync.css` | the phone's sync dot shown, its panel fixed |
| `css/dialog.css` | `.toast` raised above the bottom bar |
| `css/views/batch-views.css` | the nested rule that takes `--bar-height` off the height of the full-page view frame, on a narrow touch screen |

`css/shell.css`'s block also holds page layout: `.titlerow`'s padding, the `h1`'s phone size,
`.notice`'s margin and `.view`'s padding. Those stay at 760px (Q6), so the block is split in two.

**Rules that stay at 760px: page content**

- `css/components/card.css`, `css/components/column.css`, `css/views/batch-nav.css`,
  `css/views/editor.css`.
- `css/views/costs-receipt.css` and `css/views/costs-stamp.css`: "Copy as image" inlines them.
- `defaultTab` in `js/core/store.js` and `PHONE` in `js/ui/cr-column.js`: they choose what a page
  shows. Their comments, which call 760px the menu's step, are corrected.
- The file panel and its backdrop (`css/components.css`, `css/panel.css`) and the title row's mode
  switch (`css/views/batch.css`) (Q9). The comment in `batch.css` that calls 760px the menu's step is
  corrected.
- Every `@container page (...)` rule and `js/core/page-width.js`: untouched.

The comments that tie the page's scroller to 760px (`js/main.js`, `js/views/batch-touch.js`) say
1000px. The touch screen's own step, `(max-width: 1100px) and (pointer: coarse)`, does not change.

### 5. `DESIGN.md` and the docs

- `DESIGN.md` gains a rule for the strip, its control, its marks and the kept choice, and the new
  token. "The menu" states **1000px** as the value in force, without the sentences on the state
  before `web-sidebar`. Its list of what the menu holds and of its sheets matches section 4: "the
  panel covering the page" and "the title row's mode switch" leave it, stated as page content that
  stays at 760px (Q9), and so do `panel.css` and `picker.css` (which has no such rule). Every other sentence that ties the sidebar, the bars, the
  language button or the page's scroller to 760px, or calls the sidebar always 248px, is corrected:
  "The shell's height", "The language button", "Layout organisation", "The Batch views" (narrow
  touch screen), and any other the Coder finds.
- `docs/chantier-web.md` (repository root) says how to collapse the left bar, that the browser
  remembers it, and that the planning sync's pill is then an icon. Its passage on a 900px window
  with the sidebar beside the page is no longer true and is rewritten; "On a phone" stays true at
  the new threshold.

### 6. Screenshots

- Light only. The technique and the place of the pictures are those of
  `.agents/guidelines/screenshots.guidelines.md`, with `scripts/docs_screenshots.py` and its demo
  surface. The script has no collapsed state today: it gains one. The text of its `--hide-sidebar`
  option, which describes the menu at the bottom as still to come, is made true.
- The PR shows, before and after: Triage in a wide window, expanded and collapsed; Triage at 1000px
  and at 1001px; the phone (375px), unchanged.
- The pictures in `docs/chantier-web/` that show the sidebar are retaken, since it has a new control.

### 7. Tests

In `skills/chantier/scripts/cli/tests/`, few, parametrized, reading the shipped files at the head
under test, never a copy:

- the control is a real button, and its words exist in both languages;
- the choice goes through the store, under one key that names no project;
- every rule of section 4's table carries the number `DESIGN.md` states, so none can drift.
  `test_board_layout_steps.py::test_the_menu_threshold_is_written_and_above_760`, which pins "moves
  at **760px" today, is the natural home.

`test_board_pan_web.py` pins 760px for the view frame's rule: it follows to 1000px. Tests that pin
760px for page content (`defaultTab`, `crColumn`, `batch.css`'s mode switch) do not change.

## Out of scope

- An automatic collapse at any width (Q3).
- The choice of the threshold, and any change to a page's layout or to the container steps (CR-634).
- The Triage page's three zones: `web-triage-three-zones-grill-current-batch-next-batch`.
- A dark theme, and dark screenshots (Q7).
- A keyboard shortcut (Q8).
- The sidebar's width by drag, a fully hidden sidebar, a choice per project or kept on the server.
- The server, its API, the CLI's commands and `chantier live`. No card changes.

## Evidence

On the real Chantier Web served from the PR's head, on the demo surface with several projects:

1. Wide window, collapsed: each view opens in one click from the strip. Each icon, the project's
   mark, the sync icon and the language icon have a tooltip and an accessible name; the views with a
   count give it there.
2. Notifications has its mark with a count above zero, and none at zero.
3. With the Chantier Board stopped, the unreachable icon shows, with the line as its tooltip; it
   goes once the Board is back. With the page told that the Board was upgraded, the upgraded icon
   shows, with its line as tooltip. With neither, no icon and no data line shows.
4. Collapsed: the project menu and the sync panel open whole, over the main area, and work.
5. The main area is wider by the width the sidebar gave up, measured before and after.
6. The choice, collapsed then expanded, holds after a reload and after a change of project. With
   storage refused, the control still works until the page is closed.
7. The control works with the keyboard alone, and focus stays on it.
8. At 1001px the sidebar shows, with no bottom bar. At 1000px the bottom bar and the phone bar show,
   with no sidebar and no control, whatever the kept choice. At 1000px and 761px an open file still
   slides in from the right over the dimmed page, and the title row's mode switch keeps the small
   texts beside its pills; both change at 760px, as today.
9. At 1000px, 900px, 761px and 375px, the bottom bar hides no page content, toast or open file panel's
   content, and each page scrolls to its end.
10. Going to 1000px or less and back leaves the kept choice as it was.
11. `scripts/web_narrow_audit.py` finds no defect at 900px and 1000px (menu at the bottom), nor at
    1001px and 1400px, expanded and collapsed.
12. On a touch screen of 1000px or less, the Batch page's full-page view ends above the bottom bar.
13. English and French both show the new words.
14. At 375px nothing changed; at 1400px expanded, nothing but the control.
15. The screenshots of section 6 are in the PR, and the ask to merge states the threshold, 1000px,
    with the pages at 1000px and 1001px.

Gates: `just check` (the `check` jobs at the PR's head). The web client ships in the CLI package, so
the long gate, `just scenario`, applies, with the Windows run owed as the batch's mode asks
(`AGENTS.md`).

## Questions for the Chief of Staff

None.
