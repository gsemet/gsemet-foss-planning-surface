# CR-746 stack rebase onto CR-749 (2b3a95599)
result: done, two commits e1673957e and bbb2f9da4 on 2b3a95599, messages kept, not pushed
fast gate: the rules name none (brief: no `just check`, low memory); run instead, at bbb2f9da4, all exit 0:
`just requirements-lint` (2 title-length warnings, EDIT-139 and EDIT-140); `requirements_log.py --check requirements/tiers/log.md`; `npm run check:limits`; `npm run compile`
`node scripts/node-test.mjs unit` on e2eGroups, sampleInsertion, slashMenu, editActions, blockEditorInChromium (out/test/...): 275 pass, 0 fail, 0 skipped
open: none

## CHANGELOG.md, "Unreleased"
- HEAD had the CR-749, CR-744 and CR-732 lines; 0d8a873df added two CR-746 lines at the same place.
- Choice: kept all, the CR-746 lines on top (newest first).

## test/site/e2eGroups.test.ts, scenario count
- Both sides said 587 from a base of 585: HEAD added 2 (CR-732), 0d8a873df added 2 (CR-746, v60 and v61).
- Choice: 589, HEAD's sentence followed by the CR-746 term (the sentences were otherwise identical). The test passes against the actual SCENARIOS at this head.

## requirements/tiers/log.md (auto-merged, edited)
- Added the missing blank line before the CR-746 heading (line 13), in the first commit.

## Not run
- `just check`, the rest of the unit suite, visual captures, browser-build type check (`check:browser`).

# Earlier rebase (onto origin/main, cea3e07f6 -> d33f7dfee)
- CHANGELOG.md: kept the CR-743 line and both CR-746 lines. log.md and editModeStyles.ts auto-merged, both sides present.
