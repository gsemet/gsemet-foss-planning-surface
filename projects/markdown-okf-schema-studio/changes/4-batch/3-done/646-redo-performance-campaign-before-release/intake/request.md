# Redo the performance study of 2026-12-11 before release 1.18.0

Owner's words (2026-12-18): "avant la release j'aimerais que tu refasses la même étude de perf que docs/performance/2026-12-11-performance-analysis.md. Insère ça juste avant la release, il n'y a plus rien d'autre qui tourne sur mon PC."

Reference: `docs/performance/2026-12-11-performance-analysis.md` (CR 592): same question, same method (`just perf-campaign`, `test/probe/perfComplexDocument.ts`, `test/integration/perfCampaignReport.ts`, 500 kB and 2 MB documents, variants diagrams / nesting / comments / editing, 3 launches pooled, median and p95, `just perf-kpi` once, memory over 11 minutes). Real VS Code windows, Windows, proven on Windows only.

What is new: the measured commit is the head of the stack just below the release (main with CR-642 merged, plus CR-645), so it covers batch-15's changes since 1.17.0 (okf-schema site, edits, comment threads, GFM, Copilot canvas...). Compare each figure with the 2026-12-11 study (same machine, same thresholds) and say what got better, worse or stayed.

Constraints:
- Load before each launch under 20 % (runner waits). The owner says nothing else runs on his PC; but the batch's own Drivers (CI, builds) would disturb the figures: the study must run while no other CR works (the Foreman holds the slots for it), and record the load used as in the first study.
- Figures are measured, never estimated; a figure that cannot be measured is said so. No speed or memory claim in the CHANGELOG or the release notes unless this study supports it (release-notes-highlight-performance memory: a perf fix gets a highlight with figures).
- Output: a new report `docs/performance/2026-12-19-performance-analysis.md` (date of the run), delivered by a docs-only pull request in the stack, between CR-645 and the release CR-640. No source change. If a regression above a CI maximum shows, the report says it and the CoS decides with the owner; the study does not fix it.
