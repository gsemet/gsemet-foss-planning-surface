## Summary

Chantier Web's left sidebar is always 248px wide, which takes about a quarter of a half-screen window and squeezes the page beside it. This adds a control that collapses it to a thin strip of icons, remembered by the browser, and moves the menu to the bottom of the screen at 1000px instead of 760px.

## Deliverables

- A button at the top of the sidebar, by the project switcher, collapses it to a strip and expands it again. It is a real button, used with the keyboard, and its name and tooltip say what a press does.
- Collapsed, each view is an icon with its name (and count) as tooltip; Notifications carries a small mark when its count is not zero. The project switcher, the planning sync state and the language button are icons too, with their menu and panel opening whole over the page. The data line is hidden, except "unreachable" and "Chantier Board upgraded: reload the page", which stay as icons with the line as tooltip.
- The choice is kept in the browser under one key, the same for every project, and has no effect at 1000px and below.
- The menu moves to the bottom at 1000px; the page content keeps its 760px steps. `DESIGN.md` and `docs/chantier-web.md` are updated, and the desktop pictures of `docs/chantier-web/` are retaken because the sidebar has a new control.
- Before and after screenshots: attached below once taken at the pushed head. **UNVERIFIED:** not attached yet.

## Blast radius

Grade: 1. Web client only (CSS, JS, docs and tests); a plain `git revert` restores the previous behaviour.

## Known gaps

- The before and after screenshots are not attached yet.

<details>
<summary>Details</summary>

## Changes

Under `skills/chantier/scripts/cli/src/chantier/clients/web/`: a new `js/ui/sidebar-fold.js` and `js/fold-early.js` (the kept state applied before first paint), `css/shell.css`, `css/sidebar.css`, `css/plansync.css`, `css/crumbs.css`, `css/dialog.css`, `css/views/batch-views.css` and `css/views/batch.css`, the i18n files, the store key, and a new strip-width token. `scripts/docs_screenshots.py` gains `--collapse-sidebar`.

## Test plan

- [ ] New or changed tests (they fail on the previous code): `test_board_sidebar_fold.py`, `test_board_layout_steps.py`, `test_board_pan_web.py`
- [x] Local gates at `70d6cb0`: `just check-changed origin/main`: 459 passed
- [ ] Evidence: before at `<sha7>`, after at `<sha7>`
- [ ] Review: approved at `d773d5f` (rounds 2 and 3 approved on the uncommitted diff, committed as `9d26923`, rebased as `70d6cb0`)
- [ ] Verified at `<sha7>`

</details>
