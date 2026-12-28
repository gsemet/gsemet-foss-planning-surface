# CR-725 investigation (base 68d0e104)
Smallest change: (A) `links.ts` keeps finished wiki searches, `hostEvents.ts` drops them; (B) new `page/modules/findCache.ts` keeps text blocks per child of the content, read again when a MutationObserver marks it. Source lines are never kept; no change to `contentPatch.ts` or the page's messages.
Questions for the user: open: none (`02-answers.md` answers both of spec §7).
Risks:
- Measure first: C1 on the base commit decides whether (A) is built at all
- Source lines also move without `find.refresh`
- Caching by "top-level block" needs live visibility checks
- `findBar.ts` has 786 of 800 lines
- Existing fakes have no watcher port and no MutationObserver
- A click, a search in flight and an untrusted workspace
- Kept results that no event drops

## Files and entry points

Run `just dev` first: the worktree has no `node_modules` or `out/`.

A. Wiki links
- `src/session/features/links.ts`: `resolve` (l.84; the discover callback, l.201-217) serves clicks (`handleLink`) and discovery (`handleDiscovery`). Only discovery passes a new "may use kept" flag. One `LinkController` per manager, so a map on it serves all previews.
  - Key: sorted navigation roots and name. Bounded (a few hundred), oldest dropped. Empty results kept, failed ones not.
  - A generation counter, raised by each drop: a search stores only if it did not change. Put it in the key of `preview.links.discoveries` too, so a later request does not join a stale search.
  - Keep only when `!preview.restrictedReads`, `name.endsWith(".md")`, and every navigation root has a watcher.
  - On a kept hit, `host.files.stat` each path; one missing means search again. The navigator silently drops a vanished candidate, so it cannot tell `links.ts`.
- `src/session/hostEvents.ts`: drop all kept results in `watchStemRoot`'s `invalidate` (l.221-236, watcher `**/*.md`) and in `onFoldersChanged` (l.442-455). Add a "has a watcher" read over `stemRootWatchers`, keyed by `canonicalPath(root)`.

B. Find bar
- `src/page/modules/findBar.ts`: `findMatches` (l.330-342) asks the new module instead of `collectTextBlocks`; `close` drops it. In `paint` (l.270), make the ranges once per search.
  - `itemsFor` (l.453-478): call `hooks.prepare()` then `hooks.sourceBlockOf` there, so lines are those of now. Keep only the source element with each cached block (for the note); call `prepare` when a block is read again.
- `src/page/modules/findDom.ts`: `paintMatches` leaves the all-matches highlight alone when given the same ranges array (the hook signature stays; a fake records it).
- `src/page/modules/findIndex.ts`: export what the cache needs to read one child exactly as `walk` does (`BLOCK_TAGS`, `isSkipped`); `collectTextBlocks` stays.
- Observer: `childList`, `characterData`, `subtree`, `attributeFilter: hidden, class, aria-hidden, data-render-state, data-find-ignore, data-sphinx-preview-find`; `takeRecords()` before each search. A new content element (`root` differs) resets all. Pattern: `shownContent.ts`.

C. Records
- SwRS PREVIEW-058 (S7 second row; `hostEvents.ts` in `implemented_in_files`), PREVIEW-054 (known issue), PREVIEW-042 (new scenario, new module), markers, `requirements/tiers/log.md`, `just requirements-update`, one `perf` line in `CHANGELOG.md`.
- Tests: the S7 case in `test/session/toolbarReq.requirements.test.ts` (l.701); new session test file for C3/C4; new Chromium file for C5-C8 in `test:breakout` (`package.json`) and in the list of `test/build/test_workflows.py` (l.380-388).

## Risks

### Measure first: C1 on the base commit decides whether (A) is built at all
The Chief of Staff's answer: under 100 ms for 20 links in about 10,000 files, leave wiki links as they are. Then no `links.ts`/`hostEvents.ts` change, no PREVIEW-054/058 edit, and the PR and CHANGELOG say find bar only, with the figure.

### Source lines also move without `find.refresh`
`contentPatch.ts` l.203 refreshes only when `touchesBlocks` (not for a suffix-only line shift), and `threadChange.ts` `renumber` (l.252) rewrites line attributes in place. A hook on content updates would miss the second. Reading the lines at use covers both (C7).

### Caching by "top-level block" needs live visibility checks
- A diagram and its source panel can be two siblings of the content (`diagramFigures.ts` l.133): the panel's visibility depends on the earlier sibling's `data-render-state`. So run `isSkipped(child)` live at each search and cache only what is inside.
- Cache only an element child in `BLOCK_TAGS` (and not `BR`): its blocks do not depend on neighbours. Read text nodes and other tags together with their neighbours at each search.
- A record inside a child drops that child; on a `childList` record of the content itself, drop the removed and added nodes.
- Matches hold live text nodes and ranges: reuse them only until the next search, as today.

### `findBar.ts` has 786 of 800 lines
The spec says 776. The cache and its observer go in the new module; `findBar.ts` may grow by 14 lines at most.

### Existing fakes have no watcher port and no MutationObserver
- `test/session/eventFanOut.test.ts` (l.222-262) calls `resolve` on a manager with no `events`, `canonicalPath` or `files`: touch them only for discovery, or for a key already kept.
- `test/page/fakeDom` has no `MutationObserver`: without one, read everything at each search (else `findBar.test.ts` sees stale text). C5/C6 therefore run in Chromium.
- Existing session fixtures watch no root, so they keep nothing: a kept-result test must call `manager.events.watchStemRoot`.

### A click, a search in flight and an untrusted workspace
A click never reads a kept result and replaces an existing one; it may still join a search in flight. In an untrusted workspace, a document at a folder's root has the watched root as its navigation root: the watcher rule alone would keep, so test `restrictedReads` explicitly (C4).

### Kept results that no event drops
Besides the accepted moved-folder case, a folder under the user's `files.watcherExclude`, or reached through a symlink, may raise no create event while `findFiles` sees it (not verified). A click still searches. Name it in the PREVIEW-054 known issue and in the PR.

## Questions for the user

open: none.

## Evidence plan

Kind: performance, nothing new on screen. PR Impacts: "No visual change" with the reason, then a before/after table from one machine. No screenshot.

| What | Before (base 68d0e104) | After | Technique |
| --- | --- | --- | --- |
| C1 focus return to last link answer | median of 5 or more, before any source edit | same | real VS Code window, generated workspace of about 10,000 files, 20 different links in view, some missing; harness of `test/integration/perfLaunch.ts`, script kept in the CR work folder |
| C2 first character, next ones, Enter, search after a one-paragraph edit | median of 5 or more | same | Chromium on the 2 MB mix of `test/probe/perfComplexDocument.ts`, script in the work folder (a breakout test importing it would need `scripts/visual-scope-paths.txt`) |
| C3, C4 searches counted | C3 fails | passes | new session test counting `findFiles` |
| C5-C8 blocks read, same blocks as a full read, Replace lines, closed bar | C5 fails | passes | new Chromium test; count top-level children read |
| C9-C11 | - | green | unchanged tests but the S7 case; `just check` on the rebased head; `gh workflow run ci.yml --ref <branch> -f heavy=true` for `findInPreview.test.ts`; PR CI |

Cannot be shown: the gain on the reader's own machine or workspace; timings are reported, not asserted in CI (the counts are).
