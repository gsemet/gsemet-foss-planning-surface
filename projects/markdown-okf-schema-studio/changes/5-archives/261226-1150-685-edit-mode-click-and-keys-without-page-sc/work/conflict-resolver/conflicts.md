# CR-685 restack onto e8a3a292

result: done; f6405220 on 0a076aa7 is now 83f57f8f on e8a3a292 (8f463839, 83f57f8f), no merge commit, clean tree, not pushed.
fast gate: none named (no brief file at the path given); the prompt excludes `just check`.
checks: `uv run --no-sync --group requirements python scripts/requirements_log.py --check requirements/tiers/log.md`: passed.
checks: `just requirements-ids-check origin/main`: passed (0 ids added, 18 refs compared).
tests: none run; no conflict touched code.
open: none

## Commit 1 (d1e1501b, now 8f463839): CHANGELOG.md, "Unreleased"

Both sides added an entry at the top: CR-684 (base) and CR-685 (this commit). Kept both unchanged,
CR-685 above CR-684 (newest first). The file has no BOM, as before.

## requirements/tiers/log.md (union merge, no conflict)

The CR-685 entry is whole under `## 2026-12-26`, one blank line before `## 2026-12-25`; the entries
of the base are unchanged; no duplicate seen.

## Commit 2 (f6405220, now 83f57f8f)

Applied without conflict; `git range-diff` reports it identical to the old commit.
