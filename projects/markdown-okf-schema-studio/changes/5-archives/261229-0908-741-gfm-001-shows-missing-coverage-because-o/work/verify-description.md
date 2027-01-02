# CR-741 Verifier: PR 880 description, pass after the rebase

Result: VERIFIED (the posted body).
Head: e642933050483540bbc573ee6f1d74752bb23589
open: none
Wording: 1 item, last section.

Scope: the posted body only. Judged: what changed since `work/scratch/pr-body.checked-1.md` (the last three Test plan boxes) and what the rebase onto b7b4044 makes the text owe (figures, Known gaps). The rest is carried from 903d814: text unchanged, patch identical (`verify.md`, range-diff).

## Posted body

PASS (e642933). `gh pr view 880 --json body --jq .body` diffed with `work/pr-body.md`: identical but for one trailing empty line. `work/pr-body.md` and `work/scratch/pr-body.checked-2.md` are identical. Headings, tables and lists only; no image, no fold, so no image to look at. It names no user or home folder. No `issue:` line in the CR's documents, so no ticket is owed. `gh pr view 880`: head e642933, base b7b4044, MERGEABLE CLEAN.

## Local gates box (unchecked)

PASS (e642933). "`just check` on this commit before its rebase ... not run again after the rebase".

- The run: `log CR-741` 03:20:20Z, "before first push at 903d814: just check: every step passed but unit (1 failure ...)"; 903d814 is this patch before the rebase.
- "1 of 2 isolated reruns passed, with all its file's tests": `log CR-741` 03:22:15Z, "failed in just check and in 1 of 2 isolated reruns"; the 03:20:20Z note's "file rerun passed 3/3" matches the file's 3 tests (`grep -c '^test('` gives 3).
- "added by the base pull request": `git log -S"<test name>"` on the file gives b7b40440 only, the base's head commit.
- "not run again": no later `just check` note in the log.

## Review box: "passed at e642933"

PASS (e642933). `log CR-741` 04:08:43Z: "move 903d814..e642933 (rebase) inspector approved at e642933050483540bbc573ee6f1d74752bb23589".

## CI box: "CI green at e642933 (the jobs a pull request runs)"

PASS (e642933). `gh pr view 880 --json statusCheckRollup`, run 52444603225 (headSha e642933, success): every job that ran is SUCCESS (static, static-unit, static-windows, static-windows-unit, security, visual-scope, viewer-graph, embed, visual 1 to 4, equality 1 to 4, report, checks); the others are SKIPPED.

## Known gaps

PASS (e642933).

- "did not pass whole": the 03:20:20Z note; no pass since. This is also the `UNVERIFIED` half of C8 in `verify.md`, which the body discloses here and in Local gates.
- "fails intermittently there": `git diff --stat b00798bb b7b4044` on the test file and `src/page/modules/widthMode.ts` is empty, so the rebase changed neither.
- "CI skips it for lack of Chromium": both unit reports of run 52444603225 (`work/scratch/art-static-unit-e642933/`, `art-windows-unit-e642933/`), `check/unit.log` line 8124: "# no Chromium can start here".

## Figures

PASS (e642933). "made on the base of this pull request" now holds: `verify.md` C1 measured the same figures on b7b4044 and e642933. The wording item of the earlier pass no longer applies.

## Wording

Wording: Test plan: "`just check` on this commit before its rebase onto the updated base" -> "`just check` at 903d814, this commit before its rebase onto the updated base"

The handoff tool flags a line naming a SHA outside the head's history (`log CR-741` 03:55:02Z). If the replacement is flagged, keep the posted text: the box is unchecked and already says which run it means.
