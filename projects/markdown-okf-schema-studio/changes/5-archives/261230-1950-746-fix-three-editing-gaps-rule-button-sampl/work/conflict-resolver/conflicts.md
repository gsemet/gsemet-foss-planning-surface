# CR-746 rebase off CR-749, onto origin/main (fe8faaf1a)
result: done, two commits 3aaae65fd and c1fcadab8 on fe8faaf1a, messages kept, tree clean, not pushed
fast gate: the rules name none (brief: no `just check`, low memory); run instead, at c1fcadab8, all exit 0:
`uv run --no-sync --group requirements python scripts/requirements_log.py --check requirements/tiers/log.md`; `node scripts/check-file-sizes.mjs`
`npm run compile`; `just requirements-lint` (warnings only); `npm run bundle`
`node scripts/node-test.mjs unit --test-concurrency=1` on e2eGroups, sampleInsertion, slashMenu, editActions, blockEditorInChromium (out/test/...): 275 pass, 0 fail, 0 skipped
open: none

## CHANGELOG.md, "Unreleased" (conflict, first commit)
- HEAD (main) had nothing at this place; e1673957e's side held its two CR-746 lines and the CR-749 line.
- Choice: kept the two CR-746 lines above main's entries, dropped the CR-749 line. Against main the file only adds the two lines.

## requirements/tiers/log.md (no conflict reported, edited)
- `merge=union` carried CR-749's DIAG-022 section in with the CR-746 section. CR-749 is not on main: removed that section, in the first commit.
- The second commit replayed unchanged (range-diff `=`).

## test/site/e2eGroups.test.ts (no conflict, unchanged)
- CR-749 did not touch this file: 589 is main's 587 plus CR-746's 2 (v60, v61). The brief's premise that 589 counted CR-749 additions does not hold; the test passes at this head.

## Checked for other CR-749 content
- docs/user/charts.md: only CR-746's sentence differs from main.

## Not run
- `just check`, the rest of the unit suite, visual captures, browser-build type check (`check:browser`).

# Earlier rebase (stack, onto CR-749 2b3a95599; commits e1673957e and bbb2f9da4)
- CHANGELOG.md: kept the CR-749, CR-744, CR-732 and both CR-746 lines.
- e2eGroups.test.ts: 589, main's sentence followed by the CR-746 term.
- log.md: auto-merged; added the missing blank line before the CR-746 heading.

# Earlier rebase (onto origin/main, cea3e07f6 -> d33f7dfee)
- CHANGELOG.md: kept the CR-743 line and both CR-746 lines. log.md and editModeStyles.ts auto-merged, both sides present.
