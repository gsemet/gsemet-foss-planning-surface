# CR-737 rebase onto cr-735 (2308f566)
rebase: done, one commit c4aaacb593853604a359b305c8c89f671e435981 (was 1ffa159c); not pushed; worktree clean
gate: `just --justfile <worktree>/justfile --working-directory <worktree> check`: FAIL, exit 1 (release-tests, security; every other step passed, unit included)
- release-tests: `FAILED test/build/test_workflows.py::test_ci_visual_runs_the_table_breakout_width_tests_with_chromium_required` (5 cases; line 388, test:breakout file list)
- security: 4 `shows the whole page of long unclosed ... chains` tests (`<p>`, `<li>`, `<li><p>`, `<dt>`/`<dd>`) in test/security/renderDepth.test.ts
open: two test expectations to update; neither is a clash of product intent (see "Gate failures, not fixed here")
not run: test/page/listDirectionInChromium.test.ts (test:breakout, not part of `just check`)

## package.json, "test:breakout" (the one textual conflict)
- Base: adds blockEditorInChromium, findBarReadsInChromium, rawCopyChromeInChromium, diagramTypesInChromium.
- Commit: adds out/test/page/listDirectionInChromium.test.js after toolbarPlaceInChromium.
- Choice: the base's line, plus that one file at the same place. Both kept. No BOM, as before.

## CHANGELOG.md (auto-merged)
- The commit's one added line is there; no base line removed.

## requirements/tiers/log.md (auto-merged, merge=union)
- The CR-737 entry and the base's entries are all there; no base line removed. It sits under 2026-12-29, above CR-735 and below CR-731 and CR-715.
- The union merge lost the blank line before the CR-737 heading. `scripts/requirements_log.py` put it back (0 repeated dates, 0 moved, 1 blank line); staged into the commit.

## Other files
- Line counts per file (`--numstat`) equal the old commit's, log.md apart (8 lines in the diff instead of 9: the blank line now falls differently).

## Gate failures, not fixed here (the resolver does not commit)
1. test/build/test_workflows.py, about line 386: the pinned list of test:breakout lacks "listDirectionInChromium" after "toolbarPlaceInChromium". The old base a6d27496 had the same pin, so this is a miss of the commit, not of the rebase.
2. test/security/renderDepth.test.ts, new on the base (b7b40440): it expects `dir="auto"` on the first paragraph of a list item. CR-737 gives that paragraph none, by design (SwRS-MDOKFSTUDIO-GFM-003 S2; src/core/security/textDirection.ts).
   - `afterHtml`, line 61: `<p data-line="${lines + 5}" dir="auto">item</p>` becomes `<p data-line="${lines + 5}">item</p>`.
   - `<li><p>` chain, lines 88 to 90: the `<p>` directly inside each `<li>` has no `dir="auto"` (the diff shows it for the first two; check the last).

Full gate output: ../gates/conflict-resolver-just-check-c4aaacb5.txt
