# Redo the performance campaign after the perf fixes, before release 1.18.0

Owner's words (2026-12-19/20): "On est le 20 tu crées un nouveau rapport. Refais après les CR une vraie campagne de perf avant la release."

Why: the 2026-12-19 campaign (`docs/performance/2026-12-19-performance-analysis.md`, PR #751) measured the head before the two perf fixes of this batch: CR-648 (a comment action no longer scrolls the preview, probe fixed so the thread journey is measured) and CR-649 (no page reload after a comment on a large document, cheaper plan, cheaper compose box). The owner wants the figures of the release itself, measured after them, in a new report.

Same question and method as the 2026-12-19 study (itself the 2026-12-11 method): `just perf-campaign`, `test/probe/perfComplexDocument.ts`, `test/integration/perfCampaignReport.ts`, 500 kB and 2 MB documents, variants diagrams / nesting / comments / editing, plus the `thread` journey (now measured thanks to CR-648), 3 launches pooled, median and p95, `just perf-kpi` once, memory over 11 minutes. Real VS Code windows, Windows, proven on Windows only.

Place: after CR-649 and just before the release CR-640 in the stack. The measured commit is the head of the branch directly below this CR (it carries CR-648 and CR-649).

Constraints:
- Load before each launch under 20 %; nothing else runs on the machine during the campaign (the Foreman holds the other slots); record the load used.
- Figures are measured, never estimated; one run, so figures stay unverified by a second run; a figure that cannot be measured is said so.
- Compare each figure with BOTH the 2026-12-19 report (before the fixes) and the 2026-12-11 one: better / same (within 10 % of the median) / worse; say whether CR-648's and CR-649's announced effects show: no full page assignment on the comment journey, `threadChangeFallbacks` = 0, Save with threads, compose box (487 ms before), thread journey (Reply, Resolve, Reopen, Delete, first move), edit-mode toggle, the CI KPIs.
- Output: a new report `docs/performance/2026-12-20-performance-analysis.md` (name it with the date of the run), delivered by a docs-only pull request, no source change. A regression above a CI maximum is reported, not fixed here; the CoS decides with the owner. The release notes of 1.18.0 quote only this report's medians (a later CR 640 step, not this CR).
