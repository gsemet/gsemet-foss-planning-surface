# CR-668 description pass, failed items (PR 786 as reposted)

Result: VERIFIED. Claims A to D and the four wording lines of the first pass are settled in the posted body.
Head: d01ef9314e0552379b0850cefd3cf16953242557
open: none

## Posted text

Judged: d01ef93. `gh pr view 786 --json body,title,headRefOid,statusCheckRollup`: the body reads as `pr-body.md`; `headRefOid` is d01ef9314e0552379b0850cefd3cf16953242557 (unmoved); every check is success or skipped. `gh api repos/gsemet/markdown-okf-schema-studio/pulls/786` (full+json, `body_html`): headings, Mermaid block, table, the new "Autonomous decisions" list, `<details>` fold and eight checked boxes render. No image, so no look to make. No `STALE` mark.

## Claim A: the marker repair sentence. PASS

Judged: d01ef93. Posted: "the number of whole-document scans and comment listings it makes no longer grows with the threads (its time still does, see Known gaps)". The count: `verify.md` claim 4 and the REVIEW-055 verification note. The time growing: carried from d01ef93 first description pass: head unmoved (`verifier/repair-time-d01ef93.log`, 18 ms at 2 threads, 692 ms at 400, marker in a line).

## Claim B: the Local gates box. PASS

Judged: d01ef93. `just check` whole at 28e3441: `log CR-668` (`before first push at 28e3441: fnm exec -- just check: pass`), `check-28e3441d.log` line 39 `check: passed`. At d01ef93, CI `static` and `security` are success in `statusCheckRollup`; their lines (`check: release-notes-check passed`, `check-no-merge-commits: passed`, `detect-secrets 1.5.0: 7 high (new 0, ...)`) are carried from d01ef93 first description pass: head unmoved. The box no longer claims a `just check-secrets` run.

## Claim C: the body matches the diff. PASS

Judged: d01ef93. `git diff --stat origin/main...HEAD` (origin/main cba22ef): 8 files. `git diff origin/main...HEAD -- requirements CHANGELOG.md`: REVIEW-045 gains scenario S9 (and a verification note), REVIEW-055 gains a verification note only, `requirements/tiers/log.md` gains one dated entry, `CHANGELOG.md` gains one line under `## Unreleased`. `git diff ... -- test`: `@tests_req` markers REVIEW-045#S9, REVIEW-055#S2, REVIEW-045#S8. The two new boxes state these.

## Claim D: decisions. PASS

Judged: d01ef93. `02-answers.md`: the owner's words are "fix it tonight (identical output)"; covering `planMarkerRepair` was answered by the Chief of Staff. The posted "Autonomous decisions" bullet states that, and invents nothing.

## Wording lines of the first pass. Applied

Judged: d01ef93. Both "carried from `b003be3`" now give the reason; the tests box says which tests fail on the previous code; the per-Save figures equal the table of `verifier/evidence/before-after.md` (first of each three: 6118, 6176 before, 2612, 2534 after). The process-limit sentence: `preflight.log` `fail 5` = the JAR pipeline process test and four `cfmSpec` tests (the other listed entry, CR 617 cost, is a `todo` and is not counted); `unit-failed-rerun.log`: that test passes, `pass 13`, `fail 0`. No new wording line.
