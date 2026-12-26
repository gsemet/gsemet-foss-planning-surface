# CR-697 rebase onto 66a49491 (CR-695 head)
Result: done, no textual conflict; one union-merge blank line restored. New head 6077b07816ed7a6954d1dc346e5fede48a002aef, not pushed.
Fast gate: `just check` (change-requests-lifecycle guideline) not run, on the order.
open: none

## requirements/tiers/log.md (merge=union)
- Defect: no blank line between CR-695's last bullet and the CR-697 heading.
- Choice: added that one line in the commit that adds the entry (4f0104a5 -> 174220b7), by an edit stop and `rebase --continue`. a54dba97 replayed as 6077b078. Both messages and author dates kept.
- Both entries kept, CR-697 below CR-695 under 2026-12-26. Against a54dba97 the whole tree differs by that line only; against 66a49491 log.md is 8 lines added, 0 removed; no duplicated heading, one "Reason: CR-697".

## Checks, at 6077b078
- `uv run --no-sync --group requirements python scripts/requirements_log.py --check requirements/tiers/log.md`: passed.
- `just requirements-ids-check origin/main`: passed (2 ids added, 24 refs compared); no id reported against faf5868e.
