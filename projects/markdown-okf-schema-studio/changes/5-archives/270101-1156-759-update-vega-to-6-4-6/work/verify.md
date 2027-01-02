# CR-759 verification, first pass

Result: VERIFIED (C9 left out of the verdict's blocking items, as the launch prompt asks)
Head: 87f2d336fae1c62d58f474076915d7d42e5f4798
- C9 UNVERIFIED: jobs in a real VS Code window, dispatched run 53128544811 still running, read by the Driver.

open: C9 (UNVERIFIED)

## Claims (all judged at 87f2d33, base origin/main e1b587186, which is also main on GitHub)

Diff: `git diff --stat origin/main...HEAD` gives 3 files, `CHANGELOG.md`, `package-lock.json`, `package.json`: no file of `src/`, no test, no picture, no requirement. `git status --short` is empty.

C1: met.
`node work/verifier/lockdiff.mjs <worktree>` (reads `git show HEAD:package.json`): `vega 6.4.6`, `vega-interpreter 2.3.6`, `vega-lite 6.5.0`.

C2: met.
Same script, lock of origin/main against lock of HEAD: `added [] removed []`; 30 entries differ, which are the root entry (only its `vega` and `vega-interpreter` pins) and 29 packages. Names and versions match the specification's list one to one (vega 6.4.6, vega-interpreter 2.3.6, canvas 2.0.2, crossfilter 5.1.8, dataflow 6.1.8, encode 5.2.6, expression 6.2.6, force 5.1.7, format 2.1.7, functions 6.2.6, geo 5.1.7, hierarchy 5.1.7, label 2.1.8, loader 5.1.7, parser 7.1.7, projection 2.1.7, regression 2.1.8, runtime 7.1.7, scale 8.1.7, scenegraph 5.3.5, selections 6.1.9, time 3.3.5, transforms 5.2.7, typings 2.3.5, util 2.1.7, view 6.2.5, view-transforms 5.2.6, voronoi 5.1.7, wordcloud 5.1.7). Only `version`, `resolved`, `integrity` and `dependencies` changed in them. No other package moved.

C3: met.
Same script: no lock path matches `node_modules/vega*/node_modules/vega*` (`C3 nested vega paths []`); 32 Vega entries, 32 distinct names.

C4: met.
Installed tree against the HEAD lock first: `installed checked 819 mismatch 0` (65 optional ones absent), so nothing was reinstalled. `out/bundle/vegaPreview.js` was 939970 bytes as found (built 11:29:43, after the install), and again 939970 bytes after `just audit` rebuilt it at the head (`stat`, 12:10:59).

C5: met.
`node --import ./scripts/register-myst-patches.mjs --test --test-concurrency=1` on the ten compiled files of the claim only (compiled at 11:30; no source or test differs from the base): `tests 79, pass 79, fail 0, skipped 0`, exit 0. Log: `work/verifier/chart-tests.txt`. Run as the launch prompt asks: the change is to what these tests cover.

C6: met, on the Driver's run (not run again), with one exception that it records.
`work/just-check.log`: every step passed but `release-tests`, 1 failed and 1084 passed: `test_watch_stream_killed_after_a_report_loses_nothing`, `PermissionError` reading a state file on Windows, in `test/build/test_review_skill.py`, which the diff does not touch. `work/release-tests-rerun.log`: `1085 passed`. Notes "before first push at 87f2d33" say the same. The forge's `static` and `static-windows` jobs pass at the head (C8). `just check` did not pass in one single run.

C7: met.
`just audit` in the worktree: exit 0, `found 0 vulnerabilities` twice, `audit of what ships: passed`; the advisories it prints are on packages that do not ship. Log: `work/verifier/audit.txt`.

C8: met.
`gh pr checks 927`: no failed or pending check; `static`, `static-unit`, `static-windows`, `static-windows-unit`, `security`, `embed`, `viewer-graph`, `visual`, `visual-2`, `visual-3`, `visual-4`, `equality (1..4)`, `report`, `checks` pass; the real-window and release jobs are skipped. `gh run view 53128353539`: `headSha 87f2d336f...`, `completed success`. PR head is 87f2d336f..., `MERGEABLE`, `CLEAN`. The visual jobs pass and the PR has no comment: no chart picture was reported changed.

C9: UNVERIFIED.
`gh run view 53128544811` at the time of this pass: `headSha 87f2d336f...`, `in_progress`; integration, acceptance, perf and stress jobs listed as success, `visual` and `visual-2` still running (both pass in the PR run). The Driver reads the final result.

## The body's claim on the SVG, and "charts are drawn the same"

Reproduced at 87f2d33. `node work/verifier/draw.mjs <worktree> <base install> work/verifier/evidence/svg` bundles the product's drawing path (`vegaView.drawChart`, `chartTheme`) twice, once on Vega 6.4.5 and vega-interpreter 2.3.5 (base lock, installed in a scratch folder, removed afterwards), once on the worktree's packages; the bundle inputs listed show each side used only its own versions. Output in `work/verifier/draw.txt`, SVG pairs in `work/verifier/evidence/svg/`.

- bar: base roles `graphics-object` 2, `graphics-symbol` 5; head `graphics-object group` 2, `graphics-symbol` 5; 81 elements on both.
- bar, grouped bar, line, area, arc, faceted bar, bar with expressions (Vega-Lite) and a Vega rect chart: the two SVG strings are equal once `role="graphics-object group"` reads `role="graphics-object"`: same elements, geometry, colours and text.

This compares SVG strings in Node, not pixels in a window; pixels are covered by the visual jobs of C8.
