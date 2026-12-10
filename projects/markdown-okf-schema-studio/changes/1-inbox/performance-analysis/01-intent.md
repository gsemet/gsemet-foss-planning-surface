# Performance analysis of the application on very complex documents

Type: perf (analysis) · Filed 2026-12-10, grilled with the owner the same day.

## Today

Two paths have a measured maximum (`comment-selection` and `comment-create`, on the 464-line issue 547
document). Nothing else is measured in a way the owner can rank: opening, reading and editing very
complex documents, CPU while typing, memory over a long session. Earlier performance work answered
one symptom at a time.

## Expected

A dated report under `docs/` with measured figures, and a list of proposed change requests, one per
retained problem, to be filed in the inbox. This CR fixes no performance problem.

- **Documents**: generated, no real document. They combine many diagrams (Mermaid, PlantUML, Vega,
  draw.io), nested blocks (admonitions, grids, tabs, tables, include), sheer length (up to about
  2 MB) and many saved comments, at several sizes.
- **Journeys**: opening and reading, annotation (selection, comment creation), editing (typing, live
  update, block commit), and a full work session (several previews, many edits and comments, then
  rest).
- **Measures**: latency per gesture; CPU while typing and at rest; memory growth over the session.
- **Machine**: the owner's Windows PC, in real VS Code windows; Linux CI is a reference for what it
  already measures.
- **A problem** is: a gesture (typing, selection, click) over 100 ms; an edit commit or a comment
  creation over 500 ms; an opening over 2 s; memory that grows and does not come back; CPU used at
  rest. The CI KPIs keep their own maximum.
- **Tools kept**: the document generator and a manual command that replays the campaign, so a fix is
  measured before and after. No new blocking threshold in CI.
- **Backlog**: `edit-mode-restyle-after-a-live-update`, `toolbar-float-has-rule-slows-huge-pages`
  and the performance findings of `deep-analysis-review` stay as they are. The report puts figures on
  them (re-checking the October findings against today's code) and proposes to keep, close or raise
  each. No duplicate CR.

## Constraints and risks

- The campaign opens real VS Code windows: it needs an unlocked desktop session and an otherwise idle
  machine, or the figures are skewed.
- The report is public: no user name, home path or personal data in it.
