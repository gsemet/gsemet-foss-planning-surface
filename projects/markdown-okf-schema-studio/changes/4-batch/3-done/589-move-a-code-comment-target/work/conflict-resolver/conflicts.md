# CR-589 conflicts

Rebase of `chantier/batch-14/cr-589-move-or-set-the-target-of-a-comment-on-a` (67983e2) onto `origin/main` (2a9a2de7, CR-586 merged). Not pushed.

## Hunks

Only `CHANGELOG.md` conflicted, once per commit. No other file conflicted.

1. `d9ee6014` -> `432a7853`, top of "Unreleased": the base added the CR-586 line where the branch added the CR-589 line. Kept both, CR-589 first (newest on top), then CR-586 (base text unchanged), then CR-588.
2. `67983e2d` -> `d21a4d4e`, same place: the commit adds ", PR #676" to the CR-589 line, next to the CR-586 line. Applied the suffix and kept the CR-586 line unchanged.

## Head

`d21a4d4e5a6ac02cfc1691a9dbf07672023e9210`, tree `a0fdf8ac8ea745253cef3ddcfc35d823933408b3`, working tree clean.

## Fast gate

`just --justfile <worktree>/justfile --working-directory <worktree> check`: exit 0, "check: passed", all 15 steps passed, no failing line (log: `check.log` in this folder).

Not run: `just security-scan` (not part of `just check`), so the `.secrets.baseline` finding that failed CI at 67983e2 is not checked here.
