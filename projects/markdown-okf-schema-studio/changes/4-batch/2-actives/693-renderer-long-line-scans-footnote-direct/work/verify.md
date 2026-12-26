# CR-693 verify

Result: VERIFIED (C1 to C11), delta pass after the rebase
Head: f9f3f08b56655dcfc823715423e16ae850d16665
open: none
Note: CHANGELOG.md says "a 514-line document" for the cut of the three lines; the `[` document has 518 (its link definition adds 4). No claim depends on it.

## Claims

Previous pass: VERIFIED at bfe1290 (base 98d52a9). Now: head f9f3f08 on base 17f10de5 (`git ls-remote`: origin/main is 17f10de5, the branch is f9f3f08).
What moved (`git range-diff 98d52a9f..bfe1290a 17f10de5..f9f3f08b`): main under the change, resolved conflicts (changelog, two requirements, log, `scanEquivalence.test.ts`) and the CHANGELOG line's size and figures. The change's source hunks are the same.
Builds: `git archive 17f10de5` and `f9f3f08b` (src test scripts tsconfig.json package.json) into `.artifacts/cr693-verify/{base,head}` of the worktree, `tsc -p` each (exit 0), head's `longLineCost.test.ts` copied into base; removed afterwards. Logs are in `verifier/evidence/`.

C1: VERIFIED at f9f3f08. Head's cost test on the 17f10de5 build: red, "102.11 at the size, 202.06 at twice the size" (`cost-base-17f10de5.log`). Head: green, 3.10 and 3.05 (`tests-head-f9f3f08.log`).

C2: VERIFIED at f9f3f08. Same runs, `:name:` line. Base red, 103.50 and 203.50. Head green, 3.00 and 3.00.

C3: VERIFIED at f9f3f08. Same runs, `[` line. Base red, 301.61 and 601.55. Head green, 5.10 and 5.05.

C4: VERIFIED at f9f3f08. Same runs, nodes read per label. Base red, head green: paragraph 322.58/622.54, head 18.13/18.07; heading 1030.05/2030.02, head 28.10/28.05; list 321.58/621.54, head 15.12/15.06. Base: 6 tests, 6 fail.

C5: VERIFIED carried from bfe1290: `longLineCost.test.ts` is not in the interdiff (`git diff --stat bfe1290a f9f3f08b`).

C6: VERIFIED at f9f3f08. `node --import ./scripts/register-myst-patches.mjs --test` on `longLineCost`, `scanEquivalence` and main's `scanCost` (this change's tests; main's share the merged file): 25 tests, 25 pass, 0 fail.
- footnote: 20,000 texts, 2,669 with a footnote; 300 documents, 243 cut, 57 whole.
- `:name:`/`:label:`: 20,000 texts, 4,589 lines with a label; 300 documents, 267 cut, 33 with a label twice.
- brackets: 20,000 texts, 2,903 with a bracket text; 300 documents, 300 cut, 173 definitions given.
- anchors: 20,000 trees, 14,174 with labels, 13,517 with a row.
The three reference expressions in the test (lines 469 to 477) are those of 17f10de5 (`incrementalRender.ts` lines 104, 109, 113). Under `test/`, the only lines `git diff 17f10de5 f9f3f08b` removes are three imports: no assertion changed.

C7: VERIFIED at f9f3f08. `compare-base-head.js`, 17f10de5 build against head build, `renderMyst` result and `splitIntoRenderChunks` deep-equal (`compare-f9f3f08-same-pieces.log`):
- docs/, test/, tests/, sphinx/, examples/, skills/: 304 documents, 4 cut, 0 refused, 0 different.
- every other tracked .md: 838 documents, 0 different.
- docs/ documents padded past the chunk threshold: 142, 63 cut, 0 different.
- random documents: 600, 152 cut, 0 different; the cut alone: 20,000, 8,096 cut, 0 different.
Again with tag and comment pieces in the random lines, since main's tag change is in the same function (`compare-delta.js`, `compare-f9f3f08.log`): 0 different (600, 87 cut; 20,000, 5,292 cut).

C8: VERIFIED at f9f3f08. Body posted on PR 832 equals `work/pr-body.md` (diff: one trailing newline). Each of its 32 table figures is the range of the two runs in `work/coder/measure-base-17f10de5*.log` and `measure-head-c0d32648*.log`; `git diff --stat c0d32648 f9f3f08b` is CHANGELOG.md only. The document is 514 lines (518 with the definition, 8,514 with labels), as the body says.
Measured again here, one machine, Coder's script (`measure-coder-script-f9f3f08.log`) and my own, one process per input (`measure-f9f3f08.log`):

| Input, scan alone | CHANGELOG base / head | Script base / head | Own base / head |
| --- | --- | --- | --- |
| `[^` 100 KB | about 4 s / 2 ms or less | 5.03 s / 1 ms | 4.41 s / 1.6 ms |
| `:name:` 100 KB | 7 to 8 s / same | 7.79 s / 1 ms | 13.9 s / 1.6 ms |
| `[` 100 KB | 16 to 17 s / same | 16.9 s / 1 ms | 27.6 s / 2.1 ms |
| labels, paragraph | 0.2 s / 10 ms or less | 214 ms / 9 ms | 277 ms / 13 ms |
| labels, heading | 1 s / 13 ms or less | 907 ms / 11 ms | 1.08 s / 11 ms |

Times vary with the run (the specification says up to a factor of two); the order of each gain holds. Whole render, script: head `[^` 1.81 and 7.08 s, `[` 4.69 and 15.99 s, `:name:` 10 ms; near the body's.

C9: VERIFIED at f9f3f08. "Known gaps" of the posted body names `isUrlContext`, `expandWikiLinks` (why `[^` and `[` lines still take seconds) and the closing fence and `>` searches of `prepareDollarAmounts`. None of the four scans is left out.

C10: VERIFIED at f9f3f08. After the merge: WORK-015 holds main's S18 and S19 and this change's S20, MYST-010 main's S5 and this change's S6, each with its verification note; log entry under 2026-12-26; `@tests_req` at longLineCost.test.ts:263, :336 and scanEquivalence.test.ts:563, 583, 606, 739; `@implements_req` at incrementalRender.ts:170 and mystInlineTransforms.ts:36. Lint: CI job `static` of run 51949917311 (headSha f9f3f08), "check: requirements-lint passed (79.4 s)" and "check-requirement-ids: passed (0 ids added, 14 refs compared)"; `work/check-f9f3f08.log`, "requirements-lint passed (295.6 s)".

C11: VERIFIED at f9f3f08. Driver's note "before first push at f9f3f08: just check: pass"; `work/check-f9f3f08.log` starts "check: format passed (0.4 s)" and ends "check: passed". CI run 51949917311, headSha f9f3f08b56655dcfc823715423e16ae850d16665, conclusion success; `gh pr checks 832`: 18 pass, 10 skipping. No long gate in the project's rules.

No image captured or carried by the PR.
