# CR-588 rebase conflicts

Commit 7900b085 rebased onto 7fc12a6d (CR-587, over the CI shard commits). Result: 1f86b9f0.

## CONTRIBUTING.md, "`main` is protected" line (the one conflict)

- Base: "`just check` on Linux, macOS and Windows, the macOS and Windows checks each in two shards,
  and `just scenario` and `just eval-dry-run` on Linux".
- CR: "`just check` on Linux, macOS and Windows, `just scenario` on Linux, and `just eval-dry-run`
  on Linux and Windows".
- Choice: both. The base's words on the shards, then the CR's list: "(`just check` on Linux, macOS
  and Windows, the macOS and Windows checks each in two shards, `just scenario` on Linux, and
  `just eval-dry-run` on Linux and Windows) is green."

## .github/workflows/ci.yml (auto-merged, read whole)

- The base's `check` matrix and shard steps are kept; `eval-dry-run-windows` is added after
  `eval-dry-run`.
- The file parses as YAML; jobs: `check`, `scenario`, `eval-dry-run`, `eval-dry-run-windows`; the
  two dry-run jobs have identical steps. No change by hand. Not run on a GitHub runner.

## Fast gate

Command: `just check-changed chantier/batch-34/cr-587-leave-the-eval-dry-run-to-the-driver-s-p`
(in the worktree, after the rebase). Result: pass (ruff, mypy, lock, biome, 229 tests in 20 of 215
test files, release notes).
