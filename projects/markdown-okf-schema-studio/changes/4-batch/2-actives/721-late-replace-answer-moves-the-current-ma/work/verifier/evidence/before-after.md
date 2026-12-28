# CR-721 before and after

Before: base adea5c41dd63dcc9f970ff27ff7abb307fd4385a src with the head's two test files (detached worktree under the CR worktree's out/, removed afterwards).
After: head 3c6f3e21022a9c366e985cf3ab3f97ff92248614.
Nothing to screenshot: the result is a match index and a scroll position in unit harnesses.

Reproduce: compile the two test files, then `node --test out/test/page/modules/findBar.test.js out/test/page/ownScroll.test.js`.

| Test | Before (actual / expected) | After |
| --- | --- | --- |
| first match replaced, move before the answer | 1 of 3 / 2 of 3 | pass |
| second match replaced, move before the answer | 2 of 3 / 3 of 3 | pass |
| move before and after the new content | 2 of 3 / 3 of 3 | pass |
| answer later than the dry run, after a move | 1 of 3 / 2 of 3 | pass |
| page read elsewhere, then the answer (ownScroll) | scrollY 980 / 435 | pass |
| total | 88 of 93 pass | 93 of 93 pass |

Head with only `else if (asked.overtaken) scheduleDryRun();` removed (same throwaway copy, findBar.test.js): 45 of 46; the dry-run test fails, 1 request sent / 2 expected.
