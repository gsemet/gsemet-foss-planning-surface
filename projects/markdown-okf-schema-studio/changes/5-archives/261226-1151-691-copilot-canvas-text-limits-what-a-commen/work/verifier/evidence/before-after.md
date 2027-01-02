# CR-691: before and after

Before: base `23e0aba` (detached worktree, removed after the run). After: head `bc83dfd`.
No screenshot: only two texts that an agent reads change; nothing on screen differs.

| Pair | Shows | How to reproduce |
| --- | --- | --- |
| `c1-base-23e0aba.log` / `c1-head-bc83dfd.log` | The head's `copilotCanvas.test.ts` on the base sources: 19 pass, the 2 new tests fail and print the two old texts. At the head: 21 pass. | Copy the head's test file over the base's, `npm run compile`, `node scripts/node-test.mjs canvas out/test/node-services/copilotCanvas.test.js` |
| (old texts in the base log) / `c2-c3-head-bc83dfd.log` | The notification and the `comments` description, before and after. | `node --import ./scripts/register-myst-patches.mjs <work>/verifier/probe.cjs <worktree>`, run from the worktree after compile |

`c9-checks-bc83dfd.log`: the pull request's check list at the head.
