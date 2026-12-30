# CR-733 rebase of 5dcde8087..3eb0c1789 onto origin/main (9108e58b3)
Result: rebased, 3 commits (22cc7cc55, 11a564e33, b1374aa77), head b1374aa773381a9d29c82b93e256438fb1828593; messages kept, tree clean, no merge commit, not pushed.
Gate: the rules name no fast gate; `just check` not run (the launching prompt asks for a short run).
Run instead: `npm run compile`: pass. `node scripts/node-test.mjs unit out/test/core/comments/inFilePlacement.test.js`: 37/37 pass.
No test file was auto-merged; that one is main's and reads inFileSource.ts, which we changed. Other suites, Chromium and visual: not run.
`just requirements-lint`: exit 0 (756 requirements, 0 errors, 44 warnings). `just requirements-ids-check`: passed (0 ids added).
open: none

## CHANGELOG.md, "Unreleased" (commit 1)
- Base added the CR-736 line (closing context tag); CR-733 added its feat line at the same place.
- Choice: both kept, unchanged; CR-733 on top, then the base's lines in their order.

## Auto-merged files checked
- Changed by both sides: CHANGELOG.md and requirements/tiers/log.md only.
- requirements/tiers/log.md: one `## 2026-12-29` heading holding CR-736's entry (MYST-005) and ours (REVIEW); both kept.
- Requirement rows: no collision; main changed SwRS-MDOKFSTUDIO-MYST-005 only, we change REVIEW rows.

## range-diff
- Commits 2 and 3 are identical (`=`); commit 1 differs only by the CHANGELOG resolution and its context.

## Earlier rebases
- Onto 5dcde8087 (head 3eb0c1789): CHANGELOG union with the CR-749 and CR-746 lines; test/site/e2eGroups.test.ts scenario count 601
  (CR-746 +2, CR-733 +12). origin/main had two fixtures numbered 110 then; not changed by us.
- Onto fe8faaf1a (head 1258c04e2): CHANGELOG union with the CR-744 line.
- Onto 68d5de919 (head f812bf595): package.json `test:breakout` and test/build/test_workflows.py `chromium_files`: union of both sides' files.
