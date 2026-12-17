# Move two style SwRS to preview and record the owner's re-approvals

Keep the `gfm` scope pure GFM and record the owner's approvals given on 2026-12-17.

- Move SwRS-MDOKFSTUDIO-GFM-004 (table tints) and SwRS-MDOKFSTUDIO-GFM-012 (dark code background setting) from scope `gfm` to scope `preview`. Follow the project's id rules; move markers and tests with them.
- Record the owner's approval of the reworded StRS-MDOKFSTUDIO-MDEXT-001 (approved 2026-12-16).
- Record the owner's approval of the StRS changed by CR-622 and CR-630: StRS EDIT-003, 006, 009, 015 and REVIEW-001, 002, 004, 005 (approved 2026-12-17).
- Then `just requirements-update` and a dated entry in requirements/tiers/log.md.

Out of scope: wording changes. Order: after the requirements chain CR-624, 623, 625 (same files).
