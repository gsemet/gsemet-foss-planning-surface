# CR-693 before and after

Before: 98d52a9 (base). After: bfe1290 (pushed head). Nothing to see on screen: no screenshot.

Both builds: `git archive <sha> src test scripts tsconfig.json package.json`, unpacked in an ignored folder of the
worktree (`.artifacts/cr693-verify/base` and `head`, removed afterwards), then `tsc -p <folder>/tsconfig.json`.
For the before, the head's `test/core/render/longLineCost.test.ts` is copied into the base folder.

| Pair | Files | How to reproduce (from a build folder) |
| --- | --- | --- |
| Cost tests, red then green | `cost-base-98d52a9.log`, `tests-head-bfe1290.log` | `node --import ./scripts/register-myst-patches.mjs --test out/test/core/render/longLineCost.test.js` |
| Times, one process per input | `measure.log` | `node --import ./scripts/register-myst-patches.mjs ../measure.js out/src <filler lines> <same or other> <0..7>` |
| Times, the Coder's script run again | `measure-coder-script.log` | `node --import ./scripts/register-myst-patches.mjs ../../coder/measure-scans.js out/src` |
| Same output | `compare.log` | `../compare-base-head.js <repository> <base out/src> <head out/src>`, from the head folder |
