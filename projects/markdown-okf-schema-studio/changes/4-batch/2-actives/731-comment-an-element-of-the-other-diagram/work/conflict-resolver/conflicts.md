# CR-731 stack restack: conflicts

Result: rebase of 1 commit onto e6429330 (CR-741) done; new head 980b9446 (was cee9df6b); not pushed.
Fast gate: `just check` NOT run (prompt: low memory, no full test suite). Narrow runs at 980b9446 instead:
`npm run compile`, `check:boundaries`, `check:limits`, `check:markers`, `check:exports`, `check:browser`, `check:settings`: pass.
`node --import ./scripts/register-myst-patches.mjs --test` comment, diagram, render-worker and CFM example files: 1250 pass, 0 fail, 1 todo.
Same, 4 diagram Chromium files (after `npm run bundle`, then `bundle:web-host`): 26 pass, 0 skip.
`pytest test/build/test_workflows.py`: 129 pass. `just requirements-lint`: pass (2 title-length warnings, EDIT-139/140, not this CR's).
open: none

## CHANGELOG.md, "Unreleased"
Both sides kept, every line: CR-731's `feat` line first, then the lines of CR-728, 725, 730 and 729.

## package.json, `test:breakout`
The base's line (adds blockEditor, findBarReads, rawCopyChrome) plus CR-731's `diagramTypesInChromium.test.js` after `diagramPickInChromium`.

## test/build/test_workflows.py, Chromium file names
Same choice: the base's tuple plus `"diagramTypesInChromium"` after `"diagramPickInChromium"`, the order of package.json.

## src/session/features/documentComments.ts, the target plan functions
CR-728 moved `placedTargetBlock`, `standsOnElement`, `placedDiagramRank`, `planDiagramRetarget` and `planCodeRetarget`
to `src/core/comments/targetPlans.ts`, so that they run in the render worker. CR-731's only change in this block was the
doc comment of `standsOnElement` ("in a flowchart" to "in a diagram"): the block is not put back in the session file,
and that wording is applied in `targetPlans.ts`. CR-731 adds no document parse on the host thread: its new listers are
called by `readThreadSource` and the plans, which CR-728 already runs as comment jobs.

## requirements/tiers/log.md (union merge, no conflict)
The diff against e6429330 is CR-731's 12 added lines, identical to the original commit: no blank line lost.

## Other files
The added and removed lines equal those of cee9df6b, apart from the two moves above.
Logs: `work/gates/restack-narrow-980b9446.txt`, `work/gates/restack-chromium-980b9446.txt`.
A first Chromium run failed on a web host bundle built before the page assets; the rerun in the order above passed.
