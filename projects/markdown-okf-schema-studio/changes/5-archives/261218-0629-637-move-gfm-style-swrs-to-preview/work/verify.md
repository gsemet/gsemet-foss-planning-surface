# Verify CR-637
Result: VERIFIED. Pass: normal.
Head: 5c4b989f900b7dd488da65a65b949e22b37f2993
open: none

All claims judged at 5c4b989f (worktree head = PR #738 head).

1. Markers: `git grep -n "SwRS-MDOKFSTUDIO-GFM-004\|SwRS-MDOKFSTUDIO-GFM-012"` lists no source/test marker. Hits only: id-mapping-2026-12.{md,csv} tables, tiers/log.md, the two old files, generated derived_by/Links of StRS GFM-001 and PREVIEW-001, gfm/index.md, and the Supersedes lines of PREVIEW-076/077. All allowed. Pass.
2. Old files: `req_lifecycle: superseded`, `superseded_by` PREVIEW-076 / -077, `grep -c '^scenarios:'` = 0 on both. New files in swrs/preview, scope preview. `diff` of origin/main old vs new: only id, uuid, scope, supersedes, Links "Supersedes" differ (status/lifecycle unchanged in diff of body; derives_from, scenarios, body identical). Pass.
3. implemented_in_files/tested_in_files block of old (at origin/main) vs new: md5 equal for both pairs (0368f0c5..., bacdfa3d...). Pass.
4. Seventeen StRS (git diff -U0 each): only approved_at and verified.at change (plus generated derived_by line in PREVIEW-001; GFM-001 only gains a generated Links line). approved_by untouched. old -> new:
 MDEXT-001 2026-12-16T11:13:18+01:00 -> 2026-12-16T17:40:40+01:00
 EDIT-003/006/009/015 2026-12-16T19:22:24+01:00 -> 2026-12-17T22:30:00+01:00
 REVIEW-001/002/004/005 2026-12-16T21:32:58+01:00 -> 2026-12-17T22:30:00+01:00
 GFM-003 2026-12-16T11:13:18+01:00 -> 2026-12-17T22:30:00+01:00
 DIAG-001/002 2026-12-16T11:16:00+01:00 -> 2026-12-17T22:30:00+01:00
 PREVIEW-001/004/005, TABLE-001, TRUST-007 2026-12-16T15:07:40+01:00 -> 2026-12-17T22:30:00+01:00
 In each diff `verified.at` equals the new approved_at. Pass.
5. id-mapping md diff: only the first two open points, original sentence kept, "Resolved on 2026-12-16..." appended; third untouched. project.guidelines.md: only the preview row's Holds cell. scopes.ts: only the preview `holds`, still ends with a full stop. Both name the Studio's own styling, tints of a table. Pass.
6. `tsc -p .` exit 0, then `node --test out/test/site/requirementsViewer/*.test.js` (non-browser): tests 85, pass 85, fail 0 (scopes.test.js included). Pass.
7. `just requirements-lint` exit 0 (existing warnings only: 2 title/description warnings on EDIT-140, not this CR's). `just requirements-ids-check`: "passed (2 ids added, 83 refs compared)". Pass.
8. `uv run --no-sync python scripts/requirements_log.py --check requirements/tiers/log.md`: "requirements-log: passed". Entry under ## 2026-12-17 names GFM-001 and GFM-008 as left in gfm and the MDEXT-001 time source (request committed to planning surface). Pass.
9. `git log origin/main..HEAD`: one commit "docs: move the table tints and dark code SwRS to preview". Pass.
10. `gh pr checks 738`: static, static-windows, security, embed(see list), viewer-graph, visual 1-4, report, checks all pass; others skipping. The `just check` local run is the Driver's note (before first push at 5c4b989, unit stalled; browser-test failures explained), cited not rerun. PR body lists the seventeen StRS under "Approved requirements changed".

PR description (draft): renders; matches the diff; seventeen StRS listed; Known gaps named; Review box matches the Driver note (carried from 5c5ff38).
Wording: Test plan: "- [ ] Verified at `<sha7>`" / "- [ ] CI green at `<sha7>`" -> fill the SHA (5c4b989) and check once handback is done.
No images captured or carried.
