# CR-681 restack onto CR-686 6ff9e4e

- result: rebase done, 2 of 2 commits (58536e0a, 96330d3b); new head 96330d3bfd1ee0f6d20efff48aad5ecb427dcd4e on 6ff9e4eb; old head 819fd0aa, old base 411c0a24; not pushed
- gate: `just --justfile <worktree>/justfile --working-directory <worktree> check-changed chantier/batch-37/cr-686-spec-writer-card-gives-the-summary-comma`
- gate result: pass (exit 0; 5192 passed, 39 skipped; release notes ok; no failing line)
- note: pushed head abae3052 is patch-identical to old head 819fd0aa (`git range-diff`), so replacing it drops nothing
- open: none

## CONSTITUTION.md, "`brief`", `newest@1` sentence (commit 2)

- base side (CR-677, 268ed758): "and the first record of a family is told to no one (no watcher, `chantier live` or web page shows it)".
- CR-681 side: keeps the older wording "not on the first record of a family" and appends the sentences on a CR whose Driver runs on another machine.
- choice: the base's newer CR-677 wording, then CR-681's appended sentences unchanged. Both intents kept.
- other files merged without conflict; `git range-diff` of the old and new series differs in this hunk and its context only.
