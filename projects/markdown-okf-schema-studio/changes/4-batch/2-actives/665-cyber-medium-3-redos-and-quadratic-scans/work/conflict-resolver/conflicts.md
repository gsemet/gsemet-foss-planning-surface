# CR-665 rebase onto CR-663 (5bd8b351)
result: done, 3 of 3 commits, HEAD 946b5999 (was b98e0f31), nothing pushed
open: none
pending commit: requirements/tiers/log.md, one blank line before the CR-665 heading, STAGED and not committed (the role may not commit); without it `just check` fails on the log
gate: `just check` (project's fast gate) NOT RUN: the launching prompt excluded it
ran: `npm run compile`: pass
ran: `node --import ./scripts/register-myst-patches.mjs --test` on the files listed below: 917 tests, 916 pass, 0 fail, 1 todo (CR 617 placementCheckCost, fails as a todo)
ran: `uv run --no-sync python scripts/requirements_log.py --check requirements/tiers/log.md`: failed (line 12) after the rebase, passes with the staged fix

## Hunks

### CHANGELOG.md, commit f73e2ec6 (replayed as 08f0c283)
Both sides added a line at the top of Unreleased. Kept both: CR-665 above CR-663 (#781). CR-663's line is unchanged.

### CHANGELOG.md, commit b98e0f31 (replayed as 946b5999)
The commit rewords the CR-665 line. Took its new wording ("or runs it out of memory", PR #782) for that line and kept CR-663's line below it.

### requirements/tiers/log.md (no conflict: `merge=union`)
Both entries are present under 2026-12-22, but the union glued CR-665's heading to CR-663's last bullet. Fixed with `scripts/requirements_log.py` (one blank line added).

### e45d8a62 (replayed as 843c03fe)
Applied with no conflict; `git range-diff` reports it identical.

## Intent check
Files changed by both sides since 99fb2d83: CHANGELOG.md and requirements/tiers/log.md only. No source, test or SwRS file is shared.

## Test files
out/test/core/comments/*.test.js, out/test/core/mapping/blankRuns.test.js, out/test/core/mapping/rawCopyTree*.test.js, out/test/core/edits/findReplace.test.js, out/test/security/svgSanitizer.test.js, out/test/page/modules/comment*.test.js
Log: ../gates/conflict-resolver-tests.log
