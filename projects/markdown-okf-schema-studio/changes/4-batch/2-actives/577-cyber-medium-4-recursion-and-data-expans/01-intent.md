# Cyber MEDIUM 4: recursion and data expansion

Source: the scanner report of the CR `cyber-analysis` (`2-backlog/P2/cyber-analysis/report.md`).
Findings: `27c13972` (unbounded SVG recursion), `3cd47c3d` (billion laughs in `inlineChartFiles`),
`806a4db8` (cyclic chart specs in `chartData`), `f16d9587` (cyclic YAML aliases),
`b27fc994` (unbounded re-parsing in `splitGroupedContextTagHtml`).

Owner's rule (2026-12-09): a fix with strictly no impact on behaviour, on the user's cases or on
performance is handled automatically, without a grill. A guard (depth or size limit) that could change
what a real document shows needs the owner's choice of the limit: that finding goes to the grill.
Priority: P1.
