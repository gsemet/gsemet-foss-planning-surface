# CR-733 rebase onto 68d5de919
Result: rebased, one commit, f812bf595a8fc79bd7074f951085804ef2fd9d99; tree clean, no merge commit.
Gate: `just check` not run (the launching prompt forbids heavy runs, memory very low); no compile either.
Run instead: `uv run --no-sync pytest test/build/test_workflows.py -q -k table_breakout_width`: 5 passed.
open: none

## package.json, `scripts.test:breakout`
- Base added `dropNoticeInChromium.test.js`; CR-733 added `plantUmlTies`, `plantUmlPick` and `plantUmlDrawnByHost` `InChromium.test.js`.
- Choice: union. The three PlantUML files stay after `diagramTypesInChromium`, `dropNotice` after `listDirection`.
- The removal of `test:contracts` by the base merged without conflict and is kept.

## test/build/test_workflows.py, `chromium_files`
- Same two additions, same union, same order as `test:breakout`.

## Auto-merged files checked
- CHANGELOG.md: one added line, the replayed commit's, on top; the base entries are unchanged.
- requirements/tiers/log.md: same added lines. The union merge had lost the blank line before the CR-733 heading;
  `scripts/requirements_log.py` put it back (1 blank line, no other change). It is in the replayed commit.

## Suites that now refuse a pattern with no file
- All 45 files of `test:breakout` have a `.ts` source (file check, not a run).
- The seven new `*.test.ts` files are under `test/core`, `test/page` or `test/session`, which the `unit` pattern matches.
- Our commit names no `*.contract.js` file and no `test:contracts` script.
- No `src/` file changed on both sides, so type errors from the new base are unlikely; this is not checked by a compile.
