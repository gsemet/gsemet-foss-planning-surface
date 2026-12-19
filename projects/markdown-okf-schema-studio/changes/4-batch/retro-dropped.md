
## 2026-12-19: batch-15 pause

- round-limit asks on text defects: asks went to the CoS and were answered fast; half were code or CI defects.
- requirements log.md check: `just check` already runs requirements-lint and release-tests; A-43 was a conflict pushed without the check.
- marker line inside a style string (A-16): happened once, fixed.
- stale-lease Drivers: only two real, each restarted in 30 s; the rest came from owner order O-14.
- planning writer blocked / server restarts (A-2, A-3): once each, already reported; clearing a git lock is risky.
- ship refusals on moved bases: worked as designed, about 30 minutes.
- idle slots: overnight owner wait; commit 8d7eb971 (0.19.0) already fills free slots.
- cost per round in cost --explain: reporting only, recovers no cost.
- perf machine time: specs already named it; covered by item perf-campaign-45-minutes-stable-kpis.
- `order merged` long run: once, no harm.
