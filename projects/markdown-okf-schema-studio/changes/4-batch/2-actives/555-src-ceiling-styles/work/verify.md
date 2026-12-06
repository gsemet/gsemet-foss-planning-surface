# Verify CR-555

Head: 7b5f1c8b822e3824114a86489e2ab42b56884ce4

All claims judged at 7b5f1c8b (PR 619 head confirmed by `gh pr view 619 --json headRefOid`; draft).

1. Same output (7b5f1c8b vs base 439ecb28). Base in a detached worktree (node_modules junction to the head's), both compiled with `node node_modules/typescript/bin/tsc -p .` (exit 0), then `node work/scratch/hash.js <root>`:
   PREVIEW_THEME_CSS 217158 f82c71fb2f7fc8248a5584dcdefcd28aaa80992b2b6353b4508203459d6ac788
   EDIT_MODE_CSS 21438 8c0033986edd88bd2c4b0fd4bfdeb1d40349cebeda25f0dcffc6708fcff5f2c6
   EDIT_PALETTE_CSS 21902 440638a4399685fe462e5d595598cb67f7460930c28c4287b42cdb13ca2f77a0
   COMMENT_CSS 25817 9b22f4985333e615d25b0c69075c6473edea8a7c918b4ce7d823103f1a0f7d88
   The BASE and HEAD outputs are identical line for line, and match the PR body. PASS.
2. `just check-limits`: "check-limits: passed (1529 files, 0 on the size baseline)". `wc -l`: editMode 511, editPalette 395, comment 293, tableEdit 303, palettePicker 247, palettePanel 193, incomingChange 190, reviewComment 317: matches the PR body table. PASS.
3. Markers: tableEditStyles.ts has TABLE-006/048/064/048 directly above CELL_EDITOR_CSS, TABLE_MENU_CSS, TABLE_MENU_STUCK_CSS, TABLE_MENU_BUTTONS_CSS; editPaletteStyles.ts has PALETTE-021 above PALETTE_BAR_CSS and PALETTE-252 above PALETTE_SLASH_MENU_CSS; incomingChangeStyles.ts REVIEW-220/221/222 above COMMENT_INCOMING_CHANGE_CSS; reviewCommentStyles.ts REVIEW-002 and REVIEW-028 above COMMENT_REVIEW_POPOVER_CSS and COMMENT_ORPHAN_BOX_CSS (grep of the files). `just check-markers`: "13 companion file(s), 484 in-force SwRS marked, 12 files on the marker baseline", no error. PASS.
4. Requirements: `just requirements-lint` ran clean (ends with "use case diagrams: 97 StRS checked, all parse", exit 0). `git diff 439ecb28 HEAD -- requirements`: prose changed only in TABLE-006 (Method) and TABLE-048 (Criteria), other REVIEW-002/028/220/221/222 and TABLE-064 hunks are regenerated implemented_in_files lines, plus one log.md entry. `git diff --name-only 439ecb28 HEAD | grep -c '^test'` = 0: no test file changed. PASS.
5. `gh pr checks 619` at head: checks, report, security, static, static-windows, viewer-graph, visual, visual-2, visual-3, visual-4, visual-scope pass; integration, acceptance, stress, etc. skipped (push-to-main only, as the facts note). PASS.
6. No visual change: backed by claim 1 (byte-identical stylesheet). No screenshot needed.
7. Long gate and handoff: not run by me (the facts list no long gate in chantier.yaml; the Driver records it); the PR body's unchecked "CI green" box is the Driver's to tick.

Cleanup: the detached base worktree was removed (junction removed first, head node_modules intact); no background task started.

VERIFIED

## Description pass, second try (PR 619 body, head 7b5f1c8b822e3824114a86489e2ab42b56884ce4)
Judged at 7b5f1c8b: `gh pr view 619 --json body,headRefOid` (head 7b5f1c8b822e3824114a86489e2ab42b56884ce4). Whole body scanned for CR numbers, "round", batch and agent roles (Coder, Inspector, Driver, Verifier): none. The Review box now reads "approved at `439ecb28`, committed as `7b5f1c8b`". Line counts re-run with `wc -l` at head: 511/395/293/303/247/193/190/317, as the table. Hashes match claim 1. "Two requirement files corrected" matches claim 4 (TABLE-006, TABLE-048 prose). Local gates line backed by the Driver's `just check` at the committed head (all 15 steps), plus claims 2 and 4.
VERIFIED
