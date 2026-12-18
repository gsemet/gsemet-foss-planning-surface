# CR-633 verification: NOT VERIFIED (code holds; requirement text and PR figures are wrong)
Head: 4a3c1f90f78e05763ea3bedbeaf4a02d9f94aa4e
Result: equality, counters, bars, handles, hints, dropdowns, registrations, sizes and CI hold at the head; three faults and three UNVERIFIED claims below.
- FAILED "6.2/PR table: before column": the final counter test at base 1e4a54f4 gives 120/420, 315/1,215, 1,698/4,473, not 66/216, 285/1,110, 1,632/4,182; the kept green log gives 14/208/114, not the 24/216/113 of the table.
- FAILED "3.7 REVIEW-044 S6 / WORK-015 S17 Verification text": names `window.__okfPlanVisit` (absent from src, test) and says the Chromium test counts the threads planned and "five counters"; it has four counters.
- FAILED "PR Impacts: six ordinary cases red": the kept defect log shows four failing cases (three "delete a block", one "ref role") and two suite lines.
- UNVERIFIED "6.3 red on the code before this step": the final tests need `contentChange` and the `planned` hook, absent at base; the kept red log is a round-1 simulated defect.
- UNVERIFIED "6.4 tabs and chips green before this step": `stateByPosition.test.ts` imports `contentChange`, absent at base; only dropdowns were run at base (green).
- UNVERIFIED "just requirements-update run, just check, just preflight": not run by me (CI `static` green at the head; the Driver's note: `just unit` alone, `just check` unit step killed at the 30 min limit).
- Wording: 6, in this file (section "Wording").
open: the three FAILED claims and three UNVERIFIED claims above.

## Method
Worktree head `4a3c1f90f78e05763ea3bedbeaf4a02d9f94aa4e` (`git rev-parse HEAD`, status clean). I ran `npm run compile`, `npm run bundle`, `npm run bundle:web-host` there, then only the test files this CR adds or the brief names (the CR adds the counter, thread, state tests and extends the delta test: the "way out" of the pass). Not run by me: the test suite, `just check`, `just preflight`, lint, types. Base: detached worktree of `1e4a54f4` (parent of the code commit `2a1edd78`) at `<worktree>/out/base-1e4a54f` (git-ignored `out/`), its sources compiled there, the page script built from its `src/`; `esbuild.mjs` fails at the end there (excalidraw fonts path under the nested folder) and the test needs only the page script, which the test builds itself. Logs, sanitised of the home folder: `work/verifier/evidence/`.

## 6.1 Equality: PASS at 4a3c1f90
- Command: `STUDIO_EQUALITY_SHARD=n STUDIO_REQUIRE_CHROMIUM=1 node scripts/node-test.mjs equality out/test/page/editEqualityInChromium.test.js out/test/host-web/editEqualityInChromium.test.js`, n = 1, 2, 3, after the bundles above.
- Output (evidence/equality-shard-1..3.log): shard 1 tests 128, pass 123, fail 0, todo 5; shard 2 tests 139, pass 123, fail 0, todo 16; shard 3 tests 89, pass 86, fail 0, todo 3; all three exit 0. The todo cases are those the starting head already marks (`editEquality*` files are not in `git diff origin/main...HEAD`).
- Deliberate defect (CR folder `evidence/deliberate-defect-equality-red.log`, judged at its own run, not re-run): failing cases are "delete a block (first)", "(middle)", "(last)" of the suite "blocks" and "delete a block (middle)" of "references: ref role". At the head these same cases pass in shard 1 and are not todo, so they are ordinary. Count is four cases, not six (FAILED above). The defect is not committed (`git diff origin/main...HEAD` holds no defect; the coder note says `inAdded` was reverted).

## 6.2 Counters: PASS at head, red at base with the final test
- Command at head: `STUDIO_REQUIRE_CHROMIUM=1 node scripts/node-test.mjs breakout out/test/page/editCostInChromium.test.js`: tests 2, pass 2, fail 0 (evidence/counter-test-on-head.log).
- One word, 250 / 1,000 blocks: changed 24 / 24, geometry 35 / 37 (5.4 %), queried 216 / 216, walked 113 / 113. All within 10 %. The test asserts the page height is unchanged.
- One added line, 250 / 1,000 blocks: changed 19 / 19 (limited); reported with no limit: geometry 57 / 134, queried 488 / 1,313, walked 793 / 1,693.
- Same test file copied unchanged to the base (evidence/counter-test-on-base-final-test.log): red, tests 2, fail 2. One word: 250 blocks changed 120, geometry 57, queried 315, walked 1,698; 1,000 blocks changed 420, geometry 132, queried 1,215, walked 4,473; assertion "changed: 120 for 250 blocks and 420 for 1,000". Added line: it fails first on "every blank-line block keeps its element" (4 !== 22). With that one assertion neutralised (evidence/counter-test-on-base-relaxed.log): changed 150 / 600, geometry 57 / 134, queried 328 / 1,303, walked 1,698 / 4,473, red on "changed: 150 for 250 blocks and 600 for 1,000".
- The PR table's before column (66/216, 285/1,110, 1,632/4,182) is not what the final test gives at base; the CR-folder `counter-test-red-on-base.log` shows exactly those figures (66/216 ...) and `counter-test-green-after.log` shows 14/208/114, both from the round-1 test (coder notes r2: "Round 1 gave changed 14 vs 14", blank-line blocks added after). Every counter is red at base with the final test, none equal before the step.
- Registrations: `package.json` `test:breakout` and `test/build/test_workflows.py` both add `editCostInChromium` and agree (`git diff origin/main...HEAD -- package.json test/build/test_workflows.py`; CI `static` green at the head runs the Python test).

## 6.3 Threads planned again
- Head: `node scripts/node-test.mjs unit out/test/page/modules/commentThreadsUpdate.test.js stateByPosition.test.js openDisclosures.test.js incomingChanges.test.js linkNavigation.test.js` (paths under `out/test/page/modules/`): tests 79, pass 79, fail 0 (evidence/unit-6.3-6.5-head.log). It has 13 new tests for both passes: far patch, same block, quote, moved lines, new/changed/deleted thread, anchor, target, orphaned, document markers, shared text, whole-content thread, fresh-render equality.
- Base: the test file does not compile against `1e4a54f4` (`Cannot find module .../contentChange`, `planned` not in the hooks type), so red on the real base cannot be shown by running it. The kept `planned-threads-test-red-when-every-thread-is-planned.log` is a simulated "plan every thread" run of the round-1 file (tests 32, fail 6): UNVERIFIED as red on the code before the step.

## 6.4 State kept by position
- Tabs and chips: `stateByPosition.test.ts` 5 tests, green at the head (included in the 79 above). Dropdowns: `contentPatchDeltaInChromium.test.js` has 5 cases "the open dropdowns ... same by a delta and by the whole content" (paragraph above, between, dropdown added above, first taken out, added at the end), plus `openDisclosures.test.ts` 3 tests.
- `contentPatchDeltaInChromium.test.js` at head: tests 20, pass 20; the same file at base `1e4a54f4`: tests 20, pass 20 (evidence/delta-chromium-head-and-base.log). So the dropdown state is green before and after.
- Tabs and chips before the step: the file imports the new `contentChange`; not runnable at base: UNVERIFIED.

## 6.5 Bars, handles, link hints, incoming changes: PASS at head
- Chromium `contentPatchDeltaInChromium.test.js` (20 pass): 4 cases "the bars and the handles act on the right blocks and lines after a delta" (block added above list and table, removed above, added between, two sections moved) and 2 on link hints ("a link a delta patch makes has the hint the host gave its target", and after a refused delta). These also pass at base: they are regression guards, not red tests.
- `incomingChanges.test.ts`: 3 "CR 633" tests (patch that made a block marks it and queries nothing; mark of a removed block dropped and same ranges change nothing; other ranges or moved lines give a full render's marks). `linkNavigation.test.ts`: 2 tests (rescan observes added blocks' links; known hint for a target another link has). All in the 79 pass.

## 6.6 CI duration (gh run view, startedAt to completedAt)
| Job | main run 50164938193 at 1e4a54f4 (starting head) | PR run 50190391754 at 4a3c1f90 (final head) |
| --- | --- | --- |
| visual | 21:44:48 to 21:50:18 = 5 min 30 s | 00:14:10 to 00:19:49 = 5 min 39 s |
| visual-2 | 21:45:01 to 21:55:56 = 10 min 55 s | 00:14:10 to 00:26:58 = 12 min 48 s |
| visual-3 | 21:44:45 to 21:57:02 = 12 min 17 s | 00:14:26 to 00:24:36 = 10 min 10 s |
| visual-4 | 21:44:45 to 21:57:00 = 12 min 15 s | 00:14:15 to 00:29:22 = 15 min 07 s |
- `visual` (the job that runs `test:breakout`, hence the new test): 5 min 39 s at the head, under the 7 min 30 s line; +9 s on main. `.github/` and `justfile` are not in the diff, so no timeout is raised (the four visual jobs have `timeout-minutes: 20` in `.github/workflows/ci.yml`, not the 15 the spec names). The PR body's UNVERIFIED line on this can be replaced by these figures. `visual-4` grew by 2 min 52 s over the main run and `visual-2` by 1 min 53 s; `visual-3` fell by 2 min 07 s: the jobs share runners, so I judge these as shard noise, not a figure of this CR (the CR adds Chromium tests to `visual` only).
- Forge check list at the head (`gh pr checks 739`): every non-skipped job pass; heavy run 50192161266 (`workflow_dispatch`, same head) concluded success, jobs `integration (1..3)`, `perf`, `stress (1, 2)`, `acceptance` success, only release jobs skipped.

## (d) Rules of section 4
- Files: largest changed `src` file `src/page/modules/commentThreads.ts` 707 lines (<800; spec said 694 before); `src/page/features/tableRowMove.ts` is not changed; largest changed test file `test/build/test_workflows.py` 1,500 lines, equal to its size on `origin/main` (1,500, one line changed); the largest test file added or extended is `commentThreadsUpdate.test.ts` at 607.
- `git diff origin/main...HEAD --stat -- test/shared/perfKpi.ts skills package-lock.json uv.lock pyproject.toml`: empty (no maximum raised, no skills change, no dependency or lock change). The `package.json` diff is the `test:breakout` line only.
- CHANGELOG: one line under Unreleased ends "(CR-633 page-touches-only-changed-blocks, PR #739)" and makes no claim of speed or memory.
- REVIEW-044: Known issue 1 replaced, Known issue 2 corrected, S6 added, `requirements/tiers/log.md` dated entry added. WORK-015 S17 added. Fault: the S6 "Method" says "a hook that counts the threads a plan visits (`window.__okfPlanVisit`)" and that `editCostInChromium.test.ts` "counts the threads planned"; `git grep __okfPlanVisit -- src test` is empty, the counter test has four counters (`changed, geometry, queried, walked`), and the threads planned are counted by the `planned` hook in `commentThreadsUpdate.test.ts`. WORK-015 S17 and `log.md` say "five counters and the planned threads". REVIEW-009, -046, -047 and MDEXT-005 are not in the diff, `log.md` says they were read and hold.
- No test weakened: the removed lines of `git diff origin/main...HEAD -U0 -- test` are the `test_workflows.py` list and the `page()` helper of `commentThreadsUpdate.test.ts` (signature and `window` literal extended, hook added).

## Gates
- Gate: no long gate pass is recorded in the brief at this head (gates before handback unchecked); not run by me.
- The Driver's note: "before first push at 4a3c1f9: just check steps pass except unit killed at 30 min limit; just unit alone: pass (exit 0)": cited, not re-run. Coder note: `mermaidCompact` flaky in 2 of 7 runs, unknown cause; not seen in the CI run at the head.

## PR body checked against the diff and the proofs
- Claim "after" column 24/24, 216/216, 113/113: proved (6.2).
- Claim "before" column and "figures come from evidence/..." : FAILED (6.2).
- Claim "six ordinary cases": FAILED (6.1: four).
- Claim "no reference image changed": no file under `test/visual/` in the diff (`git diff origin/main...HEAD --stat`): proved.
- Claim "Review approved" box: unchecked, none claimed. Claim in Known gaps "20 % margin ... not verified": kept as a gap, correct.
- Row label "Nodes the planning of threads visits": the counter is the nodes any page script walks under the content (`walked`), not only the planning; see Wording.

## Wording
- Wording: Deliverables: "The figures come from `evidence/counter-test-red-on-base.log` and `evidence/counter-test-green-after.log`. The "before" column is re-measured by the Verifier at the base." -> "" (internal path, role as doer; replace the before column with 120 / 420, 315 / 1,215, 1,698 / 4,473 of the final test)
- Wording: Deliverables: "Nodes the planning of threads visits" -> "Nodes the page walks under the content"
- Wording: Impacts: "one deliberate defect turns six ordinary cases red: `evidence/deliberate-defect-equality-red.log`" -> "one deliberate defect turns four ordinary cases red"
- Wording: Test plan: "(red outputs in `evidence/`)" -> ""
- Wording: Known gaps: "**UNVERIFIED:** the duration of the CI job `visual` against the 7 min 30 s line, until CI has run at the final head." -> "The CI job `visual` took 5 min 39 s at the final head, under the 7 min 30 s line."
- Wording: Test plan: "- [ ] Local gates at `<sha7>`:" -> "- [ ] Local gates at 4a3c1f9: ..." (placeholder `<sha7>` left in three boxes, an empty gate line)
