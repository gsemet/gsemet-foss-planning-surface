# Move two table and code style SwRS to preview; record MDEXT-001 approval

Owner decisions, 2026-12-16 (answer "ok" to the CoS's two recommendations):

1. Move SwRS-MDOKFSTUDIO-GFM-004 (table tints) and SwRS-MDOKFSTUDIO-GFM-012 (dark code background setting) from scope `gfm` to scope `preview`, so `gfm` stays pure GFM. Keep ids stable or follow the project's id rules (see requirements guidelines and id-mapping); move markers and tests with them; run `just requirements-update`; dated entry in requirements/tiers/log.md.
2. The owner approves the reworded StRS-MDOKFSTUDIO-MDEXT-001 (Studio-only additions: legacy bold alert markers, coloured spans, checkboxes outside list items; merged in PR #713). Record the re-approval (approved_by, approved_at, verified) in the requirement file, with the owner's identity from the existing approval fields.

Queue after the requirements rewrite chain (CR-626, 622, 630, 624) so it does not collide with their files.
