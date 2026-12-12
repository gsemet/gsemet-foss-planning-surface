# Before and after (no screenshot: a performance and session change, nothing visible)

Before: 500e902dbcddfe1d9182707944422c5009feb792 (detached worktree of `origin/main`, with only the new test files and their helpers copied in, removed at the end).
After: fc426560f369ee81ddaa358cd1801cb4f1197c48.

| pair | before (base) | after (head) | reproduce |
| --- | --- | --- | --- |
| analyses and link resolutions of one edit and its refresh | `base-500e902-new-tests.log`: 18 of 21 fail, `analyses: 2` expected 1; `analyses 4, resolutions 2` expected `3, 1` | 39 of 39 pass (with `editLock.test.ts`) | `npx tsc -p .` then `node scripts/node-test.mjs unit out/test/session/frontmatterOnce.test.js out/test/session/dependencyWatch.test.js out/test/session/editLockReadyRace.test.js` |
| the watch of a preview | `base-500e902-dependencyWatch-sync-guarded.log`: one watcher on the whole root, expected `notes` and `parts` | two non-recursive `*` watchers | same, `dependencyWatch.test.ts`; the base needs `session.dependencyWatch.sync?.()` in the copied `watchFixture.ts` because the API is new |

Not captured: the real-window `preview-editing` step (CI only: heavy run 49021501799 at 55b0cad, success).
