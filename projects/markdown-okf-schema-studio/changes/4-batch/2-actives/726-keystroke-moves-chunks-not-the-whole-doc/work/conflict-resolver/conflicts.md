# CR-726 rebase onto 9f2810ef
result: rebased (done before this agent, textually clean, HEAD 68bb778d); one semantic conflict fixed, left uncommitted
fast gate: `just check` (change-requests-lifecycle.guidelines.md) NOT run: the launch note forbids it
ran instead: `npx tsc -p .` clean; `node --import ./scripts/register-myst-patches.mjs --test <files>`, all pass
open: none

## test/session/blankRunHost.test.ts:62 (semantic, no textual hunk)
- Base: a test reads `shown.html` from `renderPreviewSource`. CR: `html` is optional (chunked output).
- Choice: `shown.html!`, as in this CR's other tests; the `assert.match` is unchanged. tsc found no other reader.
- Run: blankRunHost.test.js 19/19 pass.
- Also run, the test files of the CR's commit that run under `out/test/{session,node-services,host-memory,core}`,
  plus the base's commentWorkerHosts.test.js: 242/242 pass.
