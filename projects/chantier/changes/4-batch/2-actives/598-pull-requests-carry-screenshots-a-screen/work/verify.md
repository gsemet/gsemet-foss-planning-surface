Head: 60a51cd6c689f5b30ed12df8bd9653d1f0493ea5

Second pass at 60a51cd6 (only change since 236b0cbc: `git diff 236b0cb HEAD --stat` = .agents/guidelines/screenshots.guidelines.md, 7+/6-).
1. Posted PR body (`gh pr view 610 --json body`, read at 60a51cd6): caption now reads "config-pc.png as committed on main (14a0a1f, before) and as retaken by the script (60a51cd, after). The board's own code does not change in this PR": PASS (truthful, was FAIL). Both attachment links unchanged from pass 1 (200 image/png, no username/home folder). Known gaps no longer has the "images render" UNVERIFIED; only VHS (by intent) and the animated-pixel note.
2. Guideline "How an image reaches a PR": PASS (was FAIL). `git diff 236b0cb HEAD` shows "Proved (2026-12-09, gh 2.103.3, PR 610)" with the attach result; `grep -n "UNVERIFIED\|Not proved"` on the file: no match.
3. Carried from 236b0cbc: docs-screenshots no-argument run writes the same 31 names (claim 4); no rule still asks the pane screenshot (claim 5, guideline hunk touches neither); every kept image free of username/home (claim 6). Reason: the only diff since is the guideline text above.
Forge checks at 60a51cd6: all 8 jobs pending at the time of reading (`gh pr checks 610`); not mine to run (CI). Not run: just check, long gate (separate). Known gap by intent: VHS not installed. No background task started.

VERIFIED
