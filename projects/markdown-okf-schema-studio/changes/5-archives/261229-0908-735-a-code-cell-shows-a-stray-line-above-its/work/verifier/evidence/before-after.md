# CR-735 before and after

Source (top of the specification): a `{code-cell} python` holding `print(1)`, alone in the document.

| File | SHA | Caption |
| --- | --- | --- |
| `before-c83b861.png` | c83b861 (base) | Before: a `+++` line the author did not write shows above the code cell. |
| `after-a6d2749.png` | a6d2749 (head) | After: the code cell and its output note show, with no `+++` line. |

How they were made: headless Chromium (playwright-core), light theme, 820 x 340. The page is assembled as
`test/visual/renderFixtures.ts` does it (the real renderer, sanitizer, preview stylesheet and preview runtime
bundle, with VS Code replaced by a stub). It is not a real VS Code window. Script: `../shot.cjs`, run once on a
detached worktree of the base and once on the pushed head.

In the after image the floating toolbar lies over the top right corner of the code block: the code block is now
the first thing on the page. The toolbar itself is the same in both images.
