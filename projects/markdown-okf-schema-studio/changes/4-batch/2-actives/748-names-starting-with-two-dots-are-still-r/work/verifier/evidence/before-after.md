# Before and after

- Before: base `cea3e07` (parent of the head and `origin/main`).
- After: head `a740de4`.
- Windows 11, Node 24.22.2, real files. No screenshot: nothing changes on screen but the results listed.

| Pair | What it shows |
| --- | --- |
| `before.txt` / `after.txt` | The same calls of the built code at the seven sites, with the refusals that must stay |
| `newtests-on-base.txt` | Seven of the eight new test cases, run on the base code: all fail on their two-dot assertion |
| `watch-test-head.txt` / `watch-test-base.txt` | The eighth case (file watching): passes at the head, fails with the base `hostEvents.js` |

`<fx>` is the fixture folder, `<home>` the home folder.

## Reproduce

- `node build.js <worktree> <out> <sha>:src`: transpiles a revision with the worktree's esbuild (no type check).
- `node probe.js <build folder> <new fixture folder>`, with `NODE_PATH=<worktree>/node_modules`: build folder is the base build, then `<worktree>/out`.
- The results from `<worktree>/out` were identical to those from a transpiled build of the head.
- New cases on the base: build `<sha of head>:test:package.json` over the base build, then `node --test --test-name-pattern="starts with two dots"` on the seven test files.
- Watch case: in the worktree, `node --import ./scripts/register-myst-patches.mjs --test-name-pattern="starts with two dots" out/test/host/lifeReq.requirements.test.js`; add `--require base-host-events.js` for the base (the preload compiles the base file in memory).
