# CR-717 stack restack onto CR-722 (8a05cbc7)

- Rebase: complete, 4 commits: 9f730c68, 1e4c8b63, b011a2c7, c49acdbe (head c49acdbecf3cb56ae1b023971c059d17c45522c8; old 5265e89c on 7f437c17). Clean tree, no merge commit, not pushed.
- Fast gate: `just check` NOT run (order: low memory, no full suite). Still owed before the push.
- Run instead, all exit 0: `just` compile, check-types, check-min-vscode, check-browser, check-boundaries, check-limits, check-exports, check-markers, check-settings, release-notes-check, embed-api-check, requirements-lint (0 errors; warnings only), requirements-ids-check.
- Tests: `node scripts/node-test.mjs` on out/test/page/modules/mermaid*.test.js, diagReq.pageDiagrams and checkUseCaseDiagrams: 62 pass, 1 skipped, 0 fail; motion.test.js: 8 pass.
- Not run: test/embed/rendering.test.ts (needs the packed package and Chromium; compiled only), Chromium page tests, walks, e2e, unit, contract and security suites.
- open: none

## Conflicted hunks

### CHANGELOG.md (commits 1, 2 and 4)

- Commit 1: kept both sides, newest first: the CR-717 line, then the base's lines (CR-723, 720, 722 twice, 721, 719), above CR-710 and CR-704 already in the file.
- Commits 2 and 4: each rewrites the CR-717 line; took the rewritten line in place of the earlier one, kept every base line. One CR-717 line, identical to the one at 5265e89c; no base line removed.

### test/embed/rendering.test.ts (commit 1)

- Both sides append a test: kept the base's "scenario 15" (CR-720) complete, then CR-717's "ELK layouts and the two Mermaid plugins" test (DIAG-001#S7). Each has its own closing and policy-violation assert.

## Checked, no change

- Outside CHANGELOG.md, the added and removed lines of the four commits are the same as at 7f437c17..5265e89c (sorted comparison), on the same files.
- requirements/tiers/log.md: union merge, no missing or double blank line at the head. 9f730c68 and 1e4c8b63 lack one before the CR-717 heading, as their originals did; b011a2c7 adds it.
- package.json and package-lock.json: root entries agree; mermaid 13.0.0, @vscode/test-electron 4.0.0.
- src/page/modules/mermaidPreview.ts: CR-704's `watchPreviewTheme` (motion.ts) still wired.
- docs/how-we-test.md: not touched by CR-717.
