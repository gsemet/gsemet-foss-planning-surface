# CR-764 rebase onto origin/main (25884c7ae)
result: done, new head 330db0976 (was 956b18921); not pushed
fast gate: `just check` (named in change-requests-lifecycle.guidelines.md) NOT RUN: the launching agent forbade it and any test run (memory very low)
log headings: `uv run --no-sync --group requirements python scripts/requirements_log.py requirements/tiers/log.md` -> "unchanged"
open: none

## CHANGELOG.md, `## Unreleased`
Both sides added lines after the CR-759 line. Kept all of them: first those of origin/main
(CR-758 one line, CR-762 two lines), then the two CR-764 lines. No line edited; no BOM, as before.
