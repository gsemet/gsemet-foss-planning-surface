# Performance analysis of the application on very complex documents

Type: study · Filed 2026-12-10, grilled with the owner the same day.
The specification carries `kind: study`.

## Question

Where is Markdown OKF-Schema Studio slow, or heavy in CPU and memory, when reading, annotating and
editing very complex documents, and which changes are worth filing for it?

## Today

Two paths have a measured maximum (`comment-selection` and `comment-create`, on the 464-line issue 547
document). Nothing else is measured in a way the owner can rank. Earlier performance work answered
one symptom at a time.

## Method

- **Commit**: the report names the exact commit measured, the same for every figure (`main` was at
  `2a9a2de780ea74d7d439bf1f78394e45b49f9dd3` at the grill).
- **Documents**: generated, no real document. They combine many diagrams (Mermaid, PlantUML, Vega,
  draw.io), nested blocks (admonitions, grids, tabs, tables, include), sheer length and many saved
  comments. Four sizes (about 100 KB, 500 KB, 1 MB, 2 MB), plus one-factor variants (diagrams only,
  nesting only, comments only).
- **Journeys**: opening and reading, annotation (selection, comment creation), editing (typing, live
  update, block commit), and a work session.
- **Latency**: real VS Code window, real mouse and keyboard (the existing `perf-547` harness), from
  the gesture to the result on screen, median and p95 over 3 launches.
- **CPU and memory**: extension host, webview (JS heap, element count) and child processes such as
  PlantUML. A scripted session of about 20 minutes in cycles (several previews, edit, comment,
  close), memory read after each cycle for its slope, then 2 minutes of rest for the CPU.
- **Machine**: the owner's Windows PC; Linux CI is a reference for what it already measures. Machine,
  versions and load are written in the report.
- **A problem** is: a gesture (typing, selection, click) over 100 ms; an edit commit or a comment
  creation over 500 ms; an opening over 2 s; memory that grows and does not come back; CPU used at
  rest. The CI KPIs keep their own maximum.
- **Cause**: for each figure over its threshold, a CPU profile that names the function or style
  responsible.
- **Idle machine**: the campaign runs once the other change requests of the batch are finished. It
  opens real windows: the PC stays unlocked and unused meanwhile.

## Expected

`04-study-report.md` with the measures and one finding per retained problem, each a proposed change
request. The document generator and the replay command are written under the CR's `experiments/`,
complete enough for `performance-report-and-tools` to bring them into the repository.

- **Backlog**: `edit-mode-restyle-after-a-live-update`, `toolbar-float-has-rule-slows-huge-pages`
  and the performance findings of `deep-analysis-review` stay as they are. The report puts figures on
  them (re-checking the October findings against the measured code) and proposes to keep, close or
  raise each. No duplicate CR.

No performance problem is fixed here. No user name, home path or personal data in the report or the
scripts: they are meant to be published later.
