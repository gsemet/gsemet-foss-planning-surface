# CR-693 verify

Result: VERIFIED (C1 to C11)
Head: bfe1290ac03f7ea640c1b49a3cbbdc5384f44491
open: none
Note 1: CHANGELOG.md and the PR say the times were measured on a 260-line document; the Coder's script builds 514 lines (see C8).
Note 2: the forge says the PR is CONFLICTING with a `main` that moved after the push; the rebased head will need its own proof.

## Claims

All judged at bfe1290 against base 98d52a9. Builds and scripts: `verifier/evidence/before-after.md`. Logs below are in `verifier/evidence/`.

C1: VERIFIED at bfe1290. Head's cost test on the base build: red, "characters tried per character grows with the size: 102.11 then 202.06" (`cost-base-98d52a9.log`). At the head: green, "3.10 at the size, 3.05 at twice the size" (`tests-head-bfe1290.log`).

C2: VERIFIED at bfe1290. Same run, `:name:` line. Base red, 103.50 then 203.50. Head green, 3.00 and 3.00.

C3: VERIFIED at bfe1290. Same run, `[` line. Base red, 301.61 then 601.55. Head green, 5.10 and 5.05.

C4: VERIFIED at bfe1290. Same run, nodes read per label. Base red, head green:
paragraph 322.58 then 622.54, head 18.13 and 18.07; heading 1030.05 then 2030.02, head 28.10 and 28.05; list 321.58 then 621.54, head 15.12 and 15.06.
Base run: 6 tests, 6 fail. Head run: 6 cost tests pass.

C5: VERIFIED at bfe1290. `grep -nE "performance|Date\.|new Date|hrtime|setTimeout|setInterval|timeout|duration|elapsed|\bms\b|mock\.timers" test/core/render/longLineCost.test.ts` finds nothing (exit 1). Read whole: it counts characters tried (a replaced `RegExp.prototype.exec`, restored in `finally`) and proxy reads, asserts `> 0`, the growth and the result. The only line removed under `test/` by the diff is one import.

C6: VERIFIED at bfe1290. `node --import ./scripts/register-myst-patches.mjs --test out/test/core/render/longLineCost.test.js out/test/core/render/scanEquivalence.test.js`: 21 tests, 21 pass, 0 fail (run here because the change adds these tests and C6 asks for their counts).
- footnote: 20,000 texts, 2,669 with a footnote; 300 documents, 243 cut, 57 whole.
- `:name:`/`:label:`: 20,000 texts, 4,589 lines with a label; 300 documents, 267 cut, 33 with a label twice.
- brackets: 20,000 texts, 2,903 with a bracket text; 300 documents, 300 cut, 173 definitions given.
- anchors: 20,000 trees, 14,174 with labels, 13,517 with a row.
The expressions and the anchor loop copied in the test as the reference match `git show 98d52a9f:src/core/render/...`.

C7: VERIFIED at bfe1290. `compare-base-head.js` (own script): base and head builds, `renderMyst` result deep-equal and `splitIntoRenderChunks` deep-equal (`compare.log`):
- docs/, test/, tests/, sphinx/, examples/, skills/: 304 documents, 4 cut into chunks, 0 refused, 0 different.
- every other tracked .md: 837 documents, 0 different.
- docs/ documents padded past the chunk threshold: 142, 63 cut, 0 different.
- random documents of hostile lines and label runs: 600, 152 cut, 0 different.
- the cut alone, random documents: 20,000, 8,096 cut, 0 different.

C8: VERIFIED at bfe1290. The PR (body read with `gh pr view 832 --json body`) gives step and whole render, before and after, for the 6 lines and the 2 label runs. Re-measured here, one machine; same order (no test depends on them).
The Coder's script run again (`measure-coder-script.log`) gives base steps 845 ms, 3.46 s, 1.89 s, 9.14 s, 5.16 s, 24.22 s, 177 ms, 796 ms; head 1 ms, and 11 ms for labels.
Own script, one process per input, 258 to 262 lines (label runs 8,258), `measure.log`:

| Input | Step base | Step head | Whole base | Whole head |
| --- | --- | --- | --- | --- |
| `[^` 50 KB | 1.50 s | 0.8 ms | 4.5 s | 1.3 s |
| `[^` 100 KB | 6.52 s | 0.9 ms | 18.5 s | 5.4 s |
| `:name:` 50 KB | 3.11 s | 0.8 ms | 3.2 s | 10 ms |
| `:name:` 100 KB | 11.96 s | 0.9 ms | 12.0 s | 11 ms |
| `[` 50 KB | 7.37 s | 1.0 ms | 13.5 s | 3.0 s |
| `[` 100 KB | 24.55 s | 1.8 ms | 45.7 s | 12.3 s |
| labels, paragraph | 298 ms | 10 ms | 3.9 s | 3.0 s |
| labels, heading | 1.67 s | 9 ms | 5.4 s | 3.0 s |

Base times here are up to about 2.5 times the PR's (nearer the specification's); head times agree.
Document size: `work/coder/measure-scans.js` builds `filler(256) + middle + blank + filler(256)`, 514 lines (8,514 with labels), not the 260 the PR and the CHANGELOG say; its filler chunks are also cached by the warm-up render. The claims hold on a 258-line document too (table above). For the PR text: "on a 260-line document" -> "on a 514-line document".

C9: VERIFIED at bfe1290. "Known gaps" of the posted PR names `isUrlContext` (citations rule of `markdown-it-myst`) and `expandWikiLinks` as why `[^` and `[` lines still take seconds, and the closing fence and `>` searches of `prepareDollarAmounts`. None of the four scans is left out.

C10: VERIFIED at bfe1290. WORK-015 S20 and MYST-010 S6 are in the diff, each with a verification note and a log entry; `grep -rn "@tests_req SwRS-MDOKFSTUDIO-..." test` finds them at longLineCost.test.ts:263 and :336 and scanEquivalence.test.ts:463, 483, 506, 639. `@implements_req` stays at incrementalRender.ts:169 and mystInlineTransforms.ts:36. `just requirements-lint` not run here: CI job `static` at bfe1290, "check: requirements-lint passed (93.8 s)"; `check-bfe1290.log`, "requirements-lint passed". S20 and S6 are not used on `origin/main` (S17 to S19, S1 to S5).

C11: VERIFIED at bfe1290. Driver's note "before first push at bfe1290: just check: pass"; `work/check-bfe1290.log` starts "check: format passed (0.4 s)" and ends "check: passed". CI run 51942669083, headSha bfe1290ac03f7ea640c1b49a3cbbdc5384f44491, conclusion success; `gh pr checks 832`: 18 pass, 10 skipping. No long gate in the project's rules.

No image captured or carried by the PR.
