# Before and after

Before: e3d7080 (base), with the head's test files. After: 8765e1e (head). Text outputs only: the change is where the page scrolls after an action, so no screenshot.

| Before | After | Shows | Reproduce |
| --- | --- | --- | --- |
| `chromium-base.log`: 0 of 7 pass | 7 of 7 pass (output in the run of `verify.md` C1) | C1, C2, C9, C10 in Chromium | `node scripts/node-test.mjs breakout out/test/host-web/findReplaceInChromium.test.js` |
| `page-base.log`: 72 of 90 pass | `page-head.log`: 99 of 99 pass (with `ownScrollInChromium`) | C3, C4, C5, C7, C9, C10 | the same command with the page and session test files |
| `c6-base.log`: `find-in-preview` fails | `c6-head.log`: passes | C6, real VS Code window | `STUDIO_REAL_INPUT_SCENARIO=find-in-preview node out/test/integration/run-tests.js --trusted-only` |

Build first: `npm run compile`, `npm run bundle`, `npm run bundle:web-host`.
