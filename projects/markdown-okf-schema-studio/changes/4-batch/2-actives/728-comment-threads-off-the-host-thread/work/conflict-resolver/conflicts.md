# CR-728 rebase conflicts
Rebase: stack restack done onto 191779a8 (CR-709), was c83b8613; new head 9f2810ef (bb92fa98, 9f2810ef; was 55bce022), not pushed, tree clean.
Gate: `fnm exec -- node scripts/node-test.mjs unit --test-concurrency=1 <11 files below>` after compile and bundle: pass, 193 tests, 0 fail.
Also pass: `npm run` check:limits (2194 files, 0 on the size baseline), check:boundaries, check:exports, check:markers.
Not run: `just check`, `just preflight`, full test suite (low memory).
open: none

## CHANGELOG.md, `## Unreleased` (commit 1 of 2; commit 2 applied cleanly)
Both sides added at the top of the list: the base the CR-725 and CR-730 `perf:` lines, the CR its CR-728 `perf:` line.
Choice: every line of both sides kept, unchanged. CR-728 first (newest at top, as the CR's commit had it), then CR-725, CR-730, then the older lines.

## requirements/tiers/log.md (no conflict, `merge=union`)
The union merge dropped the blank line between the CR-725 entry and the CR-728 heading: restored (commit 1).
No other heading lacks a blank line before or after. The CR-728 entry stays under 2026-12-28.
`uv run --no-sync --group requirements python scripts/requirements_log.py requirements/tiers/log.md`: unchanged.

## Gate files (under out/test/, each `.test.js`)
core/comments/inFilePlacement, host-memory/endpointRenderer, host-web/webWorker, node-services/renderWorker, session/commentHostThread, session/commentWorkerHosts, session/hiddenComments, session/threadChangeRecord, session/threadChangeSession, page/imageFramesInChromium, page/threadCreateInChromium.
Logs: `work/gates/conflict-resolver-*.log`.

## Other
Apart from the two files above, the base and the CR changed no file in common.
`git range-diff c83b8613..55bce022 191779a8..HEAD`: commit 2 identical; commit 1 differs only in the context of CHANGELOG.md, docs/preview-lifecycle.md and log.md, and log.md's insertion point.
