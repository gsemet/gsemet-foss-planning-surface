# CR-732 rebase onto a3626473 (from 980b9446)

result: done, not pushed; 291ae105 -> 5976ef33, a66b6209 -> bbec3457 (second one identical by range-diff); tree clean.
fast gate: the rules name none; `just check` not run (brief: low memory). Checks actually run are listed below.
open: none

## CHANGELOG.md, "Unreleased" (only conflict, commit 1)

- Sides: base added the CR-724, CR-726, CR-737 and CR-735 entries; the commit added the CR-732 entry at the same place.
- Choice: kept all, CR-732 first (newest first), then the base's six lines, then CR-731 and older unchanged.

## Auto-merged files changed on both sides

- `src/core/render/renderPipeline.ts`: CR-726 (chunked `html` getter, `withStage`) and CR-732 (`diagramFiles`) both kept. `withStage` carries the stage with `diagramFiles`. A cached chunk re-reads its diagram file through the recording context (`verificationsStillMatch`), so the file is still recorded (by code reading, no test written).
- `.agents/glossary/common.md`, `requirements/tiers/strs/diagrams/StRS-MDOKFSTUDIO-DIAG-007.md`, `requirements/tiers/log.md`: each holds the commit's change on top of the base.

## Checks at bbec3457

- `uv run --no-sync --group requirements python scripts/requirements_log.py --check requirements/tiers/log.md`: passed; blank lines around headings: none missing.
- `just check-limits`: passed (2223 files, 0 on the size baseline).
- `just requirements-lint` (strict): exit 0, nothing refused. Non-blocking: title-length warnings on EDIT-139 and EDIT-140 (not this CR's files); okfreq W2/W12 warnings. Raw: `work/gates/conflict-resolver-requirements-lint-bbec3457.txt`.
- `just compile`: exit 0.
- `node scripts/node-test.mjs unit <11 files>`: 128 pass, 0 fail (renderPipeline, incrementalRender, chunkedRenderEqualsWhole, diagramKindsNested, diagramTarget, sharedRenders, webview.chunkedContent, diagramFileComments, commentWorkerHosts, diagramCreate, commentBoxes). Raw: `work/gates/conflict-resolver-narrow-tests-2-bbec3457.txt`.
- `conflict-resolver-narrow-tests-bbec3457.txt` is my first, wrong invocation (bare `node --test`, without the project runner: `markdown-it/lib/common/utils.js` not found). It is not a result.
- A local pass of commentWorkerHosts says nothing about the CI timer leak of the pending 4th round, which was not touched.
