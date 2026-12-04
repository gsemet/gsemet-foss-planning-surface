# CR-545 conflicts: rebase of f5310375 onto origin/main a6e80842 (release 1.15.0)

Result: HEAD a37d67c55b5cff00337f531f5dbd44e429e9dcf1, one commit ahead of origin/main, no merge commit,
tree clean, not pushed.

## CHANGELOG.md (the only conflicted file, one hunk)

- main (HEAD side): the first 1.15.0 entry ends `(commit ee14d363, CR-543 comments-in-file, PR #606, issue #604)`.
- f5310375: the same line without the commit hash, followed by this change's two-line entry
  (CR-545 comment-images, PR #607, issue #604), placed in what was then the unreleased list.
- Choice: kept main's released line unchanged; moved the CR-545 entry, text unchanged, under `## Unreleased`.
  Against a6e80842, CHANGELOG.md only gains that entry and its blank line. No BOM before or after.

`git range-diff` of the old and new commit shows a difference in CHANGELOG.md only.

## Fast gate

Command, run in the worktree on a37d67c5: `just check`. Result: passed (every step passed, total wall
time 150.1 s; no failing lines).

`just dev` was not run: between the old and new base, package.json and package-lock.json change only the
version (1.14.1 to 1.15.0).

`just preflight` and `just security-scan` were not run. The CI security failure recorded in the brief for
head e315377 is therefore not checked by this gate.
