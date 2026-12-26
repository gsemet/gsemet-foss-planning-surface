# CR-687 before and after

Before: `5d285785f5c73432efd659745e62b7ec5e3ca7c2` (base, detached worktree under the head worktree's
`out/verify-base`, so that it resolves the same `node_modules`; removed afterwards).
After: `ae90f3a4ed858f474e9dd288d5e7c1b1b6203bfb` (pushed head).

No screenshot: a performance change with nothing to see; the built pages of both SHAs are equal.

| Pair | Shows | Reproduce |
| --- | --- | --- |
| `tests-before.log` / `tests-after.log` | the 5 tests of C1 to C4 fail on the base; 28 tests pass at the head | base: copy `cacheBound.test.ts` and `cacheBoundSupport.ts`, `tsc -p .`, `node --import ./scripts/register-myst-patches.mjs --test out/test/core/render/cacheBound.test.js`; head: the same with `cacheBoundMemory`, `contentCaches`, `test/build/bundleSplit` |
| `c9-before.txt` / `c9-after.txt` | times, grammar runs and characters held | `node --import ./scripts/register-myst-patches.mjs ../../coder/c9-measure.mjs <out/src of the SHA>` |
| built-bundle probe, outputs in `verify.md` | entries computed by `out/bundle` at each SHA | `node --require ../probe-hook.cjs ../probe.cjs <root of the SHA> 300 [cold]`, with `PROBE_FOOTNOTE=1` for the whole render |
