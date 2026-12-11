# Draw diagrams when they come near the viewport

A 2 MB document with 96 diagrams is complete only after 11 s (2.3 to 2.6 s without them) and its compose box takes 325 ms against 139 ms.

Priority from the study: P2. From the performance study CR-592 (accepted 2026-12-11), finding 6 of its 04-study-report.md (measured on c0d08b2f, CR-591 not measured). Owner: scheduled after the web embedding change requests.

Proposed change: draw a diagram when it comes near the viewport, as links already do. Also covers PERF-07 of deep-analysis-review.
