# CR-730 verification

Result: VERIFIED
Head: 5719cf5d01f2db5a11713cd32f2b4cdc2bb3e0e9
Base: c83b8613fa95ea9d98b5671aff1dfc8179dbcc00
open: none

## Claims

All claims judged at 5719cf5 (tree 0d9d287c). `<worktree>` is the CR's worktree, `npx tsc -p .` run there first ("tsc ok").

The before is a mirror of the base's `src`, `scripts`, `package.json`, `tsconfig.json` (`git archive c83b8613`) with the head's compiled `out/test` and `out/src`, under `scratch/b` (removed after use). `git hash-object` of its `blankRunHosts.ts` and `blankLines.ts` gave the base blobs `1b21e3c3` and `96dc4f2e`.

C1 (counted test red before, green at the head): holds. 5719cf5.
- Command, in the base mirror and then in `<worktree>`: `node --test --test-name-pattern="attribute reads of the top-level" out/test/page/runtimeBlankLinesContainers.test.js`
- Before: `✖ ... attribute reads of the top-level blocks: 16852 with 40 blocks and runs, 254632 with 160`, fail 1 (15.1 times).
- After: `✔ ... 1312 with 40 blocks and runs, 5272 with 160`, pass 1 (4.02 times).

C2 (comparison test passes, covers the listed cases): holds. 5719cf5.
- `node --test out/test/page/blankRunSearch.test.js`: `✔ the bisecting search finds the blocks the former search found`, pass 1, fail 0.
- Read: seed 730, 3000 lists of 12 runs. Its `CASES` must all be met or it fails: blocks on one line above and below, a holder before a later block that does not hold (overlap), a quote holding on its first or last line, a footnote block, the properties section, a folded block, a run before the first and after the last block. Its plain copy of the former search agrees with the base source (`git show c83b8613:src/page/features/blankRunHosts.ts`); the one `holds` rule is unchanged.

C3 (measured before and after, every row with runs faster, `locateRun` no longer the main cost): holds. 5719cf5.
- `node --import ./scripts/register-myst-patches.mjs <work>/verifier/measure.mjs <label> <blocks> <every> [profile]`, `LOADS=1` (the coder's script, with a settable load count), headless Chromium, base mirror then `<worktree>`.

| Row | toggle before, after | edit before, after |
| --- | --- | --- |
| 5,000 blocks, 1,000 runs | 7728 ms, 162 ms | 23264 ms, 246 ms |
| 10,000 blocks, 500 runs | 7699 ms, 188 ms | 22253 ms, 240 ms |

- Profile of the 2 MB row, busy time under `locateRun`: toggle 98.0% to 0.2%, edit 98.9% to 0.7%. After: top self time is `getBoundingClientRect` (toggle), `topsHold` (edit).
- The PR body's and `CHANGELOG.md`'s figures match `work/results-before.jsonl` and `work/results-after.jsonl` (medians of 3): the four rows with runs, all faster; profile 97.9% to 0.4% and 98.7% to 0.5%. The other two rows of 50 and 250 runs are carried by these files, not measured again.

Placement identical before and after (the spec's Goal): holds. 5719cf5.
- `<work>/verifier/placement.mjs <label> 1 60` and `<label> 100 8 300`, base mirror then `<worktree>`: seeded documents with paragraphs, headings, quotes and nested quotes, lists, alerts, admonitions, grids, definition lists, footnotes, fences, tables, raw HTML, a properties table, runs before the first and after the last block.
- Each document in three states: edit mode on, after a one-word patch, headings folded with edit mode off and on again. Compared: each blank-line block's path from the content root, and a hash of the content's HTML.
- Output: `documents 60, states compared 180, differing 0`; `documents 8, states compared 24, differing 0`; page errors 0 and 0. Blocks in edit mode: 3827 and 6983, in top level, `LI`, `BLOCKQUOTE`, `ASIDE`, `DD`, `DIV`.
- The measure's digests also match on every row (`0ca8d6324bee0e12` for 1,000 runs, `81bc8b2a738c7275` for 500).
- By the diff: one preparation per placement, after the early returns of `refresh`; the open editor's run takes the same prepared blocks; nothing kept between placements.

C4 (existing page tests pass, no assertion changed): holds. 5719cf5.
- `git diff origin/main HEAD -- test | grep -E "^-[^-]"`: no output (additions only).
- Page tests, not run here (CI's and the Driver's): `before first push at f74bfca: just check: pass` (the `unit` step, `work/just-check.log`); `git log -1 --format=%T` gives `0d9d287c` for both f74bfca and 5719cf5. CI at 5719cf5: see C7.

C5 (new tests read no clock, set no time limit): holds. 5719cf5.
- `grep -E "Date\.now|performance\.|setTimeout|timeout|hrtime"` on `test/page/blankRunSearch.test.ts` and on the added lines of the test diff: no match. Read: the counted test counts `getAttribute` calls.

C6 (the scenario, linked to its tests; `just requirements-lint` passes): holds. 5719cf5.
- By the diff: `SwRS-MDOKFSTUDIO-EDIT-049` (proposed) gets S9, a boundary scenario, `tested_in_files` and a verification note; dated entry in `requirements/tiers/log.md`; `@tests_req ...EDIT-049#S9` at `blankRunSearch.test.ts:128` and `runtimeBlankLinesContainers.test.ts:650`.
- `just requirements-lint` (run here, the CR changes what it covers): `wait-end exit=0`, `main paths: 108 StRS checked, 757 SwRS citations, all valid`, `requirement wording: 752 requirements checked, 2 warnings` (EDIT-139, EDIT-140, not this CR's). Log: `work/gates/verifier-requirements-lint-5719cf5d.txt`.

C7 (`just check` before the push, CI green at the pushed head): holds. 5719cf5.
- `before first push at f74bfca: just check: pass`, same tree as the head (above).
- `gh pr checks 872` at head 5719cf5 (`gh pr view 872 --json headRefOid`): `static`, `static-unit`, `static-windows`, `static-windows-unit`, `security`, `embed`, `viewer-graph`, `visual-scope`, `visual`, `visual-2`, `visual-3`, `visual-4`, `equality (1)` to `(4)`, `checks`, `report`: pass. Real VS Code jobs, `perf`, `gallery`, `pages`, release jobs: skipping.

## Notes (no effect on the verdict)

- The PR's table leaves out the row with no run of the specification's table (`work/results-*.jsonl`: toggle 64 ms to 48 ms, edit 22 ms to 26 ms). C3 asks every row with runs to be faster.
- No screenshot: the change cannot be seen. Pairs: `verifier/evidence/before-after.md`.
- No background task left running (the lint's ended with exit 0).
