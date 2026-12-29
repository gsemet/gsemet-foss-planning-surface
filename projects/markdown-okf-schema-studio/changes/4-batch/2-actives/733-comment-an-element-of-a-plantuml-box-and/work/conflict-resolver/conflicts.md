# CR-733 rebase of 68d5de919..78337cd49 onto origin/main (fe8faaf1a)
Result: rebased, 3 commits (d788cc114, 9d4229ee9, 1258c04e2), head 1258c04e26e4a3d0caea3e32047c478a316f0a65; messages kept, tree clean, no merge commit, not pushed.
Gate: the rules name no fast gate; `just check` not run (the launching prompt forbids a full suite, memory very low).
Run instead: `npm run compile`: pass. `node scripts/node-test.mjs unit <file>`, one file at a time: core/comments/plantUmlSources 17/17,
plantUmlSourceCost 32/32, core/render/plantUmlIncludes 7/7, plantUmlJarIncludes 38/38, session/plantUmlComments 3/3.
`just requirements-lint` once: exit 0 (wording warns on the title length of EDIT-139 and EDIT-140, files this branch does not change).
open: none

## CHANGELOG.md, "Unreleased" (commit 1, the only conflicted hunk)
- Base added the CR-744 "crafted documents" fix line; CR-733 added its feat line at the same place.
- Choice: both kept, unchanged; CR-733 on top, then CR-744, then the older entries.

## Auto-merged files checked
- requirements/tiers/log.md (with CHANGELOG.md, the only files changed on both sides): one `## 2026-12-29` heading, both sides' entries present;
  `scripts/requirements_log.py` answers "unchanged".
- No requirement row, CFM example or visual scenario id changed on the base side since 68d5de919, so no number can collide.

## Include pattern (spec C29)
- The base did not change src/core/render/plantUmlIncludes.ts since 68d5de919 (fe8faaf1a changes MyST fences and nesting, not PlantUML).
- One pattern, `PLANTUML_INCLUDE_LINE` in src/core/render/plantUmlIncludeLine.ts, identical to the base's former `JAR_INCLUDE_LINE`;
  plantUmlIncludes.ts and core/comments/plantUmlLines.ts import it; no second copy in src/.

## range-diff
- Commits 2 and 3 are identical (`=`); commit 1 differs only by the CHANGELOG resolution and its context.

## Earlier rebase (onto 68d5de919, head f812bf595)
- package.json `test:breakout` and test/build/test_workflows.py `chromium_files`: union of both sides' Chromium files.
