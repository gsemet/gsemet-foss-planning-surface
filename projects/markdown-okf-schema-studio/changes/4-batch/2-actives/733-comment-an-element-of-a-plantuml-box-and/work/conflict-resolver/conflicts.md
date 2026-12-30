# CR-733 rebase of fe8faaf1a..1258c04e2 onto origin/main (5dcde8087)
Result: rebased, 3 commits (2cc99f783, f0425db4d, 3eb0c1789), head 3eb0c1789dd5e0e54f70e20a9ab92910d7b9cd8d; messages kept, tree clean, no merge commit, not pushed.
Gate: the rules name no fast gate; `just check` not run (the launching prompt forbids a full suite, memory very low).
Run instead: `npm run compile`: pass. `node scripts/node-test.mjs unit out/test/<file>.test.js`, one at a time, all pass: site/e2eGroups 4/4,
core/render/writingSkill 17/17, cfmSpecExamples 133/133, plantUmlIncludes 7/7, core/comments/plantUmlSources 17/17, plantUmlSourceCost 32/32,
diagramTarget 23/23, session/plantUmlComments 3/3, diagramFileComments 12/12. Chromium page tests and visual captures: not run.
`just requirements-lint` once: exit 0 (756 requirements, 0 errors, 44 warnings).
open: none

## CHANGELOG.md, "Unreleased" (commit 1)
- Base added the CR-749 (Vega labels) and two CR-746 (rule buttons, sample insertion) lines; CR-733 added its feat line at the same place.
- Choice: all kept, unchanged; CR-733 on top, then the base's lines in their order.

## test/site/e2eGroups.test.ts, pinned scenario count (commit 1)
- Base: 587 to 589 (+2 delete block bar before a rule, CR-746). CR-733: 587 to 599 (+12 PlantUML element scenarios).
- Choice: 601, both notes in the message, CR-746 then CR-733. The test passes on the real list, ids unique.

## Auto-merged files checked
- requirements/tiers/log.md (union): one `## 2026-12-29` heading, both sides' lines identical to before; `scripts/requirements_log.py`: unchanged.
- Writing skill (SKILL.md, examples.md) and test/visual/scenarioIds.ts: both sides' added and removed lines identical to before.
- No collision: the base changed no REVIEW requirement, no docs/cfm file and not test/shared/realInputNames.ts; fixture 111 is ours alone.
- Seen, not changed: origin/main itself has two fixtures numbered 110 (delete-block-bar-rule, diagram-file-elements); other numbers repeat too.

## range-diff
- Commits 2 and 3 are identical (`=`); commit 1 differs only by the two resolutions and their context.

## Earlier rebases
- Onto fe8faaf1a (head 1258c04e2): CHANGELOG union with the CR-744 line.
- Onto 68d5de919 (head f812bf595): package.json `test:breakout` and test/build/test_workflows.py `chromium_files`: union of both sides' files.
