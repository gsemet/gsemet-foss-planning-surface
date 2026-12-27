# Wiki links and find bar: no repeated whole search per focus or key

Two page-side lookups repeat work that grows with the workspace or with the document: wiki links search the whole workspace again at each focus of the preview, and the find bar rebuilds its whole text index at each character typed.

Source: the performance and security review of 2026-12-25 (Griller session). The owner, 2026-12-27: filed in P1, not grilled yet. Every anchor below was read at the review and its code was still present on `main` `9bdf633c` (2026-12-27); the line numbers date from the review, so the grill rechecks them first.

## Wiki links

- A bare-name wiki link always reaches `discover`, even when the file sits next to the document, and runs `findFiles("**/name.md")` per navigation root (`src/session/previewNavigator.ts`, `src/session/features/links.ts`, `src/host-vscode/vscodeHost.ts` near line 142).
- Only in-flight searches are shared. Results are not kept and no cancellation is passed.
- The page forgets its answers on each `focus` and `visibilitychange` (`src/page/modules/linkNavigation.ts`), so K wiki links in view cost K whole-workspace searches each time the reader clicks into the preview.
- Confirmed by reading. The cost of one search depends on VS Code and was not measured.
- Proposed: answer from the cached Markdown stem index, which the `**/*.md` watcher already invalidates, or keep results per name until that watcher fires.

## Find bar

- Each `input` event, with no debounce, and each content patch that touches blocks while the bar is open, rebuilds the index (`src/page/modules/findBar.ts`, `findIndex.ts`, `findDom.ts`).
- `collectTextBlocks` walks the whole DOM; every character goes through a test, a string append and an array push, so a 2 MB page builds about 2 million entries per keystroke. Up to 10 000 `Range` objects are created, and Next or Previous recreates them all.
- Confirmed by reading, not timed. The review rated it medium.
- Proposed: build the index once per content version and reuse it across keystrokes; update only the blocks a patch touched.

## Wanted

A measure of each in a large workspace and a large document, then the two fixes. They may become two CRs at the grill.
