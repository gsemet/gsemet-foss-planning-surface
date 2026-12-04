# Retro points: batch-33, CR-524 (release v0.16.0)

- [chantier] The release CR took seven Release driver starts (leases 2 to 8): each approval, CI wait, merge and tag ends the Driver and starts a new one that reads the CR again; on a host that can resume a subagent, a release step resumes the same Driver.
  - evidence: events.jsonl 4405, 4426, 4450, 4461; cost of CR-524, $2.54 before this run and $6.22 or more after
  - home: help topic
  - count: 6 starts in this run
  - why not code: how a host resumes a Driver is a host row and the card
- [chantier] `note`, `log`, `handoff` and `asks` refuse `--epoch`, which the other steering commands require, so the Foreman got usage errors and one note was not recorded until run again: accept `--epoch` on every command a steering session runs.
  - evidence: CLI usage error "unrecognized arguments: --epoch 3" in this session
  - home: CLI
  - count: 4 calls on 2026-12-04
  - why not code: it is code
- [project] The release was prepared several times (renumbered bases, claims rewritten, folder renamed) while the owner's conditions on evals changed in notes over a spec of 2026-11-27: rewrite the release specification when the condition changes, and prepare the release only once its eval condition is settled.
- [project] The release CR joined while every request under it was unmerged, so `release go` refused the push and the first preparation was redone: start the release Driver once the stack below is merged, or once the order says it may push.
- [chantier] The brief's `drafts:` line still lists the drafts of the renamed folder `2026-12-02-v0.16.0`, which no longer exist: let a re-recorded draft replace the old one, or list only drafts whose file exists.
- [chantier] `release go` prints "(the release PR the release PR was merged)", the words doubled: fix the message in the CLI.
