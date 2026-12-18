## Summary

Chantier Web's left sidebar is always 248px wide, which takes about a quarter of a half-screen window and squeezes the page beside it. This adds a control that collapses it to a thin strip of icons, remembered by the browser, and moves the menu to the bottom of the screen at 1000px instead of 760px.

## Deliverables

- A button at the top of the sidebar, by the project switcher, collapses it to a 60px strip and expands it again. It is a real button, used with the keyboard, and its name and tooltip say what a press does.
- Collapsed, each view is an icon with its name (and count) as tooltip; Notifications carries a small mark when its count is not zero. The project switcher, the planning sync state and the language button are icons too, with their menu and panel opening whole over the page. The data line is hidden, except "unreachable" and "Chantier Board upgraded: reload the page", which stay as icons with the line as tooltip.
- The choice is kept in the browser under one key, the same for every project, and has no effect at 1000px and below.
- The menu moves to the bottom at 1000px (it was 760px); the page content keeps its 760px steps. `DESIGN.md` and `docs/chantier-web.md` are updated, and the desktop pictures of `docs/chantier-web/` are retaken because the sidebar has a new control.
- Expanded, the sidebar's only visible change is the new control, which narrows the project picker from 219px to 179px; its subtitle truncates with an ellipsis and the project name stays whole.

Before (`f3b9b2b`) and after (`400cb34`), expanded:

![Triage before, f3b9b2b](https://github.com/user-attachments/assets/782d7b0e-928b-44f3-94ef-f05dd43a3368)
![Triage after, 400cb34](https://github.com/user-attachments/assets/09df40d7-102f-492a-8398-7c0b3bb0aded)

Collapsed, after (`400cb34`):

![Triage collapsed, 400cb34](https://github.com/user-attachments/assets/697effb1-e825-4473-8762-36bd170492bd)

At 1000px, before (`f3b9b2b`: sidebar beside the page) and after (`400cb34`: bottom menu):

![Triage at 1000px before, f3b9b2b](https://github.com/user-attachments/assets/bb20e85c-2f9d-42a8-b3bd-ff6691de359f)
![Triage at 1000px after, 400cb34](https://github.com/user-attachments/assets/db815bf5-fc0d-455d-bef4-476ddd382ef3)

Batch page after (`400cb34`), the PR column unchanged from `f3b9b2b`:

![Batch kanban after, 400cb34](https://github.com/user-attachments/assets/f0dc65b0-2d50-4f1f-acbe-64f5db1594dd)

## Blast radius

Grade: 1. Web client only (CSS, JS, docs and tests); a plain `git revert` restores the previous behaviour.

## Known gaps

- **UNVERIFIED:** the choice's behaviour when the browser refuses all of localStorage: the board does not boot in that case, before this change either, so the path cannot be shown.

<details>
<summary>Details</summary>

## Changes

Under `skills/chantier/scripts/cli/src/chantier/clients/web/`: a new `js/ui/sidebar-fold.js` and `js/fold-early.js` (the kept state applied before first paint), `css/shell.css`, `css/sidebar.css` (the fold rules are scoped to `.sidehead .fold`, so the PR column's own fold buttons keep their size), `css/plansync.css`, `css/crumbs.css`, `css/dialog.css`, `css/views/batch-views.css` and `css/views/batch.css`, the i18n files, the store key, and a new strip-width token. `scripts/docs_screenshots.py` gains `--collapse-sidebar`.

## Test plan

- [x] New or changed tests (they fail on the previous code): `test_board_sidebar_fold.py`, `test_board_layout_steps.py`, `test_board_pan_web.py`
- [x] Local gates at `400cb34`: `just check-changed origin/main`: 460 passed; the long gate `scenario` passed on Windows
- [x] Evidence: before at `f3b9b2b`, after at `400cb34`
- [x] Review: approved at `400cb34` (the last round's diff; earlier rounds carried from `d773d5f`)
- [x] Verified at `400cb34`
- [x] CI green at `400cb34`: all 8 jobs

</details>

