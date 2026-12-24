# CR-663 description pass (PR 703 as posted)

Result: VERIFIED
Head: 50db1c3cbf215b74339f7e7fc530338cce27c5a1
open: none
Scope: what changed since the last check (`pr-body.checked-2.md`) and what round 2 makes the text
owe. The rest is carried from 0a63aab: clean rebases and one test-figure commit (`verify.md` D1).

## 1. Posted body, head, rendering

SHA 50db1c3cbf215b74339f7e7fc530338cce27c5a1.

- `gh api repos/gsemet/chantier/pulls/703 --jq .body` against `work/pr-body.md`: equal but for one
  trailing newline of the output; `scratch/pr-body.checked-3.md` equals the file.
- `gh pr view 703`: open, draft, head 50db1c3, base CR-660's branch, title
  `fix(release): check before the bump, and never bump twice`. Worktree HEAD the same, clean.
- `body_html` (full+json): headings, lists, the fold and the task list render; no image.
- `git diff --stat 48bf917...HEAD`: 8 files, each covered by "Changes" (the two other test files
  under "and the tests").

## 2. The changed lines have their proof

SHA 50db1c3cbf215b74339f7e7fc530338cce27c5a1.

- Changes, `REFERENCES_TOTAL` 723,000 and 722,908 bytes: `verify.md` D1 and D3.
- Local gates: the project's rules make the PR's CI the pre-push gate.
- Evidence: before on base 40216bd, after at 3def993 (`verifier/evidence/before-after.md`), carried
  by clean rebases and the figure commit (`verify.md` D1).
- Review: log `r2 inspector approved at 181a0fa, committed as 50db1c3`; `inspector-r2.json` APPROVE.
- Verified: log `verdict result=VERIFIED head=50db1c3`; `verify.md` `Head:` names it.
- CI green: `gh pr checks 703` -> 8 `pass` (5 `just check`, 2 `just eval-dry-run`, 1
  `just scenario`), run 51492597708, whose `head_sha` is 50db1c3, completed, success.
- "stacked on CR-660's branch": the base above.

## 3. No gap or decision left out by round 2

SHA 50db1c3cbf215b74339f7e7fc530338cce27c5a1.

- `work/r2.md`: one fix, the figure, listed under "Changes"; `open: none`.
- `inspector-r2.json`'s two minor points and `coder/r1.md`'s two open points are the first two
  "Known gaps".
- The last "Known gaps" line holds: the log has no gate entry. `gh pr list --base <this branch>`
  now lists PR 705, stacked on this one; the line does not claim otherwise.
- No `issue:` line in the specification, no `UNVERIFIED` claim, no `STALE` mark.

The Evidence and Review lines name no earlier SHA; they give the reason. Left as posted: the SHAs
were dropped because they are not in the branch's history (log, `ship` `off=`). No Wording line.
