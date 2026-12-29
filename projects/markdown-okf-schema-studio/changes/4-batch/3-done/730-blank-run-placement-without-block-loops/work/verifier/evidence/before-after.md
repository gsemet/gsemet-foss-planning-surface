# CR-730: before and after

Before: base `c83b8613fa95ea9d98b5671aff1dfc8179dbcc00`. After: head `5719cf5d01f2db5a11713cd32f2b4cdc2bb3e0e9`.
The change cannot be seen, so there is no screenshot.

The before is a mirror of the base's `src`, `scripts`, `package.json` and `tsconfig.json` (`git archive`) with the head's compiled tests, under the scratch folder, removed after use. No detached worktree was made.

| What | Before | After | How to reproduce |
| --- | --- | --- | --- |
| Attribute reads of the top-level blocks, 40 then 160 blocks and runs | 16852, 254632 (test red) | 1312, 5272 (test green) | `node --test --test-name-pattern="attribute reads of the top-level" out/test/page/runtimeBlankLinesContainers.test.js` |
| 5,000 blocks, 1,000 runs: edit mode on, one-word edit (1 load) | 7728 ms, 23264 ms | 162 ms, 246 ms | `../measure.mjs <label> 5000 5`, `LOADS=1` |
| 10,000 blocks, 500 runs: edit mode on, one-word edit (1 load) | 7699 ms, 22253 ms | 188 ms, 240 ms | `../measure.mjs <label> 10000 20`, `LOADS=1` |
| 2 MB row, share of busy time under `locateRun`: toggle, edit | 98.0%, 98.9% | 0.2%, 0.7% | `../measure.mjs <label> 10000 20 profile` |
| Positions of the blank-line blocks and hash of the content, 68 documents, 3 states each | `../placement-before*.json` | `../placement-after*.json`: 0 of 204 states differ | `../placement.mjs <label> 1 60` and `<label> 100 8 300` |

Run `measure.mjs` and `placement.mjs` from the source tree measured, with `node --import ./scripts/register-myst-patches.mjs`.
