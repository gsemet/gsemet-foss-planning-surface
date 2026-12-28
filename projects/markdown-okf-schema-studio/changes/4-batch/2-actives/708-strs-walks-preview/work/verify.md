# CR-708 verification (delta pass after restacks)

Result: VERIFIED
Head: 031d094587d1aa6fce9e2494eccacc6636b63bc0
open: none
Not run at this head: real VS Code (heavy CI); C6, C9 and C10 are carried from 5d1c302.

Base 94a63415. Last judged 5d1c302 on base 1b846272. PR 850 head is the same (`git ls-remote`, `git rev-parse HEAD`), tree clean.

## What the move changed

- `git range-diff 1b846272..5d1c302a 94a63415..031d0945`: the two fix commits are `=`; the walk commit and the CI limit commit were re-applied over conflicts.
- Patch ids of the CR's diff, old and new, are equal for `src`, `test/integration`, `test/session`, `test/core`, `test/host`, `test/shared`, `requirements/tiers/strs` and `requirements/tiers/swrs`. In `test/page` and `test/visual` the added and removed lines are equal (context moved).
- Changed: `test/walks/bench.ts` (merged with the base's bench), 8 walks of `preview.test.ts` adapted to it (003 S1, 005 S1, 005 S2, 008, 009, 010, 012, 013 S2), `ci.yml`, CHANGELOG and docs lists.

## Claims

`CR` is the CR folder. Logs and scripts in `CR/work/verifier/`, CI logs and artifacts in `CR/work/scratch/`.
Run here under the card's exception (the CR adds these checks): the preview walk file, and single walks under temporary breaks. No suite, gate or lint.
PR-text items of C4, C5, C6, C11, C13 and C17 are not judged.

C1 VERIFIED (031d0945). `node CR/work/verifier/count.mjs 94a63415 031d0945`:
- base: `preview StRS 18, paths 28, tested 2, accepted 1`; `without Tested by 52, without Accepted by 53`
- head: `tested 28, accepted 28`; `without Tested by 26, without Accepted by 26` (26 and 27 fewer)

C2 VERIFIED, carried from 5d1c302: the preview StRS files are identical (patch id) and count.mjs maps each of the 28 paths to the same "Tested by" and "Accepted by" files. The site was not rebuilt.

C3 VERIFIED (031d0945).
- Windows: compile, both bundles, then `STUDIO_REQUIRE_CHROMIUM=1 node scripts/node-test.mjs walks out/test/walks/preview.test.js` (walks-031d094.log): `tests 27, pass 27, fail 0, skipped 0`.
- Linux: `gh api .../actions/jobs/161692880380/logs` (visual-3, run 52283460884, head 031d0945): 27 `walk PREVIEW-` passed; all walks `tests 141, pass 141, fail 0, skipped 0`.
- `git grep walks -- package.json`: only the `test:walks` line.

C4 VERIFIED (031d0945), by sample.
- The 8 walks whose code changed, each broken again (`breaks3.mjs`, breaks3.log, breaks4.log); all 8 failed:
  003 S1 `waiting for Preview is stale`; 005 S1 `waiting for the reopened preview in Auto`; 005 S2 `waiting for a column of 600 px`;
  008 S1 `'cream' !== 'white'`; 009 S1 `'100' !== '110'`; 010 S1 `waiting for the rows to unroll once and roll up`;
  012 S1 only the first `apple` replaced; 013 S2 `waiting for a band of one line`.
- After: `restored and rebuilt`, `git status after: ""`. The background run of breaks3 was stopped at its 30 min limit during 013 S2 and left that one break in `pageSettings.ts`; I restored the file and ran 013 S2 again (breaks4.log).
- Carried from 5d1c302: the other 19 walks (code unchanged) and the two product-fix tests (sources and tests identical; they pass in `static-unit` at 031d0945).

C5 VERIFIED (031d0945). The same `git grep` patterns over `preview.test.ts`, `previewWalk.ts` and the four acceptance files: three hits, all real VS Code commands (`focusActiveEditorGroup`, `files.revert` twice). Simulated-event patterns over `preview.test.ts`: only Playwright locator `.click()`. The walk changes add no new input.

C6 VERIFIED, carried from 5d1c302: heavy run 52219585823 attempt 2 (`success`, 27 new acceptances named in the logs, job times 72 to 145 s). The CR's `test/integration` diff is identical.
- At 031d0945: the limits are the same (5 min job, 4 min test step; diagrams 12 and 7) and the matrix lists the 13 groups that have an acceptance file (`git ls-files`, `ci.yml` line 765).
- The base brought other groups' acceptances and one optional parameter in `acceptance/support.ts`; no heavy run has been made at this head.

C7 VERIFIED (031d0945 walk, acceptance carried from 5d1c302: identical). Walk 003 S1 passed on Windows and Linux, and fails when broken (C4).

C8 VERIFIED (031d0945 walk, acceptance carried from 5d1c302: identical). Walk 007 S2 code unchanged, passed on Windows and Linux.

C9 VERIFIED, carried from 5d1c302: export code and acceptance identical; the attached `preview-018-export.html` of run 52219585823 was searched then.

C10 VERIFIED, carried from 5d1c302: `test/integration` diff identical, earlier assertions and captures as judged.

C11 VERIFIED (031d0945). count.mjs: base `77 SwRS, 421 scenarios, with no test marker 92`; head `with no test marker 0`. Marker spot checks carried from 5d1c302 (SwRS diff identical).

C12 VERIFIED (031d0945).
- `static` job 161689092250 (static-031d094.log): `check: check-markers passed`, `check: requirements-lint passed`, `check: passed`. `static`, `static-unit`, `static-windows`, `static-windows-unit`, `security` pass.
- `git diff --stat 94a63415 031d0945 -- '*baseline*'`: only `marker-baseline.json`, one line.
- No long gate: `handoff CR-708` lists none in chantier.yaml or the project's rules.

C13 VERIFIED (031d0945). Run 52283460884: `completed success`, every job that ran `pass`. visual-3, the only job running walks: 11:43:30 to 11:49:58, 388 s, under 540 s. Longest preview walk 5.3 s (004 S2).

C14 VERIFIED (031d0945). `git diff --name-only 94a63415 031d0945 -- src`: `mystNormalize.ts`, `linkNavigation.ts`, `hostRequests.ts`, the three the amendment allows. `StRS with acceptance_exemption: true: 0`.

C15 VERIFIED (031d0945). `git diff --numstat ... requirements/tiers/strs`: only `StRS-MDOKFSTUDIO-PREVIEW-003.md` (5 and 5); count.mjs: only that StRS differs in written text. Built page carried from 5d1c302 (file identical).

C16 VERIFIED (031d0945). SwRS diff identical. `git grep 'lists its diagnostics' -- requirements`: only `id-mapping-2026-12.md:27`. `reports-static-attempt-1` of run 52283460884, `check/requirements-lint.log`: `751 requirements checked, 2 warnings`; no line names PREVIEW-008.

C17 VERIFIED (031d0945).
- `preview.test.ts` uses `openWindow` for the five paths; `git grep -i 'cursor|selection|visibleTextEditors|revealRange' -- test/walks/bench.ts`: no hit. `deleteTyped` is gone: 003 S1 uses the base's `replaceInEditor`, a document edit.
- Window diff: still `undo(file)` and `enableApplyEdit()`, each naming its real-window test.
- `git diff --numstat 94a63415 031d0945 -- test/host test/walks`: `openPreviews.test.ts` 105 added; `bench.ts` 32 and 17 (walk infrastructure, no assertion); no earlier walk file changed. All 141 walks and both unit jobs pass.

## Look

PR 850 body holds no image (searched). I captured none.

## Background tasks

The break run (stopped by its time limit), its re-run and two waits have ended. A process search for them finds nothing.
