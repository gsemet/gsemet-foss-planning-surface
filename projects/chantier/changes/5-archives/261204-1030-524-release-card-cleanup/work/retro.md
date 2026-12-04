# CR-524 release v0.16.0: retro

- [project] The release was prepared several times (renumbered bases, claims rewritten, folder renamed) while the owner's conditions on evals changed in notes over a spec of 2026-11-27: rewrite the release specification when the condition changes, and prepare the release only once its eval condition is settled.
- [project] The release CR joined while every request under it was unmerged, so `release go` refused the push and the first preparation was redone: start the release Driver once the stack below is merged, or once the order says it may push.
- [chantier] The brief's `drafts:` line still lists the drafts of the renamed folder `2026-12-02-v0.16.0`, which no longer exist: let a re-recorded draft replace the old one, or list only drafts whose file exists.
- [chantier] `release go` prints "(the release PR the release PR was merged)", the words doubled: fix the message in the CLI.
