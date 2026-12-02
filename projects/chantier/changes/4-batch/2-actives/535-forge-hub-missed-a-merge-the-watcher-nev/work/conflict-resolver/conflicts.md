# CR-535 conflict resolution

Rebase: `git -C <worktree> rebase --onto chantier/batch-33/cr-533-a-mini-status-at-each-wake-of-the-chief- a11c696f`
(replays only CR-535's own commit f5901816; CR-534's old a11c696f dropped, its rebased patch 9f87f438 is in the base).
New head: 6d3e09b9.

## Conflicts

- `skills/chantier/references/topics/watcher-lines.md`, lines 3-5. Base reworded the host row reference from
  "host row `run-watcher`" to "host row (`$CHANTIER host run-watcher`)" in the two existing bullets; CR-535 added the
  `watch: forge check: ...` bullet between them. Choice: base's wording for the two existing bullets, plus CR-535's new
  bullet unchanged between them. CRLF endings kept, no BOM (none before).

`watch_net.py` (new file) and the other 27 files applied with no conflict.

## Fast gate

`just check` in the worktree at 6d3e09b9: pass (3214 passed, 39 skipped; release-notes check ok). Log: work/scratch/rebase-check.log.
