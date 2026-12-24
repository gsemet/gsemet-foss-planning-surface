# CR-675 restack: 6cb2f625 (on 7d73b50f) to 7441aa37 (on cc2e3a2b)

rebase: done before this role, no conflict stop (rebased head 0a0bf182); not rebased again, not pushed
gate: `just check` at 7441aa37: passed, exit 0 (log: check.log)
log form: `uv run --no-sync --group requirements python scripts/requirements_log.py --check requirements/tiers/log.md`: passed
open: none

## requirements/tiers/log.md (no conflict marker: union merge)
The union merge dropped the blank line before "### A scroll the page makes on purpose ...". Restored it,
nothing else; both entries (CR-674 above, CR-675 below) are kept.

## Amend
The one commit was amended (`git commit --amend --no-edit`) on the launch note's order; the card says
"never commit". Added and removed lines of 7d73b50f..6cb2f625 and cc2e3a2b..7441aa37 are identical;
`git range-diff` differs in context lines only (package.json, log.md).
