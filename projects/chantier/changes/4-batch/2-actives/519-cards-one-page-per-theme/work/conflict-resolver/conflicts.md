# Conflicts: CR-519 rebased onto CR-518 (dc8ab041)

One conflicted file, one hunk: `docs/protective-rules.md`, section 1 table, rows P1/D1, B1, D2, R1, R2.

- Rows P1/D1, B1, D2, R1: kept CR-519's side (home links repointed from `-pN` pages to the joined pages, e.g. `topics/merge-words.md`, `topics/watcher-events.md`, `topics/release-chief.md`). CR-518/main did not change these rows' text.
- Row R2: kept main's new rule text ("A CR carrying the changes of a CR that left the batch (a release that was abandoned included) is not to be merged until they are out."). Its homes carry no `-pN` page, so CR-519's side had nothing to repoint there.

No whole side taken; no BOM (file starts `# P`); the working-tree file keeps its CRLF (autocrlf) as before. Rebase continued to its end: head cb81bc15, no merge commit, nothing pushed. `git grep` finds no `topics/*-pN.md` reference left.

Fast gate: `just check` (run from Bash, NO_COLOR unset) at cb81bc15: pass (3078 passed, 39 skipped; release-notes ok).
