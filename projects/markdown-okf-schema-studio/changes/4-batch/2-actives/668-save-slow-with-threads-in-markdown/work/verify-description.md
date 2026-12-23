# CR-668 description pass (PR 786 as posted)

Result: NOT VERIFIED. The code verdict of `verify.md` is unchanged; only the posted body fails.
Head: d01ef9314e0552379b0850cefd3cf16953242557
Failed: claim A (Deliverables): "its cost no longer grows with the threads" is false for time.
Failed: claim B (Test plan, Local gates): no record that `just check-secrets` passed at d01ef93.
Failed: claim C (diff): the requirements change is not mentioned.
Failed: claim D (decisions): a scope decision taken without the owner is not listed.
open: A, B, C, D

## Claim A: "so its cost no longer grows with the threads for a marker in the middle of a line, alone above a paragraph line, or around a whole block". FAIL

Judged: d01ef93 (compiled output of the unchanged sources).
Command, from the worktree: `node --import ./scripts/register-myst-patches.mjs <work>/scratch/verifier-repair-time.js <worktree>` (document of 2,000,000 characters, read made before timing, 5 runs; log `verifier/repair-time-d01ef93.log`).

| `planMarkerRepair`, median | 2 threads | 100 threads | 400 threads |
| --- | --- | --- | --- |
| in a line | 18 ms | 181 ms | 692 ms |
| alone above a paragraph line | 16 ms | 262 ms | 993 ms |
| whole block | 16 ms | 259 ms | 990 ms |

The time grows with the threads in all three places. What `verify.md` claim 4 and the REVIEW-055 verification note prove is the count of whole-document scans and comment listings, not the cost. The second Known gaps bullet says time is still spent once per thread.

Replace the sentence with: "The marker repair that runs when the source file is saved now shares them too: for a marker in the middle of a line, alone above a paragraph line, or around a whole block, the number of whole-document scans and comment listings it makes no longer grows with the threads (its time still does, see Known gaps)."

## Claim B: checked box "`just release-notes-check`, `just check-no-merge-commits` and `just check-secrets` passed at `d01ef93`". FAIL

Judged: d01ef93.

- No record of `just check-secrets` at d01ef93: `log CR-668` has no note of it, `verify.md` does not name it, the only mentions in `work/` are the Coder's (rounds 1 and 2, earlier trees). The worktree's `out/reports/check/detect-secrets.json` was rewritten after the commit, but it holds no pass or fail line.
- `release-notes-check` and `check-no-merge-commits` pass at d01ef93 in CI, job `static` (`gh run view --job 158533031204 --log`): `check-no-merge-commits: passed (4 commits since origin/main, no merge commit)`, `check: release-notes-check passed (0.5 s)`, `ci-static: passed`.
- Job `security` (158533031178) ran the same scanner, not the recipe: `detect-secrets 1.5.0: 7 high (new 0, allowed 7, stale allowances 0)`, `ci-security: passed`.
- "`just check` passed whole on the first two commits": proven at 28e3441 (`log CR-668`: `before first push at 28e3441: fnm exec -- just check: pass`; `check-28e3441d.log`, `check: passed`).

Replace the box with: "- [x] Local gates: `just check` passed whole at `28e3441`, before the branch was moved onto the current base. At `d01ef93`, CI passed `just release-notes-check`, `just check-no-merge-commits` and the detect-secrets scan (0 new findings)." (Or record a `just check-secrets` pass at d01ef93 and keep the text.)

## Claim C: the body matches the diff. FAIL

Judged: d01ef93. `git diff --stat origin/main...HEAD`: 8 files; among them `requirements/tiers/log.md` (+8), `SwRS-MDOKFSTUDIO-REVIEW-045.md` (+10, one new scenario), `SwRS-MDOKFSTUDIO-REVIEW-055.md` (+2). The body mentions no requirement; the template's `Requirements:` and `Changelog:` boxes are gone. Proof of the facts to add: `verify.md` claim 4, and CI `static` passed at d01ef93 (it runs `requirements-lint`).

Add to Test plan: "- [x] Requirements: one scenario added for reading threads from the source, a verification note on the marker repair, a log entry; markers in the new tests" and "- [x] Changelog: one line under `## Unreleased`".

## Claim D: decisions are all there. FAIL

Judged: d01ef93. `02-answers.md`: the owner's answer is "fix it tonight (identical output)"; covering `planMarkerRepair` was answered separately, by an agent, on an open question. The body has no "Autonomous decisions" section (pull request guideline, "PR body for an external reader").

Add: "## Autonomous decisions" then "- The marker repair that runs on save was included in the change, with identical output, without asking the owner."

## Held

Judged: d01ef93.

- Posted body: `gh pr view 786 --json body` equals `pr-body.md` (one trailing newline apart). `body_html` renders: headings, Mermaid block, table, `<details>` fold, task list. No image, so no look to make. No `STALE` mark; head unmoved (`headRefOid` d01ef93).
- Figures 5046 ms and 1531 ms: `verify.md` claim 5 and `verifier/evidence/before-after.md`. Replica sentence: same file. Comments file of the performance campaign: `test/integration/perfComplex.ts:611`.
- "Nothing else changes": `verify.md` claim 2. Cost test figures: claim 1. Changes bullets: match the diff.
- Known gaps, first bullet: claim 4. Line ends: `ownLine` (`inFileStart.ts:68`, `lastIndexOf`) is called per thread (`inFileSource.ts:316`). Preflight: `preflight.log` (`release-tests FAILED`, `unit FAILED`), `release-tests-rerun.log` (`Cannot open shim file for read`), four `out/embed/host/ is not built` failures.
- Review: `log CR-668`, delta approved at d01ef93. Verified: code verdict at d01ef93. CI green: `statusCheckRollup` all success or skipped. No `issue:` line, so no ticket to name.

## Wording

Wording: Test plan: "New or changed tests (they fail on the previous code): at `d01ef93` against `cba22ef` (carried from `b003be3`)" -> "New or changed tests: the two cost tests fail on the previous code, the equal-results test passes on both; at `d01ef93` against `cba22ef` (carried from `b003be3`: only the changelog line moved)"
Wording: Test plan: "Evidence: before at `cba22ef`, after at `d01ef93` (carried from `b003be3`)" -> "Evidence: before at `cba22ef`, after at `d01ef93` (carried from `b003be3`: only the changelog line moved)"
Wording: Known gaps: "and four tests lacked a host bundle the preflight run does not build." -> "four tests lacked a host bundle the preflight run does not build, and one process-limit test failed once and passed when run again."
Wording: Deliverables: "" -> "Each Save, before: 6118, 5033, 5058 and 6176, 5030, 4909 ms; after: 2612, 1531, 1493 and 2534, 1530, 1526 ms (the first of each three is the first Save of a session)." (the specification asks for every figure; source `verifier/evidence/before-after.md`)
