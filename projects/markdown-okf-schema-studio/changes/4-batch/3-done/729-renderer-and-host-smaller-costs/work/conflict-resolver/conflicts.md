# CR-729 restack on 9f2810ef (CR-728)
result: rebased, 68cb533e -> b7b4044019e1f5b3b8cb493e17e9d3fce2a9135f, not pushed; commit message unchanged
fast gate: the rules name none; `just check` and the full suite not run. Narrow checks below: all pass
open: none

## Hunks
- src/host-api/previewRenderer.ts: CR-728's `comments` port and its dispose comment (renders and comment jobs), plus
  CR-729's optional `setAnyPreviewVisible`.
- test/node-services/renderWorker.test.ts: both blocks kept, CR-728's comment-job tests first, then CR-729's visibility test.
- SwRS-WORK-004: both sides added an S4. CR-728 keeps S4 (below in the stack); CR-729's scenario is now S5. Followed in
  its verification note, `@tests_req ...WORK-004#S5` in renderWorker.test.ts and previewVisibility.test.ts, and CR-729's log.md entry.
- SwRS-WORK-004 title, description, normative text: CR-728's title and text, with CR-729's "keep its background thread
  while a preview is visible" added. implemented_in_files and tested_in_files: both.
- workspace/index.md: one line for WORK-004, with the combined description.

## Auto-merged renderWorker.ts
- The idle rule holds for comment jobs: every finished job goes through `release` -> `startIdleTime`, which starts no timer
  while a preview is visible; an aborted comment job stays busy until it answers, then takes the same path.
- One-off probe (real worker, idle 40 ms, nothing kept): visible, two comment jobs 500 ms apart, 1 thread; hidden, 500 ms, a
  new thread. No committed test covers this pair.

## Checks on b7b40440
- `tsc -p .`, browser tsconfig, check-browser-build.mjs: pass.
- unit: renderWorker, previewVisibility 22/22; commentWorkerHosts, commentHostThread 27/27; mystSourcePatches,
  dollarAmountCost, footnoteCost, gitUserName, headBaselineUserName 24/24. renderDepth (security) not rerun.
- `just requirements-lint`: exit 0 (title-length warnings on EDIT-139 and EDIT-140); requirements-ids-check against CR-728: pass.
- check-boundaries, check-limits, check-markers, check-exports: pass. No duplicate scenario id in the commit's requirement files.
- scripts/requirements_log.py on log.md: unchanged, nothing to amend.
