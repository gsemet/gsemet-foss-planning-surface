# CR-729 restack on 191779a8 (CR-709)
result: rebased, b00798bb -> d5c2cfec, not pushed; HEAD then amended by another actor to 68cb533e (see Notes)
fast gate: the rules name none; `just check` and the full suite not run by me. Narrow checks: all pass
open: none

## Hunks
- CHANGELOG.md, Unreleased: kept all entries, HEAD's (CR-725, CR-730) first, then CR-729's perf and two fix entries.
- SwRS-EDIT-049, scenarios: both sides added an S9. CR-730 keeps S9 (already in the stack); CR-729's footnote scenario is now S10.
  Followed in its verification note, `@tests_req ...EDIT-049#S9` twice in test/core/render/footnoteCost.test.ts, and CR-729's entry of log.md.
- SwRS-EDIT-049, implemented_in_files: both (mystBoxLines.ts, mystFootnotes.ts).
- SwRS-EDIT-049, tested_in_files: lineMarkerCodeLines, blankRunSearch and footnoteCost. test/integration/blankLines.test.ts was
  only base context on CR-729's side: CR-709 removed it (and pageToHost.test.ts), so both stay removed.
- SwRS-EDIT-049, verification notes: CR-709's and CR-730's two lines, then CR-729's footnote line (S10). Its copy of the
  older runtimeBlankLinesContainers line was the base text.
- requirements/tiers/log.md (union merge, no marker): it had dropped the blank line before CR-729's heading; added back.

## Checks, run on d5c2cfec (68cb533e differs by one test comment)
- `tsc -p .`, browser tsconfig + check-browser-build.mjs: pass.
- check-file-sizes (2195 files, 0 on the baseline), check-boundaries, check-unused-exports, check-marker-companions: pass.
- `just requirements-lint`: exit 0 (two title-length warnings, EDIT-139 and EDIT-140); `just requirements-ids-check <CR-709 branch>`: pass.
- node-test.mjs unit on footnote*, dollarAmountCost, blankRuns*, quoteBlankRuns, lineMarkerCodeLines, mystSourcePatches,
  previewVisibility, gitUserName, headBaselineUserName, renderWorker: 110/110. security renderDepth: 26/26.
- Scenario ids in the SwRS files of the commit: no duplicate. No conflict marker left.

## Notes
- At 03:53:14 the commit was amended (reflog), not by me: only a doc comment of test/security/renderDepth.test.ts changed
  (work/coder/r4.md). work/just-check-2.log was being written at the same time: someone else works in this worktree.
- origin's branch is still at b00798bb.
