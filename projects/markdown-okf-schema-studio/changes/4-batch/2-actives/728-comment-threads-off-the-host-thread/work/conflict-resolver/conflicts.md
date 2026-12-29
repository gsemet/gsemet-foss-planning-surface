# CR-728 rebase conflicts
Rebase: done onto c83b8613 (origin/main), head 95ea2139, one commit, not pushed.
Gate: `fnm exec -- npm ci`, `npm run compile`, `npm run bundle`, then `node scripts/node-test.mjs unit --test-concurrency=1 <files>` (files below): pass, 193 tests (106 + 87), 0 fail. `just check` and `just preflight` not run (low memory, fast gate only).
open: none

## CHANGELOG.md, `## Unreleased`
Both sides added at the top of the list: main the CR-717 (Mermaid 13) and CR-723 lines, the CR its CR-728 `perf:` line.
Choice: all three kept, unchanged. CR-728 first, then CR-717, then CR-723, then the older lines.
Note: release-process.guidelines.md step 2 says a new line is appended at the end of the list; main's recent lines are at the top, as the CR's commit had it. The top was kept.

## requirements/tiers/log.md (no conflict, `merge=union`)
The union merge lost the blank line between the CR-723 entry and the CR-728 heading: restored. The CR-728 entry stays under 2026-12-28.
`uv run --no-sync --group requirements python scripts/requirements_log.py requirements/tiers/log.md`: unchanged.

## Gate files (under out/test/)
core/comments/inFilePlacement, host-memory/endpointRenderer, host-web/webWorker, node-services/renderWorker, session/commentHostThread, session/commentWorkerHosts, session/hiddenComments, session/threadChangeRecord, session/threadChangeSession, page/imageFramesInChromium, page/threadCreateInChromium (each `.test.js`).

## Other
Apart from the two files above, main and the CR changed no file in common.
