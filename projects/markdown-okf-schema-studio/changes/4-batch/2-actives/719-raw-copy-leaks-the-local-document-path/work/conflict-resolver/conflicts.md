# CR-719 rebase conflicts
rebase: done, f8293ecf replayed onto f341e193, new head da411b7b.
gate: `just check` at da411b7b: FAILED (release-tests, requirements-lint); the other 16 steps passed.
  requirements-log: line 14: a heading needs exactly one blank line before it
  release-tests: 2 failed, 1021 passed (test/build/test_requirements_log.py: shipped log, CRLF log)
fix: one blank line in requirements/tiers/log.md, UNCOMMITTED (to commit before the push).
after the fix: `just requirements-lint` and test_requirements_log.py (9 passed) pass; whole gate not rerun.
base moved: origin/main is now ef8600c1 (2 new commits); not rebased onto it; trial merge has no conflict.
open: none

## package.json, `scripts.test:breakout`
- Base (f341e193) added `out/test/page/gfmLayoutInChromium.test.js` after `codeBlockRightMargin`.
- CR added `out/test/page/localPathsInChromium.test.js` after `diagramPickInChromium`.
- Choice: both, each at its own place (31 files, no duplicate, no BOM).

## test/build/test_workflows.py (merged by git, checked)
- Its expected list holds both names in the same places; `pytest test/build/test_workflows.py -k breakout`: 5 passed.

## requirements/tiers/log.md (merged by git, bad form)
- The CR entry and the base's CR-711 entry share the `## 2026-12-28` section, with no blank line between them.
- Choice: both entries kept, blank line added. Run the log check again after any further rebase.
