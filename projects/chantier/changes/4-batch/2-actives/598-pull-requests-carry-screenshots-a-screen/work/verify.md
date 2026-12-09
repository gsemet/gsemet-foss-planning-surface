Head: 236b0cbc7a650ef5e6e0d523b0560fa6e7e89d45

Claims judged at 236b0cbc:
1. PR body carries before/after of config-pc.png as user-attachments links: PASS. `gh pr view 610 --json body` shows both links; curl of each returns 200 image/png (1400x1500). Both read and rendered (evidence/pr/before.png, after.png): no username or home folder; paths are fictional (shop-api).
2. The "before" is a capture of the base: FAIL. evidence/pr/before.png md5 35a3ba14... equals `git show 14a0a1f:docs/web-board/config-pc.png` (the stale committed docs image, older UI: "Starts as" column, "Inbox/Notifications" differences); after.png md5 e68150ae... equals docs/web-board/config-pc.png at head. My real capture on a detached worktree at origin/main (14a0a1f4) and at head: `just docs-screenshots-pr <out> <checkout> config,editor`, 4 files each (config-pc, config-phone, editor-pc, editor-phone), identical names, md5 of all 4 identical between before and after (config-pc e68150ae...). So the board does not change in this PR; the posted pair shows the docs file refresh, captioned as a base/head board before/after. Misleading caption; reword ("docs image before/after the retake") or post a true capture pair.
3. Guideline "How an image reaches a PR": FAIL. It still says "Not proved: that an image really renders ... the Driver proves it on the first PR" and the PR's Known gaps still say "UNVERIFIED: that the attached images render". Fact: `gh pr edit --attach` produced links that render (this run, curl 200 image/png, images viewed). Driver must write the result back (gh 2.103.3, proved on PR #610) and clear the Known gap.
4. `just docs-screenshots` no argument writes the same 31 names: PASS. In a throwaway detached worktree at head: 31 "wrote", `ls docs/web-board/*.png` == `git ls-files docs/web-board` names (SAMENAMES); 3 files differ in bytes (costs-pc, home-pc, project-pc: the known animated-pixel note). PR worktree status clean.
5. No rule still asks the pane screenshot from a real session as chantier's own: PASS. git grep in AGENTS.md, CONTRIBUTING.md (line 325 now says no screenshot of the pane is taken), skills/chantier/references, .agents: only AGENTS.md:427 citing the guideline. Hits remain only in old release notes and evals/results (history).
6. Every image kept: no username/home folder: PASS. Opened config pr before/after, after/editor-pc, after/editor-phone.
Known gaps by intent accepted: VHS not installed; mod pane no screenshot.
Throwaway base worktree removed; no background task started.
Not run: just check, long gate (separate).

NOT VERIFIED
