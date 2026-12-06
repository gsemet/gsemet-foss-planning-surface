# CR-518 rebase on origin/main 36f5a11c (CR-549, visual in four parts)

Result: cfd1871e -> 5f3ac69d, d41d1251 -> 7e4189d8; no merge commit; the second commit applied without conflict.

## Hunks (both intents kept; no scenario renumbering: main added no scenario, our S13 stays S13)
- .agents/guidelines/ci.guidelines.md: main's `visual`, `visual-2`, `visual-3`, `visual-4` and `report` skipped, plus our `perf` in the heavy list.
- AGENTS.md: main's four visual jobs in the PR sentence, plus our `just ci-perf [MODE]` entry.
- docs/how-we-test.md: PR list with the four visual jobs (main); heavy list `integration`, `acceptance`, `stress` and `perf` (ours).
- images/how-we-test/test-levels.svg (desc only): main's four-part first lane text, plus our perf job and performance KPI tests in the second lane and the solid-arrow sentence. The drawing changes merged by git.
- requirements/tiers/log.md: both entries kept under 2026-12-06 (CR-518 above CR-549).
- CORE-076 normative: heavy jobs with `perf` (ours) and the visual stage with four jobs (main).
- CORE-076 verification notes: main's method text (four jobs, four-part S12) with our S13 sentences inserted before the browser-campaign sentence; criteria "those five" (ours).

## Gate
- `just requirements-update` and `just requirements-lint`: pass, no file changed (only pre-existing W2 cross-link warnings).
- `uv run --no-sync pytest test/build/test_perf_workflows.py test/build/test_workflows.py test/build/test_visual_parts.py -q`: 176 passed; no test of this CR contradicts main's.
- how-we-test site test (test/site/howWeTest.test.ts): it runs in the unit step of `just check` (node-test, not vitest): passed.
- Fast gate `just check`: passed (15 steps, 254 s); working tree clean afterwards.
- Note: I redirected the check log to C:/Users/gaeta/Projets/markdown-okf-schema-studio.worktrees/cr518-check.log (outside the worktree, harmless, the guard refused its removal): delete it.
