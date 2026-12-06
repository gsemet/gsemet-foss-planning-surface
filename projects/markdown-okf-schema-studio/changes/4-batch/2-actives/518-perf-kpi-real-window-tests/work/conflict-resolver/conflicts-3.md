# Conflicts, third rebase (onto 7b5f1c8b, CR-555)

## requirements/tiers/log.md, commit e45514ff (now e0ada329)
Hunk in the `## 2026-12-06` section: CR-555's entry (HEAD) against this CR's entry "CR-518: the performance KPI job".
Choice: keep both, CR-555's entry first, this CR's entry after, one blank line between; markers removed; the file keeps its original start (no BOM).

## Second commit b2020b72 (now 3fedaa5d)
Applied with no conflict. Scenario S14 of CORE-076 kept; maxima 40 ms and 1170 ms present in REVIEW-231 and test/shared/perfKpi.ts.

## Result
Branch head 3fedaa5d, 0 merge commits over 7b5f1c8b, working tree clean. Nothing pushed.

## Gates
- `just requirements-update`: 0 indexes updated, 0 projections updated (W2 cross-link warnings are in other requirements, not touched here).
- `just requirements-lint`: passed (diagrams check ok).
- `uv run --no-sync pytest test/build/test_perf_workflows.py -q`: 13 passed.
- Fast gate `just check`: passed, 15 steps, 292 s.
