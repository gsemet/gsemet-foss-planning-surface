# CR-733 restack of 9108e58b3..b1374aa77 onto CR-752 (6294c2359)
Result: rebased, 3 commits (36b212da7, 7d665bdad, 823eda061), head 823eda0614a92ae5cba47355f7b2239620810a86; tree clean, no merge commit, not pushed.
Gate: the rules name no fast gate; `just check` and test suites not run (low memory).
Run instead, output read, no failure in it: `npm run compile`, `just requirements-lint`, `just requirements-ids-check` (passed, 0 ids added), `npm run check:limits` (passed, 2260 files), `npm run check:markers`.
open: none

## CHANGELOG.md, "Unreleased" (commit 1)
- Base added the CR-752 and CR-754 lines; CR-733 added its feat line at the same place.
- Choice: all kept, unchanged; CR-733 on top, then the base's lines in their order.

## Auto-merged files checked
- Changed by both sides: CHANGELOG.md and requirements/tiers/log.md only.
- requirements/tiers/log.md: our entry stays under `## 2026-12-29`; the base's `## 2026-12-30` entries (CR-750, CR-752) stay above it; no marker left.
- Requirement files: none changed by both sides.

## range-diff
- Commits 2 and 3 are identical (`=`); commit 1 differs only by the CHANGELOG resolution and its context.

## Earlier rebases
- Onto 9108e58b3 (head b1374aa77): CHANGELOG union with the CR-736 line.
- Onto 5dcde8087 (head 3eb0c1789): CHANGELOG union with the CR-749 and CR-746 lines; test/site/e2eGroups.test.ts scenario count 601
  (CR-746 +2, CR-733 +12). origin/main had two fixtures numbered 110 then; not changed by us.
- Onto fe8faaf1a (head 1258c04e2): CHANGELOG union with the CR-744 line.
- Onto 68d5de919 (head f812bf595): package.json `test:breakout` and test/build/test_workflows.py `chromium_files`: union of both sides' files.
