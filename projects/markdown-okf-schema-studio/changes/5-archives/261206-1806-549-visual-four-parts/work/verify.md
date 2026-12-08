# Verify CR-549

Head: ea90f05c9e94e6354c6e59cc1df93de52b106d6d

Every claim judged at ea90f05c9e94e6354c6e59cc1df93de52b106d6d.

1. Tests (spec evidence 1). `uv run --no-sync pytest test/build/test_visual_parts.py test/build/test_workflows.py test/build/test_visual_scope.py test/build/test_select_e2e_run.py -q` -> `308 passed in 30.03s`. The Driver's `just check` green at this head is in the facts notes (not rerun).
2. Requirements (evidence 2). `just requirements-lint` -> exit 0 (`use case diagrams: 97 StRS checked, all parse`).
3. `--part 5` refused. `uv run --no-sync python test/visual/capture.py --part 5` -> `capture.py: error: argument --part: invalid choice: '5' (choose from 1, 2, 3, 4)`, exit=2.
4. `just ci-visual 5` -> `usage: just ci-visual [1|2|3|4]; got '5'` then `error: recipe ci-visual failed with exit code 2`; nothing else printed or run.
5. PR run 47678657345 (evidence 4): `gh run view` -> visual, visual-2, visual-3, visual-4, report, checks all success; out-of-scope jobs skipped as expected. Report log prints:
   `visual part 1: passed, 117 scenarios, 156 s` / `part 2: 173, 239 s` / `part 3: 116, 192 s` / `part 4: 141, 247 s`.
   Sum 117+173+116+141 = 547. Newest green main push run 47632307349: its `studio-reports-attempt-1/e2e/screenshots/run-manifest.json` scenarioCount = 547. Equal. (The merged manifest of the PR run was not downloaded; the equality is by the part sum and the `rendered 246 pages, 547 scenarios` line in each part log.)
6. apt archives restored in visual-3 and visual-4: step "Restore Ubuntu package archives": `Cache hit for restore-key: apt-archives-visual-Linux-ubuntu26-X64-08f25b...`, `Cache Size: ~166 MB`, `Cache restored successfully`; no `Get:N http` apt download line in the log (count 0).
7. Dispatch run 47679527590 (evidence 5): event workflow_dispatch, completed; visual, visual-2, visual-3, visual-4, report, checks success. Heavy jobs (integration, stress, acceptance) are `skipped`, not running: the dispatch was not a heavy run, so they are not in question.
8. PR body (evidence 6) carries the split table, the figures from run 47632307349, per-job durations for both runs (4m19/5m23/4m52/5m34 and 4m25/5m19/4m00/4m53) and the critical path (about 6m20 in the dispatch run). Part job spans from the API in the PR run: visual 17:22:03-17:26:22, visual-2 -17:27:26, visual-3 -17:26:56, visual-4 -17:27:37; consistent with the table. The figures are reported, not a pass criterion.
9. Out-of-scope path (evidence 7): carried by test_visual_scope.py, included in the 308 passed of claim 1.

Not run: `just preflight` (evidence 3, Windows static stage; not requested of the Verifier). No long gate defined in chantier.yaml.

VERIFIED
