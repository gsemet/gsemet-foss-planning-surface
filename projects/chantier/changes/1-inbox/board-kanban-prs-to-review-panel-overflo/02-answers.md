# Answers

- Q1 (window when the defect was seen): the user does not remember; the Coder reproduces it itself, with test PRs including drafts, at several widths, and fixes what it sees. The live board had no batch with PRs to review or drafts when grilled (batch-15 of markdown-okf-schema-studio: 0 to review; batch-36 empty), so no reproduction was made by the Griller.
- Q2 (cap): always, at every width, on every page showing the block; inner scroll.
- Q3 (scope of zoom, pan and compact cards): the Batch kanban only, not the PR block.
- Q4: the kanban already has pan buttons (`ui/pan.js`); zoom and the compact-cards toggle are to add; pan to be checked as the Timeline's.
- Q5: zoom and compact mode are remembered per browser.
- Destination: running batch (batch-36), factory mode, per the Chief of Staff.
- Overlap to name: CR-634 (narrow-screen audit) touches `css/views/batch-prpanel.css`, `batch-views.css`; this CR touches `batch-prpanel.css`, `batch-prs.css`, `batch-prs.js`, `batch-kanban.js`, `ui/pan.js`; also other web Grillers' CRs (sidebar, Triage zones, timeline of old batches).
Destination: running batch (batch-36)
