# Conflicts, CR-533 rebase on origin/main abd7bc9c

Old head e7e1ec1d, new head ff5ad30d (one commit, no merge commit).

## requirements/tiers/log.md (one hunk)

Both sides added a dated entry under `## 2026-12-01`: main's CR-531 entry, this CR's CR-533 entry.
Choice: keep both, unedited. The log is newest first (CR-531 sits above CR-526), so the CR-533 entry goes on top, then CR-531, then CR-526. No BOM before or after; line endings unchanged.

## Merged cleanly

pyproject.toml, uv.lock: `uv lock --check` passes (59 packages resolved).

## Generated blocks

`just requirements-update`: 0 indexes, 0 projections updated, nothing to commit.

## Fast gate

Command as run: `just check` in the worktree after the rebase. Result: exit 0, no failing lines (okfreq W2 warnings only, as before the rebase; coverage, main-paths and diagram checks pass).
Also `just check-no-merge-commits`: passed (1 commit since origin/main).
