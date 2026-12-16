# Answers

- Q1 (window when the defect was seen): the user does not remember; the Coder reproduces it itself, with test PRs including drafts, at several widths, and fixes what it sees. The live board had no batch with PRs to review or drafts when grilled (batch-15 of markdown-okf-schema-studio: 0 to review; batch-36 empty), so no reproduction was made by the Griller.
- Q2 (cap): always, at every width, on every page showing the block; inner scroll.
- Q3 (scope of zoom, pan and compact cards): the Batch kanban only, not the PR block.
- Q4: the kanban already has pan buttons (`ui/pan.js`); zoom and the compact-cards toggle are to add; pan to be checked as the Timeline's.
- Q5: zoom and compact mode are remembered per browser.
- Destination: running batch (batch-36), factory mode, per the Chief of Staff.
- Overlap to name: CR-634 (narrow-screen audit) touches `css/views/batch-prpanel.css`, `batch-views.css`; this CR touches `batch-prpanel.css`, `batch-prs.css`, `batch-prs.js`, `batch-kanban.js`, `ui/pan.js`; also other web Grillers' CRs (sidebar, Triage zones, timeline of old batches).
Destination: running batch (batch-36)
- Spec questions 1-5, answered by the user (2026-12-15), each the reading the specification recommends: (1) cap of 40 % of the window's height above or below a view; beside a view on a wide page, the view's height on the Kanban, Timeline and Gantt and the window's height on the Graph and Time cards; (2) the "Open PRs" lists of Home and the overview get the same cap, the PRs page is unchanged; (3) the zoom scales the whole card, text included, 50 % to 150 %; (4) a two-finger pinch zooms the kanban on a touch screen, as on the Timeline, and the tested rule that leaves the pinch to the browser on that tab is updated; (5) a very small card adds only the state icon to the CR number and the first letters of the title.
