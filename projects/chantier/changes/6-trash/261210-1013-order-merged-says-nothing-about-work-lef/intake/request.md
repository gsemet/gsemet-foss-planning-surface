# order merged says nothing about work left out of the merge

## Origin

From the batch-11 retro of the markdown-okf-schema-studio project on this surface (batch of 2026-11-27 to 2026-12-01, `projects/markdown-okf-schema-studio/changes/4-batch/retro.md` and `events.jsonl`). Filed on the owner's word of 2026-12-01, given in that project's Chief of Staff thread: « Euh du transfert lui les cr quand même ». The owner will grill it with chantier's Chief of Staff. Not grilled.

## What happened

CR-521 of that batch: PR 553 was marked ready during round 9 and merged at `31251f7`, whose last verdict was NOT VERIFIED; the round's document fixes stayed uncommitted in the worktree. `order merged` named none of it. The project had to open a follow-up change request.

## Read in the code (2026-12-01, `b600ec4f`; not run)

- `order merged` (`commands/orders_apply.py` `_merged`, then `rails_release.merge_done`) moves the CR to `3-done` and marks it merged. `commands/orders_merged.py` `check_merged` refuses only a cancelled CR and a release with open CRs: neither the worktree nor the verdict is read.
- The work is not lost: the batch's end cleanup removes worktrees without `--force` and prints why it kept one.

## Asked by the retro

`order merged` on a CR whose worktree is dirty, or whose last verdict is not VERIFIED, names what stayed out and files it as a follow-up inbox item. Whether the CLI files that item itself is for the grill.