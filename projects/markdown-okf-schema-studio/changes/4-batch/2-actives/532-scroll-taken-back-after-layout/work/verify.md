# Verify CR-532 (restack: a11aef25 -> 814dfd1c)

Head: 814dfd1c2d4808fc31b884c1c17a20cd93e120bb

`git rev-parse HEAD` in the CR worktree = 814dfd1c2d4808fc31b884c1c17a20cd93e120bb; `gh pr view 564 --json headRefOid` = same, draft, base main.
The previous judgment (VERIFIED at a11aef25 on origin/main 35b1e0dd) is kept in `verifier/verify-a11aef25-previous.md`.
The move: the CR's three commits were rebased onto the CR-533 branch (ee04d963, on CR-527). Method here: prove the CR's own diff is unchanged by the move, then re-run at the new head what the move could affect. Raw outputs: `work/verifier/evidence/`.

## 1. The CR's net change is identical before and after the move (judged at 814dfd1c)

Command: for each of the 12 files of `git diff --name-only ee04d963 814dfd1c`, compare the added/removed lines of `git diff 35b1e0dd a11aef25 -- <f>` with those of `git diff ee04d963 814dfd1c -- <f>` (md5 of the `^[+-]` lines).
Output: all 12 SAME (CHANGELOG.md, docs/scroll-anchoring.md, package.json, requirements/tiers/log.md, SwRS LIFE-108, SwRS LIFE-119, src/page/features/scrollCore.ts, test/build/test_workflows.py, test/page/chromiumPage.ts, frameReadsInChromium.test.ts, readerScrollInChromium.test.ts, runtimeScroll.test.ts). `git diff --stat ee04d963 814dfd1c`: 12 files, 660 insertions, 92 deletions, same as `git diff --stat 35b1e0dd a11aef25`.
The two conflicted files hold both sides: `git diff ee04d963 814dfd1c -- CHANGELOG.md requirements/tiers/log.md` adds only the CR-532 line and the CR-532 log entry (under the CR-527 entry, with the CR-526 entry after it); `grep "<<<<<<<\|>>>>>>>"` on both: no match.
`git diff --stat 35b1e0dd ee04d963 -- src/page/features/scrollCore.ts test/page/runtimeScroll.test.ts test/page/frameReadsInChromium.test.ts requirements/tiers/swrs/lifecycle-sync`: empty for those files; only `test/page/runtimeHarness.ts` (3 lines) changed on the stack below, not touched by the CR.

## 2. Chromium reader and clamp cases pass 10 of 10 at the head (judged at 814dfd1c)

`npm run compile` (tsc): exit 0. Then 10 times: `STUDIO_REQUIRE_CHROMIUM=1 node scripts/node-test.mjs breakout out/test/page/readerScrollInChromium.test.js`.
Output (`evidence/head-814dfd1-reader-10-runs.txt`): 10 lines `exit=0`, 10 `ℹ pass 2`, 10 `skipped 0`; each run `✔ a key scroll made after a height change and before its settling pass is kept and reported` and `✔ a clamp caused by a height change, with no reader input, is not reported and keeps the anchor`. Not skipped (STUDIO_REQUIRE_CHROMIUM=1).

## 3. Unit tests of the mark pass at the head (judged at 814dfd1c)

`node scripts/node-test.mjs unit out/test/page/runtimeScroll.test.js`: exit 0, `ℹ tests 59 / ℹ pass 59 / ℹ fail 0` (`evidence/unit-head-814dfd1.txt`). Passing by name: the wheel kept and reported; the mark that ends (reader input before the change leaves the anchor re-applied); each input marks and the keys on a button/summary/field do not; the key on a summary then a clamp stays the layout's; `a pending layout-induced scroll does not replace the reading anchor`; `a viewport resize fired before the scroll it accompanies does not pull the page back`; `P-08: layout triggers within one frame measure the page once`. `wc -l test/page/runtimeScroll.test.ts` = 1351 (under 1500).

## 4. The test fails on the code without the fix (carried from a11aef25: same sources)

carried from a11aef2: base 35b1e0dd, reader case fails 3 of 3 (`the page rests at the browser's position 725, not 164; 0 report(s)`), 3 unit tests fail. Reason it still holds: claim 1 shows `src/page/features/scrollCore.ts` and both test files have the same net change, and `scrollCore.ts` is not changed by the commits below it (empty `git diff --stat 35b1e0dd ee04d963` on it). Not re-run at 814dfd1c (a base worktree would need `just dev`; the sources are byte-identical in their changed lines).

## 5. Requirements, markers, docs (judged at 814dfd1c)

- `just requirements-lint`: exit 0; `0 indexes would change`, `0 files would change`, `main paths: 98 StRS checked, 641 SwRS citations, all valid`, `use case diagrams: 96 StRS checked, all parse`.
- Markers: `grep -n` shows `@tests_req SwRS-MDOKFSTUDIO-LIFE-119#S4` at `runtimeScroll.test.ts` l. 872 (the moved one) and the other S8 marker only at `test/page/lifeReq.requirements.test.ts:43`; `readerScrollInChromium.test.ts` l. 192 and 253 carry `LIFE-119#S4`; `@implements_req SwRS-MDOKFSTUDIO-LIFE-119` at `scrollCore.ts` l. 416 and 482. `READER_INPUT_MARK_MS = 400` at l. 30.
- `test:breakout` in package.json lists `out/test/page/readerScrollInChromium.test.js` (`grep -n`).
- LAYOUT-023: not in `git diff --stat ee04d963 814dfd1c` (only LIFE-108 and LIFE-119 under requirements).
- Spec items carried from a11aef25 (identical diff, claim 1): the S4 row split in two, LIFE-108 S1 row, `docs/scroll-anchoring.md` R6 sentence, CHANGELOG line, log entry, step 2 and step 3 evidence files in the CR's `evidence/`.

## 6. CI and the gate at the head (judged at 814dfd1c)

`gh pr checks 564`: `static pass 5m3s`, `static-windows pass 9m27s`, `visual pass 7m10s`, `visual-2 pass 8m19s`, `viewer-graph pass 2m2s`, `report pass`, `checks pass`; real-VS-Code jobs skipping (the spec: not needed).
Gate: `work/preflight-814dfd1.log` ends `ci-static: passed` / `preflight: visual, ... skipped on Windows` / `exit 0`; its first line is `rm -rf out .artifacts`, not a SHA, so the SHA of the pass rests on the file name and on the CI run above, not on the log's first line. I did not re-run `just preflight`.

## 7. The PR description (judged at 814dfd1c)

`gh pr view 564 --json body`: Summary, Deliverables, Changes, Impacts, Blast radius and Known gaps still match the change and claim 1 (no SHA in them). Only the Test plan names the old head `a11aef2`, in 4 lines:
- "New or changed tests ...: the Chromium reader case fails 10 of 10 on the base and passes 10 of 10 at a11aef2; 3 of the unit tests fail on the base (verified at a11aef2)"
- "Local gates: `just check` and `just preflight` (Windows static stage) at a11aef2, pass"
- "Review: inspector approved each round and the conflict move; verifier VERIFIED at a11aef2"
- "CI green: static, static-windows, visual, visual-2, viewer-graph, report pass at a11aef2"
To change to 814dfd1 (preflight, CI, verifier, and the 10 of 10 passes are now proved at that head). The PR's commit list also shows the CR-527/533 commits below it (a stack on its base), which is expected.

## Not run / notes

- No re-run of the base failure (claim 4), no real VS Code window (optional in the spec), no `just preflight` or `npm ci` (the brief).
- The rule choice note of the previous verify stands: the measured numbers favour (b), (a) is the flagged judgment; not a failure.

VERIFIED
