Head: 119e9bba041d0c1469f5a27e99c0706f005a4296

Third pass at 119e9bba (rebased onto origin/main bf8979d; one commit added over 60a51cd).
1. Rebase left the CR's own files unchanged: `git diff 60a51cd HEAD --stat -- docs/web-board scripts justfile .agents AGENTS.md CONTRIBUTING.md docs/demo docs/web-board.md <the four cards> topics/verifier-before-after.md` prints nothing. So carried from 60a51cd: script output names (no-argument run writes the same names; `git ls-files docs/web-board | grep -c png` = 31), the 31 pictures (bytes identical, so the no-username/home-folder check of each kept image holds), the guideline text, AGENTS.md pane rule removal (`grep -c "no screenshot of the pane"` AGENTS.md 0, CONTRIBUTING.md 0), AGENTS.md line 428 cites the guideline.
2. Card lines at HEAD: qa-driver.md and demo-explorer.md each carry "taken as the project's screenshot guideline says"; investigator.md and pr-template.md point at the guideline too (`grep -o` on each).
3. Added commit: `git diff 60a51cd HEAD -- test_brief_bytes.py` raises qa-driver 3_400->3_500 and demo-explorer 2_900->3_000 and says why in the docstring (CR-598). I ran `pytest skills/chantier/scripts/cli/tests/test_brief_bytes.py -q`: 20 passed.
4. Posted PR body (`gh pr view 610 --json body`): SHAs read `bf8979d` (before) and `119e9bb` (after); caption true (config-pc.png main vs retaken; board code unchanged); Test plan Review line names 119e9bb. Both attachment links GET 200 image/png, 359147 and 270406 bytes = the committed before and after config-pc.png sizes. I opened both: only the demo project "shop-api", no username or home folder. Known gaps: VHS (by intent) and animated-pixel note.
5. Forge checks at 119e9bb (`gh pr checks 610`): just check x5 pass, eval-dry-run x2 pass, just scenario (ubuntu-latest) pass. Not mine to run; just check and the long gate not run by me.
No background task started; downloaded images removed from scratch.

VERIFIED
