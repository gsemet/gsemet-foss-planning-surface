Head: 119e9bba041d0c1469f5a27e99c0706f005a4296

Description of PR 610 (`gh pr view 610 --json body,headRefOid`; headRefOid equals `git rev-parse HEAD` above), judged at 119e9bb.

- SHAs: `git cat-file -t 119e9bb` and `bf8979d` are both `commit`; `git merge-base --is-ancestor bf8979d HEAD` true; `origin/main` is bf8979d1 (the "before" base is right).
- Checked boxes: Review (r4 inspector at 285cc67, notes in the brief: "r4 approved at 285cc6729db5, committed as 119e9bba") true. Verified at 119e9bb: that is this pass. CI green: `gh pr checks 610` lists 8 jobs (5 `just check`, 2 `eval-dry-run`, `scenario` ubuntu), all pass.
- Attachment links: both `curl -sL` return 200. sha1 of the downloads equals `git show bf8979d:docs/web-board/config-pc.png` (before) and `git show 119e9bb:docs/web-board/config-pc.png` (after). Both images opened: no username or home folder. Downloads deleted.
- No username or home folder: `git diff origin/main HEAD | grep -iE 'gaeta|C:\\Users'` empty.
- Deliverables vs the diff: screenshots guideline file new and cited from AGENTS.md; `--out`, `--views`, `--checkout` in scripts/docs_screenshots.py; `docs-screenshots-pr` in justfile; plan_path replaced in the Home view; pane rule removed from AGENTS.md and CONTRIBUTING.md; cards (qa-driver, demo-explorer, investigator, pr-template, verifier-before-after) changed; 30 of 31 `docs/web-board/*.png` differ from main (panel-phone.png byte-identical, so "retaken" holds). The `docs/cr-lifecycle-simple.svg` before/after is named in the guideline (line 63), not in the diff, as the description says ("tried diagram capture").
- Known gaps: VHS UNVERIFIED and the animated-pixel note are consistent with the guideline; not re-run here. "Pair of runs byte-identical for config and editor" not re-run (carried from the Coder's evidence).
- Note: PR 610 is still a draft (`isDraft` true); the description does not claim otherwise.

Wording: none needed.

VERIFIED
