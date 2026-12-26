# CR-685 page-scans: verification

Result: VERIFIED (C1 to C12)
Head: f6405220325c1e2e89a7bc7972507c7194d55352
Base: 0a076aa77e3a522374d22c4dfd48b3b1a6be79e0
Note (no verdict change): C8 figures come from a loaded machine, not the "same idle machine" of the specification; the PR says so.
open: none

## Claims

All judged at f640522. Commands run in the CR's worktree unless said otherwise. Logs are under `verifier/`, the CI artifact under `scratch/ci-static-unit/`.

C1 PASS (f640522): click with a changed editor open. Red on the base, green at the head.
- Head: `npm run compile`, then `node --test --test-reporter=spec out/test/page/runtimeBoundedPageScans.test.js`: `tests 13, pass 13, fail 0`.
- Base: `git archive 0a076aa7 src test scripts tsconfig.json package.json` into the ignored folder `out/verifier-base/` (removed afterwards), plus the head's test file, `tsc -p .` (one error, expected: `readBlockTree` does not exist), then the same `node --test`: `tests 13, pass 0, fail 13`.
- Scans, small (3 groups) / large (18 groups), base then head:
  - late top-level block: 14/44 then 6/6
  - block inside a container: 20/80 then 6/6
  - block whose tag changed: 30/120 then 6/6
  - block the render no longer holds: 33/153 then 4/4
- On the base each of these fails on `large !== small` only. The result assertion (the editor opened, or nothing opened) sits inside `run`, before that comparison, so it passed on the base too.

C2 PASS (f640522): keys with no editor open. Same two runs.
- Right into a container: 16/46 then 2/2
- Right into a table: 13/43 then 2/2
- cell to cell: 13/43 then 2/2
- Down among inner blocks: 16/46 then 2/2
- Down between top-level blocks: 13/43 then 2/2
- Escape back up: 16/46 then 2/2
- Enter on an inner block: 16/46 then 3/3
- Each case also asserts the selected block, the focused cell or the opened lines. `assertSameScans` asserts `small >= 1`.

C3 PASS (f640522): move inside an admonition. Same two runs: 16/46 on the base (fail), 6/6 at the head (pass). The count covers the `patchMessage` that ends the move, and the test asserts that `[61, 61]` opens again.

C4 PASS (f640522): no clock.
- `grep -nE "Date\b|performance|setTimeout|setInterval|hrtime|duration|timeout|clock|Timer" test/page/runtimeBoundedPageScans.test.ts` matches the header comment only (line 11).
- Read of the whole file: it compares counts only.
- The new tests in `test/build/perfCampaign.test.ts` (diff read) use the existing stubbed campaign and set no time limit.

C5 PASS (f640522): `one read of the block tree gives the top-level blocks and children the page helpers give` passes at the head and fails on the base (`readBlockTree is not a function`).
- The page holds nested containers (note > wrapper > list > item > paragraph, and a tip in the note), blocks of the same line (12, 50), blocks out of line order (40 before 20, 36 before 31) and elements of another document.
- It compares top-level blocks, selectable blocks, and the children of every element.
- Code read: `readBlockTree` uses the same `validMappedBlocks`, nearest valid ancestor and stable `byLine` sort as the two functions.

C6 PASS (f640522): `git diff 0a076aa7..HEAD -- src/page`.
- `selectTopLevel` calls `syncSelectionModel()` once and passes the blocks to the new `selectAmong`. Before, `selectBlocksNow` read them again.
- `selectBlocksNow` is now `selectAmong(syncSelectionModel(), ...)`, so its other callers keep their result.
- A structural key that moves the selection counts 2 at the head (C2 run): the one block tree and the one selection read.
- `blockSelection.setBlocks` clears only when the length changes, so dropping the second read after `clear()` loses nothing.

C7 PASS (f640522): existing page tests pass and no assertion changed.
- I did not run the suite: the Verifier card leaves it to CI and the Driver.
- CI `static-unit`, run 51883378454, `headSha` f6405220, conclusion success. Its `check/unit.log`: `tests 8297, pass 7853, fail 0, cancelled 0, skipped 443`, the 13 new tests included with the same counts as C1 to C3.
- `before first push at f640522: just check: pass`. `out/reports/check/unit.log`: `tests 8498, pass 8423, fail 0, skipped 74`.
- `git diff 0a076aa7..HEAD --stat -- test/page`: only the new file (395 insertions).
- `git diff 0a076aa7..HEAD -- test | grep -E "^-[^-]"`: removed lines are an import, a comment, signature and call lines of the campaign code. No assertion.

C8 PASS (f640522): the posted PR 813 body gives both times before and after, the `2m` document, commits `0a076aa7` and `f640522`, the machine, medians and samples (6/9, 8/12). Checked against `out/reports/perf-campaign/` (`launches/*.json` and `*.log`):
- Before clicks: 12274, 11487, 11652 (`20261225-233608`, JSON) and 7890, 9481, 11050 (`20261225-234502`, log). Median 11269 ms, shown as 11.3 s.
- Before arrows: 59939, 73897, 54583, 56974 and 58471, 60516, 79234, 86651. Median 60228 ms, shown as 60 s.
- After (`20261226-011217`, three launches): click median 2134.5 ms (9 samples, 818 to 2565), arrow median 131.9 ms (12 samples, 88 to 536).
- Document: 2,026,526 bytes, 15,415 lines, 400 threads, sha256 36efa232286750ea. Machine and versions as in `summary.md`. Loads at start as in `report.json` (30, 21; 51, 100, 91).
- Same `src/` as the head: `git diff 0a076aa7..HEAD -- src | git patch-id --stable` gives 82133a01f57eb42b431cd69bc26fb238bfaf914e, as `evidence/measure.md` states. The last `src/` file change (mappedBlocks.ts, 01:55 local) is before the after campaign (02:12 local). The before launches (00:36 to 00:55 local) end before the first current `src/` file time (00:58).
- The measuring code (`otherBlockAndArrows`, read) times a click to the editor that starts with the target's text, and a keydown to a moved selection.
- No app window was launched by me: the reports show the claims.

C9 PASS (f640522): the PR says the measures joined, 33 min 25 s for both commands (limit 45), every launch finished, every KPI with a sample.
- `work/gates/r2-perf-times.log`: campaign 02:12:01 to 02:39:46 exit 0, KPI 02:39:46 to 02:45:26 exit 0, so 27 min 45 s + 5 min 40 s.
- `20261226-011217/report.json`: 3 launches exit 0, `cut` [], `notRun` [], `failures` []. KPI samples 15, 15, 9, 9, 24, 9. Total 1648 s of the 38 min budget.
- `r2-perf-kpi.log`: comment-selection 42 samples, comment-create 27.
- The two figures have no limit and are not in the KPI list. `CONTRIBUTING.md` describes them. They run at the end of `type`.
- The campaign code changed after that run. The PR says so; `20261226-015729` (exit 0, both figures) and `20261226-020123` (forced failure, reported) are the short launches.

C10 PASS (f640522): posted PR body, "Known gaps": the link with the freezes of the 2026-12-11 report "is not confirmed", and the repeated page scans of `blankRunHosts.ts` "are not changed". The `CHANGELOG.md` line claims no fix of the freezes.

C11 PASS (f640522): run by me because the CR changes what this lint covers.
- `just requirements-lint` exit 0 (`verifier/requirements-lint.log`): `0 files would change`, use case diagrams all parse. Its warnings name none of EDIT-005, EDIT-024, EDIT-038.
- Diff: EDIT-005 S12, EDIT-038 S6 and EDIT-024 S9 are new boundary scenarios saying the page reads do not grow with the number of blocks. Each lists the new test file in `tested_in_files`, and the tests carry `@tests_req` for it.
- The three are `req_lifecycle: proposed`.
- S11 of EDIT-005 was used before (`git log -S"- id: S11"`), so S12 is the next free number.
- A dated entry is in `requirements/tiers/log.md`.

C12 PASS (f640522):
- `work/gates/check-f6405220.log` ends `check: passed`, `exit=0`, with the Driver's note `before first push at f640522: just check: pass`.
- `gh pr checks 813`: every job that ran passes. integration, acceptance, perf, stress, toc-loop, gallery, pages and the release jobs are skipped.
- `gh api .../compare/main...f6405220`: ahead 3, behind 0.

Project long gate: none in `chantier.yaml` or the project's rules (`handoff CR-685`).

No image to look at: the PR carries a Mermaid diagram only. The PR description was not judged in this full pass, apart from the statements C8 to C10 require.
