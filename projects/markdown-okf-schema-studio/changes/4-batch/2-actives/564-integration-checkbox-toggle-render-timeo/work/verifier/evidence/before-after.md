# Before and after (CR-564)

Before: base `0577cefc20b2296e6a1da14a7c60d6bb57009ce7`. After: head
`46d93401041a2e2d82abcf58261d8f3e235c0266`. Both were run in one detached worktree at the head, with
the base's `checkboxToggle.test.ts` swapped in for the "before" of pair 1. The worktree is removed.

No visual change (no file of `src/` changes), so no screenshot of the product.

| Pair | Before | After | Reproduce |
| --- | --- | --- | --- |
| 1. Build guard | base step: exit 1, `the render wait asks that the page reported ready` | head step: exit 0, 1 pass | `../guard-probe.sh <worktree> 0577cefc` |
| 2. Render wait, host ready and page not ready | base's host-only `waitForRender`: resolves after 0 ms | step's wait: rejects at its bound, with the host report | `node ../wait-probe.js <worktree>` |

Pair 2 runs the compiled step, harness and `previewState` against a fake host: it is not a real VS
Code window. The real-window proof is CI run 47952824844.

`pr-body-sequence-diagram.png`: the Mermaid block of the posted PR body, rendered locally
(`../mermaid-probe.js`). It shows no user name or path.
