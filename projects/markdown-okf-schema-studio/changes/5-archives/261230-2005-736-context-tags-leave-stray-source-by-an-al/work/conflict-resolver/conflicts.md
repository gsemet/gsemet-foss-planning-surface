# CR-736 conflicts
rebase: done, `--onto 647c55afc fe8faaf1a` (CR-749's head), head b28a197e580eabe5a1460e4e198a32e77d406572, one commit on 647c55afc, no merge, tree clean, not pushed
gate: the rules name no fast gate; `just check` not run (low memory, the prompt forbids it). Run instead, all passing:
`requirements_log.py --check requirements/tiers/log.md`; `npm run check:limits`; `npm run compile`; `just requirements-lint` (0 errors, warnings only);
`node scripts/node-test.mjs unit` on mystScenarios, linearScans, contextTagDepth and inFilePlacement `.test.js` (83 pass, 0 fail)
open: none

## CHANGELOG.md, `## Unreleased`
Both sides added lines at the top. Kept every entry: CR-736's line first (newest), then CR-749's one line and CR-746's two,
then the older lines unchanged. No BOM, LF, as before.

## Files merged without conflict
`requirements/tiers/log.md`: the CR's `## 2026-12-29` entry sits above the base's entries of that date, with one blank
line around each heading and list; its change is the same as in 1c6a6a00f.
MYST-005, `mystContextTags.ts` and the four test files: the base did not touch them, same change as in 1c6a6a00f.

## Not run
The whole unit suite, `test/build`, `test/security`, `just requirements-update`, `just check`.
