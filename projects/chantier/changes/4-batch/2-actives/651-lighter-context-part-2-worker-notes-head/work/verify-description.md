# Description pass CR-651

VERIFIED
Head: 31dc1d648b873c6ea967e1c57778ba1de1e315ee

Judged at 31dc1d6: posted body of PR 684 (gh pr view 684 --json body) equals work/pr-body.md (diff: one trailing blank line only).
- Renders: sections, details fold, no images.
- Matches the diff (git diff <base>...HEAD --stat): the 8 cards, batch_status.py/declare (status <cr>), context_size.py, driver.py, driver_notes.py, docs/agents-and-models.md, tests; nothing unmentioned.
- Facts proven in verify.md claims 1-6; CI 8/8 and long gate scenario pass at 31dc1d6 (brief). Review: brief notes "r4 approved at c4d0f62, committed as 31dc1d6".
- No STALE, UNVERIFIED, issue: line needed.

Wording: Known gaps: "None known." -> (remove the section)
