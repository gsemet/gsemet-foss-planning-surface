# Change Specification: collapse the web board's sidebar to icons

Short name: `web-sidebar`. Read at chantier `main` 4933875a (v0.18.0).

## Goal

The web board's left sidebar is always 248px wide. In a half-screen window it takes about a
quarter of the width, and the Triage columns beside it are squeezed until card titles are cut
(`intake/sidebar-triage.png`). The user wants a way to reduce it.

After this change:

- on a wide screen, a control collapses the sidebar to a thin strip of icons and expands it
  again. Every view stays one click away, and the page gets the width;
- the browser remembers the choice, the same for every project;
- on a narrower window, the menu moves to the bottom of the screen earlier than today's 760px.
  Nothing collapses by itself.

## Decisions (from `02-answers.md`, the user, 2026-12-15)

| # | Decision |
|---|---|
| Q1 | Collapsed, the sidebar is a thin strip of icons. The views stay one click away, each with its name as a tooltip. The project switcher and the sync state become small icons. |
| Q2 | The choice is remembered in the browser, the same for every project. |
| Q3 | No automatic collapse. The menu moves to the bottom of the screen (the existing narrow layout, `max-width: 760px` in `css/shell.css` and `css/sidebar.css`) at a wider threshold, so it triggers earlier. The collapse control is for wide screens. The exact threshold comes from the narrow-screen audit CR. |
| Q4 | Grilled enough; destination: the running batch. |

From `01-intent.md`: the web client's `DESIGN.md` is kept true, and the PR shows before and after
screenshots, light and dark (see question 3).

## What changes

Paths are under `skills/chantier/scripts/cli/src/chantier/clients/web/` unless said otherwise.
File names say where the behaviour lives today; the split of the code is the Coder's.

### 1. The collapsed strip (wide screens)

Files: `index.html`, `css/shell.css`, `css/sidebar.css`, `css/picker.css`, `css/writer.css`,
`css/tokens.css`, `js/ui/sidebar.js`, `js/ui/picker.js`, `js/ui/writer.js`, `js/ui/icons.js`,
`js/main.js`.

- **Width.** The first column of `.app` goes from `--side-width` (248px) to a thin strip, a new
  token of `css/tokens.css`, also listed in `DESIGN.md`'s token table
  (`tests/test_board_design.py` compares the two). The main area takes the freed width.
- **Views.** Each button of `#side-nav` shows its icon only, at the same place in the order,
  with the same click and the same mark on the current view (`aria-current` stays). Its name is
  its tooltip and its accessible name.
- **Project switcher.** It shows the project's mark only, with the project's name as tooltip and
  accessible name. With several projects, a click opens today's menu, whole and readable: the
  menu is 260px wide, so it extends over the main area and is never clipped by the strip. With
  one project it stays an image with a name, not a button, as today.
- **Sync state.** The writer's pill becomes a small icon that keeps the state's colour and names
  the state in its tooltip and accessible name. The phone bar's `dot` in `js/ui/writer.js`
  already does this. A click opens today's panel, 300px wide, whole and unclipped, with
  **Sync now**. On a project with no planning surface there is no pill today, and there is no
  icon.
- **The section words** (`#views-label`, `#sync-label`) are not shown. The `nav` keeps its
  accessible name.
- **Expanded** is today's sidebar, unchanged but for the control.

### 2. The control

- One real `<button>` in the sidebar, present expanded and collapsed, reachable and usable with
  the keyboard like any button. Its tooltip and accessible name say what a press does: collapse
  the sidebar, or expand it. The pattern to follow is the Batch page's CR column button
  (`js/ui/cr-column.js`). Focus stays on it after a press.
- It exists only where the sidebar does: not in the narrow layout.
- Its words, and any other new word, are in both `js/i18n/en.js` and `js/i18n/fr.js`.

### 3. The remembered choice

- It is kept through `pref` and `setPref` of `js/core/store.js`, under one key that names no
  project. No other module touches `localStorage` (a test guards this).
- With nothing kept, the sidebar is expanded, as today.
- It holds through a reload, a change of view and a change of project. The page opens in the kept
  state, with no visible jump from expanded to collapsed.
- If the browser refuses storage, the control still works for the life of the page.
- No window width changes the kept choice. In the narrow layout it has no effect; back on a wide
  window, the sidebar returns as the user left it.

### 4. The menu moves to the bottom earlier

- The width at which the sidebar gives way to the bottom bar and the phone bar rises from 760px to
  the threshold given by the CR `web-audit-every-page-on-a-narrow-screen-and-find-a-layout`
  (questions 1 and 2). At any width, exactly one of the sidebar and the bottom bar is visible.
- Every rule that follows the menu's place moves with it, at the same value. At `main` they are:

| File | Rule at 760px |
|---|---|
| `css/shell.css` | one grid column, the sidebar hidden, `.phonebar` and `.bnav` shown, the page's scroller |
| `css/sidebar.css` | `aside.side` hidden |
| `css/crumbs.css` | `.crumbs` hidden (the phone bar takes its place) |
| `css/writer.css` | the phone dot shown and its panel fixed |
| `css/dialog.css` | `.toast` raised above the bottom bar |
| `css/views/postit.css` | `.selbar` fixed above the bottom bar |

- `css/views/batch-views.css` subtracts `--bar-height` from the height of the full-page view
  frame inside a 760px rule: where the bottom bar shows, that frame must still end above it.
- A custom property cannot be used in a media query, so the value is written in each rule. The
  token `--phone-max: 760px` (used by no sheet today), the comments and `DESIGN.md` must state what
  is true after the change.
- The other 760px rules lay out page content (cards, columns, tables, panels), with `defaultTab` in
  `js/core/store.js` and `PHONE` in `js/ui/cr-column.js`. `css/shell.css` mixes both kinds: its
  block also sets the phone's title size and paddings. Question 2 decides whether these move.

### 5. `DESIGN.md` and the docs

- `DESIGN.md`: a rule for the collapsed strip, its control and the kept choice; the new token; and
  each sentence that ties the sidebar, the bottom bar, the phone bar or the language button to
  760px.
- `docs/web-board.md` (repository root): "The views" says how to collapse the left bar and that
  the browser remembers it; "The surface's writer" says the pill becomes an icon there; the
  sentences on the phone's bottom bar stay true at the new threshold.

### 6. Screenshots

- The technique and the place of the pictures are those of
  `.agents/guidelines/screenshots.guidelines.md`, with `scripts/docs_screenshots.py` and its demo
  surface. The script has two sizes today (1400x860 and 375x812) and no collapsed state: it gains
  what the pictures below need.
- The PR shows, before and after: Triage on a wide window, expanded and collapsed; Triage in a
  window between 760px and the new threshold; the phone, unchanged.

### 7. Tests

In `skills/chantier/scripts/cli/tests/`, few, parametrized, reading the shipped files at the head
under test, never a copy:

- the control's words exist in both languages, and the control is a real button;
- the choice goes through the store under one key;
- the rules of section 4 all carry the same threshold, so none can drift from the others.

Tests that state 760px for the menu (`test_board_phone.py`, and any other that turns red for it)
follow the new value. Those that state it for page content change only if question 2 says so.

## Out of scope

- An automatic collapse at any width (Q3).
- The choice of the threshold, and the fixes to each page on a narrow screen: the audit CR.
- The Triage page's three zones: `web-triage-three-zones-grill-current-batch-next-batch`.
- A dark theme.
- The sidebar's width by drag, a hidden sidebar, a choice per project or kept on the server.
- The server, its API, the CLI's commands and `chantier live`. No card changes.

## Evidence

On the real board served from the PR's head, on the demo surface with several projects:

1. Wide window, collapsed: each view opens in one click from the strip. Each icon, the project
   mark and the sync icon have a tooltip and an accessible name.
2. Collapsed: the project menu and the sync panel open whole, over the main area, and work.
3. The main area is wider by the width the sidebar gave up; measured before and after.
4. The choice, collapsed then expanded, holds after a reload and after a change of project. With
   storage refused, the control still works until the page is closed.
5. The control works with the keyboard alone, and focus stays on it.
6. One pixel above the threshold the sidebar shows, with no bottom bar; at the threshold the bottom
   bar and the phone bar show, with no sidebar and no control, whatever the kept choice. At both
   widths and at 375px, no page content, toast or selection bar is hidden by the bottom bar.
7. Going below the threshold and back leaves the kept choice as it was.
8. English and French both show the new words.
9. The screenshots of section 6 are in the PR.

Gates: `just check` (the `check` jobs at the PR's head). The web client ships in the CLI package,
so the long gate, `just scenario`, applies; the batch is a stack, so its Windows run is owed by the
CR on top.

## Questions for the Chief of Staff

1. **The threshold, and the order with the audit.** Q3 takes the threshold from the audit CR,
   which is still in the inbox, not grilled and not run. Section 4 cannot be built without the
   value. Does this CR wait for the audit, or is section 4 split off, so that the collapse ships
   first and the threshold follows the audit? Proposed: split.
2. **What moves at the new threshold.** Q3 names the menu and two files. Between 760px and the new
   value, do the pages keep their wide layout above the bottom bar, or do they also take their
   phone layout (about 20 sheets and two scripts)? Proposed: the menu only; the pages are the
   audit's subject.
3. **Dark screenshots.** The intent asks for light and dark, but the board has no dark theme
   (`index.html` sets `color-scheme: light`). Is light only accepted?
4. **What the strip does with the rest of the sidebar.** The answers do not name three things:
   - the counts beside Notifications, Triage, Batch, PRs and Costs. Proposed: in the tooltip, plus
     a small mark on Notifications when its count is not zero;
   - the line that gives the data's age or says the board is unreachable. Proposed: hidden, but
     unreachable stays visible as an icon with the line as its tooltip;
   - the language button. Proposed: kept, as its icon.
5. **Where the control sits.** Proposed: at the top of the sidebar, by the project switcher.
6. **A keyboard shortcut.** The request left keyboard access to the grill, and no answer covers it.
   This specification asks only for a button usable with the keyboard. Is a shortcut wanted?
   Proposed: no.
