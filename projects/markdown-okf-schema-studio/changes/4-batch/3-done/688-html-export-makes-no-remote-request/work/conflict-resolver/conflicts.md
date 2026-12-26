# CR-688 restack onto ae90f3a4 (CR-687's head)
result: rebase done, 015252db -> 42c6a97cf22ef7d6963840e6a62df838aa37e8e7, one commit, 0 merges, clean tree, not pushed
fast gate: the rules name none (the order excludes the whole `just check`; the PR CI is the gate)
checks: `uv run --no-sync --group requirements python scripts/requirements_log.py --check requirements/tiers/log.md`: passed
checks: `just requirements-ids-check origin/main`: passed (0 ids added, 14 refs compared)
tests: none run, the conflict touches none
open: none

## Hunks

### CHANGELOG.md, "## Unreleased" (conflict)
Both sides added a line at the top of the list: kept both, CR-688's above CR-687's (newest first).

### requirements/tiers/log.md (union merge, no conflict marker)
The blank line between CR-686's last bullet and CR-688's heading was dropped: added back.
CR-688's entry stays under the existing "## 2026-12-26" heading, after CR-686's; its own heading of that date is merged into it. Its text is unchanged, no entry duplicated.

## Other overlap
Only these two files changed both in 0a076aa7..ae90f3a4 and in CR-688's commit.
CR-687 changed src/core/security/incrementalSanitize.ts and CR-688 html-sanitizer.ts: different files, no text conflict, their combined behaviour was not tested locally.
