# CR-703: description pass on PR 766, as reposted

Result: VERIFIED
Head: 8a783c2c4e3ba159ba10bf9b8d74b1089d465e90
Failed: none (D1 and the one Wording line of the previous pass are fixed).
Wording: none.
open: none

## D1: holds at 8a783c2

- Posted body (`gh pr view 766 --repo gsemet/chantier --json body,headRefOid`): equals
  `work/pr-body.md` (`diff --strip-trailing-cr`: only the newline `gh -q` adds); `headRefOid` is
  8a783c2c4e3ba159ba10bf9b8d74b1089d465e90, the worktree's `git rev-parse HEAD`.
- "Human decisions" now holds one sentence: the user added the change to the running work and left
  the questions of scope to an advisor. `cat 02-answers.md`, the user's line of 2026-12-28: "marked
  for the running batch from the Board, after their standing word that only impactful questions come
  to them, the rest settled with a Fable advisor."
- The three former bullets are under "Autonomous decisions" with their reason (not put to the user,
  settled with an advisor). `02-answers.md` has them under "Scope (Fable advisor, ...)" and "After
  the spec critic (settled by the Chief of Staff, ...)"; `chantier log CR-703` shows no answer of the
  user on this CR.

## Wording line: applied

- Deliverables now reads "Neither changes the batch's record; a direct batch keeps its own host."
  `git diff origin/main...HEAD`: `host_move.py` `starting_host` returns None in direct mode,
  `as_claimed` works on a copy, `docs/hosts.md`: "for a direct batch they keep the batch's".

## Carried, at 8a783c2

- `git diff --no-index work/scratch/pr-body.checked-1.md work/pr-body.md`: only the lines above
  changed. The rest of the body is carried from 8a783c2: same head, judged by the previous pass.
  The nested list under "Autonomous decisions" is indented two spaces and well formed.
