# CR-723 restack on CR-720
result: rebased, not pushed; 4a0406b6 (base 68d0e104) -> 95768cb4 on 2d9cffef; one commit, 6 files, +94/-5
fast gate: `just check` NOT run (low memory: the launcher asked for narrow checks only)
narrow gate: `fnm exec -- npm run compile`: pass
narrow gate: `fnm exec -- node scripts/node-test.mjs unit out/test/page/modules/findBar.test.js out/test/page/ownScroll.test.js`: pass 97, fail 0
narrow gate: `just requirements-lint`: pass (2 title-length warnings, EDIT-139 and EDIT-140)
narrow gate: `just requirements-ids-check origin/main`: pass, 0 ids added
open: none

## CHANGELOG.md, top of "Unreleased"
Both sides added a line at the same place. Kept both: CR-723 first (newest), then CR-720. No BOM before or after.

## requirements/tiers/log.md (union merge, no conflict)
Against 2d9cffef the diff is only the 7 added lines of the CR-723 entry, its blank lines included. No blank line dropped.
