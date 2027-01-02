# CR-667 description check (PR 787, posted body)

Result: VERIFIED
Head: 3d2c2b1fd022832e1f45c5dca36d2712f74e62cf
Base: main
open: none

Judged: title and body as returned by `gh pr view 787` at 3d2c2b1. It is `work/pr-body.md` with the two image paths replaced by uploaded links. Code claims rest on `work/verify.md`; only what follows was checked anew.

## Renders: met

- 3d2c2b1: headings, both tables and the lists are well formed; no fold. The two image links answer 200 `image/png` (`curl -L` into `work/scratch/desc-img/`). Template sections are all present; one grade, "Grade: 1".

## Images: met

- 3d2c2b1: `sha256sum` of the posted images equals `verifier/evidence/before-comment-box.png` (33db156d) and `after-comment-box.png` (071b5cb6). Both opened: before shows `words` selected with the Comment button and no box; after shows the box quoting `words`. No user name or home path.

## Matches the diff: met (two wording points below)

- 3d2c2b1: `git diff origin/main...HEAD` holds `rawCopy.ts`, three requirements and `log.md`, one unit test, the new Chromium test file, `package.json`, `test_workflows.py`, `CHANGELOG.md`. Each body claim is in it. No `issue:` line, so no ticket verb is owed.
- Decisions: the two listed match `coder/r1.md` (raw copy named in the changelog, Known issue in REVIEW-046).

## Stated facts have proof: met

- Gesture table, rows 1 to 3, and "9 of 44 fail on d2b79f1, all pass": `verify.md`, `flow-base.log`, `flow-head.log`.
- Row 4, "the comment moves": `flow-base.log` posts 0 move, `flow-head.log` posts 1. That the host then moves it, new here: `node --import ./scripts/register-myst-patches.mjs verifier/probe-retarget.cjs .` -> `verifier/evidence/retarget-head.log`: 5 end-grip drags, among them a comment in the last paragraph of a page ending in a `% text` line, each `posted 1`, `host: moved`, no page error.
- "carried from 35b6721; since then only changelog lines changed": `git diff --stat 35b67216 3d2c2b1` -> `CHANGELOG.md` only.
- "`just check`, then audit, Sphinx contract, requirements report, security scan": `gates/stages.log`, each `STAGE rc=0`; the Driver's notes name 35b6721. `preflight` not finishing: `verify.md`.
- "`just requirements-update`" (checked box): `coder/r1.md`, `coder/r2.md`; the new test file is in the SwRS `tested_in_files`.
- "Review: approved at 3d2c2b1": log, "r3 inspector approved at 9baa3ef2...; committed as 3d2c2b1".
- "Verified at 3d2c2b1": log, `verdict result=VERIFIED head=3d2c2b1...`.
- "CI green at 3d2c2b1": `statusCheckRollup` of PR 787: every run `SUCCESS` or `SKIPPED` (real VS Code, release and pages jobs).

## Gaps stated: met

- Both Known gaps are those of `verify.md`; no `UNVERIFIED` claim, no uncaptured pair, no failed claim accepted.

## Wording (not part of the verdict)

Wording: Changes: "Requirements: the review and editing scenarios say a `% text` line changes neither the selection sent nor the raw copy; a known issue records the Save refusal listed below." -> "Requirements: a new review scenario says a `% text` line does not change the selection sent, and a note on the raw copy that the line does not stop it; the known issue about the box staying closed is removed, and a new one records the Save refusal listed below."
Wording: Changes: "" -> "`CHANGELOG.md`: besides its new line, the earlier performance line drops what it said about pages holding a `% comment` line."
