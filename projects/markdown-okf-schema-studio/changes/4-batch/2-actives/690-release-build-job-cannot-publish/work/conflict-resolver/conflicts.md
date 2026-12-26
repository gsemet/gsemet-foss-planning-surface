# CR-690 rebase onto 51eae1e4 (CR-692 head)
rebase: done before this role, no textual conflict; 23e0aba0 -> 51eae1e4, old head 6af9f9f8, amended head 0b8a79e9 (was f15f3269), not pushed
gate: the rules name none; ran `uv run --no-sync --group requirements python scripts/requirements_log.py --check requirements/tiers/log.md`: passed
gate: `just requirements-ids-check origin/main`: FAILED only on SwRS-MDOKFSTUDIO-DELIV-049 "also added by origin/chantier/batch-16/cr-690-... (6af9f9f8)", this branch's own pre-rebase pushed head
not run: `just check` (ordered not to)
open: none

## requirements/tiers/log.md (union merge damage, not a marked conflict)
- The blank line before the CR-690 heading, after CR-691's entry, was dropped. Restored that line only.
- No duplicated `###` heading. The lines added to the log equal those of 6af9f9f8 (10 added, 0 removed against the parent).
- The patch outside the log has the same stable patch-id as 6af9f9f8.

The one commit was amended on the order's explicit instruction, message unchanged (the card's "never commit" notwithstanding).
