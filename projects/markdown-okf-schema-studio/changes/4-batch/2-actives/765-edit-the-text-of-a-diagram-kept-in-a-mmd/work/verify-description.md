# CR-765 PR description check: VERIFIED (PR 938 as posted)

Head: 71296855b668fe88468bb2d061ff5dc6c4803773

open: none

## Checked

Judged at 7129685. The posted body (`gh pr view 938`: draft, open, base main, head 7129685) equals `work/pr-body.md`
(`diff` with trailing blank lines dropped: `BODY-SAME`); copy in `verifier/desc-body.md`. Scope: the failed item and
the six Wording lines of `verify.md`, and the images. The rest is carried from 7129685: same head, earlier full pass
of the description in `verify.md`.

- Failed item, Impacts: fixed. It now has a before (e4756f3) / after (7129685) table and the written result.
- Wording: 6 of 6 applied (user guide line in Changes; SHAs on the tests line; CI static jobs on the local gates line;
  Review with 7129685; CI green checked; real VS Code scenario checked).
- Renders: the HTML from the forge (`Accept: application/vnd.github.html+json`) has every section, the mermaid block,
  the table, three images and the task list.
- Images: the three raw URLs at 5729e01 answer 200 `image/png`; 5729e01 is the head of
  `chantier/batch-16/cr-765-edit-the-text-of-a-diagram-kept-in-a-mmd-assets`. Their SHA-256 equal those of
  `before-1-double-click.png`, `after-1-double-click.png` and `after-3-written.png` in `verifier/evidence/`
  (copies in `verifier/desc-images/`).
- Look, each of the three opened: a made-up "Pipeline" document and `flow.mmd`; no username, home folder or path.
  Before: box outlined with "Comment", no field. After: field with "Collect" selected. Written: box "Gather".
  Each matches its caption.
- Impacts sentences (VS Code only, comments hidden) match C10 of `verify.md` and `docs/user/mermaid.md` in the diff.
- Review box: `$CHANTIER log CR-765` has `r5 approved at d531ef4, committed as 7129685`.
- CI green box: `gh pr checks 938` at this head: every check that ran passes, the others are skipped.
- Real VS Code box: `gh run view 53157265542`: headSha 71296855b668fe88468bb2d061ff5dc6c4803773, `completed`,
  `success`, integration (1) to (3) and `gallery` among them (`toc-loop`, `release-check`, `tag-release`, `pages`,
  `release` skipped).
- No `STALE` mark, head not moved, no `issue:` line in the CR folder.

Nothing heavy was run; nothing was changed on the forge or in the worktree.
