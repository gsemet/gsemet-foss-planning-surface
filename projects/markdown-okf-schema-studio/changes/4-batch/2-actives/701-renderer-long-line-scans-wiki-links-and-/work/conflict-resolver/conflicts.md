# CR-701 rebase onto origin/main (056bb573)

result: done; one commit, f0e3e83b -> fc7213295bd4e2e8271b00b2494c8310c66be584, message kept, tree clean, not pushed
fast gate: `just check` (change-requests-lifecycle guideline): not run, the launch prompt forbids it
requirements log: `uv run --no-sync --group requirements python scripts/requirements_log.py --check requirements/tiers/log.md`: passed; not amended
open: none

## CHANGELOG.md, "Unreleased" (the only conflict)

- Both sides added an entry at the top: main the CR-698 one (feat, flowchart element pick), the branch the CR-701 one (perf, wiki links and citations).
- Choice: kept both unchanged, CR-701 above CR-698 (newest first, as the list is filled).
- The branch's other change in this file (end of the CR-693 entry shortened) applied by itself and is kept.

## requirements/tiers/log.md (merged without conflict)

- The added block is identical to the original commit's, above the CR-700 block under 2026-12-27; `git range-diff` shows no change to it.
- `git range-diff` shows one difference between the two commits: the CR-698 line as new context in CHANGELOG.md.
