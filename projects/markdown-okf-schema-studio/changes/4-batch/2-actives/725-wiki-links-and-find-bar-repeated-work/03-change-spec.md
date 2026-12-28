# Wiki links and find bar: no repeated whole search per focus or key

## 1. Goal

In a large workspace, coming back to the preview no longer searches the whole workspace once per wiki
link in view. In a large document, typing in the find bar no longer reads the whole page at each
character. The links found and the matches shown stay the same. To ship before release 1.19.0.

There is no `02-answers.md`. The given decisions are: measure both, then fix both, in batch-16 before
1.19.0. Section 6 lists the choices this specification proposes, and section 7 the open questions.

## 2. What was found

Read on `main` `1b846272`. The request is still accurate.

**Wiki links.** At each `focus` of the preview, `src/page/modules/linkNavigation.ts` forgets what it
asked and asks again for the links in view. For each different bare name (`[[Note]]`), `resolve` in
`src/session/features/links.ts` runs `findFiles("**/Note.md")` in every navigation root. Only searches
still running are shared. The cost of one search in VS Code is not measured.

**Find bar.** `findMatches` in `src/page/modules/findBar.ts` calls `collectTextBlocks` at each
character, option change and content update. Next and Previous do not, but they create every range
again.

Timed in headless Chromium with the real functions, on a generated page of 1.7 million characters and
54,000 elements (median of 9, one machine, not a VS Code window):

| Step of one keystroke | Time |
| --- | --- |
| Reading the page (`collectTextBlocks`) | 139 ms |
| Finding the matches in the text already read | 2 to 7 ms |
| Creating 10,000 ranges and handing them to the browser, its painting not included | 7 to 11 ms |

So reading the page is the cost to remove. Finding the source block of each text block
(`sourceBlockOf`) was not timed.

## 3. What changes

### 3.1 Measure first

Before any fix, record the "before" figures of C1 and C2 on the base commit. They go in the pull
request, with the "after" figures from the same machine.

### 3.2 Wiki links: keep the result of a search

In `src/session/features/links.ts`:

- `LinkController` keeps the paths found by a finished search, per set of navigation roots and file
  name, for all previews. The number of kept names has a limit, and the oldest is dropped first.
- **Only the link check uses them** (`previewLinkDiscover`: tooltip and warning icon). A click always
  searches again, as today, and its result replaces the kept one. So a click never opens a file on an
  old answer.
- A result is kept only when a file event can drop it: the name ends in `.md`, and every navigation
  root has a watcher from `watchStemRoot`. Otherwise the search runs each time, as today. This covers
  `[[data.txt]]`, a document outside the workspace, and the Studio embedded in a web application,
  whose watcher never fires.
- An empty result is kept too: a link to a missing note is searched at each focus today.
- Kept paths still go through the checks of `src/session/previewNavigator.ts` each time. If a kept
  path no longer exists, the name is searched again.
- A failed search is never kept.

In `src/session/hostEvents.ts`, the create and delete events of the `**/*.md` watcher also drop the
kept results, all of them. So does a change of workspace folders. A search still running when an event
arrives answers its request but is not kept. Saving a file drops nothing.

The page does not change: it still asks at each return, so scenario S10 of
`SwRS-MDOKFSTUDIO-PREVIEW-054` holds.

**Not the Markdown stem index**, the other option of the request. It skips other folders (`out`,
`dist`, `output` and every folder starting with a dot) and knows only `.md` files, so some links that
work today would be reported as missing.

### 3.3 Find bar: read the page once

A new module beside `src/page/modules/findIndex.ts` holds the text blocks while the bar is open
(`findBar.ts` has 776 lines, and the limit is 800):

- The page is read at the first search after the bar opens. Later characters, option changes, Next and
  Previous reuse it.
- **A change of the page marks only the top-level blocks it touched**, and the next search reads those
  again. This covers more than content updates: a diagram that fails shows its source, a tab hides its
  panel, a section folds. Today each search sees the page as it is, and that must stay true. A
  `MutationObserver` on the content, whose waiting records are taken just before each search, sees all
  of them.
- Text placed directly in the content, outside any block, can form one text block with its
  neighbours: such neighbours are read again together.
- **Source lines are kept apart from the text.** An edit can move the lines of a block without
  changing its text. They are dropped at every content update, also one that only moves lines and
  starts no new search, and read again when the note or a replacement needs them. A replacement never
  uses old lines.
- Closing the bar drops everything and stops the observer: a closed bar costs nothing.
- Next and Previous reuse the ranges of the current search and repaint only the current match.

There is no delay after a key: the matches still appear at once.

### 3.4 Requirements and CHANGELOG

- `SwRS-MDOKFSTUDIO-PREVIEW-058`, S7: the second row ("a request after the search ended: a new search
  runs") now says when the kept result is used, when it is dropped, and that a click searches again.
  Its test, `one search per wikilink name runs at a time` in
  `test/session/toolbarReq.requirements.test.ts`, asserts the old row and changes with it; the pull
  request says so.
- `SwRS-MDOKFSTUDIO-PREVIEW-054`, known issues: the limit accepted in question 1.
- `SwRS-MDOKFSTUDIO-PREVIEW-042`: a scenario saying that a search reads again only what changed in the
  page, and always gives the matches of the page as it is.
- No StRS changes. `just requirements-update` and a dated entry in `requirements/tiers/log.md`.
- One `perf` line in the CHANGELOG, in plain words, with the measured figures.

## 4. Out of scope

- Noticing a new or deleted file while the preview keeps the focus (already a known issue of
  `PREVIEW-054`).
- The limit of 50 files per name, the folders a search skips, and which file a wiki link opens.
- The frontmatter links and their stem index.
- The limit of 10,000 matches, and the look and keys of the find bar.
- A new KPI in `just perf-kpi` or `just perf-campaign`.

## 5. Evidence

Counts prove the fix in CI; times are reported, and no test fails on a time.

- **C1**: in a real VS Code window, on a generated workspace of about 10,000 files, a document with 20
  different wiki links in view, some of them missing: the time from the return of the focus to the
  last answer, before and after, median of at least 5.
- **C2**: in Chromium, on the 2 MB document of `test/probe/perfComplexDocument.ts`: the time of the
  first character, of the next ones, of Enter, and of the search after a one-paragraph edit, before
  and after, median of at least 5.
- **C3**: a session test counts the calls of `findFiles`: a second check of the same names makes none;
  after a `.md` file is created or deleted, each name is searched once. It fails without the fix.
- **C4**: session tests, one per rule of 3.2: a click always searches; `[[data.txt]]`, restricted
  reads and a root without a watcher keep nothing; a vanished file starts a new search; a search
  overtaken by an event is not kept; neither is a failed one.
- **C5**: a page test counts the blocks read: a second character, an option, Next and Previous read
  none; a one-paragraph edit reads that block and not the whole page. It fails without the fix.
- **C6**: a page test compares the kept text blocks with a full read of the page, and finds them equal
  after each of these: a paragraph edited, added, removed and moved; a diagram that fails, then draws;
  a tab changed; a section folded; text placed directly in the content.
- **C7**: with the bar open, lines are added above a match without changing its block. Replace then
  sends the new lines, and only the match changes in the source.
- **C8**: after the bar closes, a change of the page runs no code of the find bar. Opening it again
  finds the new text.
- **C9**: the existing tests of the find bar and of the links pass unchanged, except the one named in
  3.4.
- **C10**: `test/integration/findInPreview.test.ts` passes in a real VS Code window: run the heavy CI
  jobs on the branch, since a pull request does not run them.
- **C11**: `just check` passes once on the rebased head, and the pull request CI is green at that
  commit.

A new Chromium test file is added to the list of `test:breakout` in `package.json`.

## 6. Choices proposed here

- One change request and one pull request. The two fixes share no file, so each gets its own commit.
- Kept search results rather than the stem index (3.2).
- A click always searches again (3.2).
- No delay after a key in the find bar (3.3).

## 7. Questions for the Chief of Staff

Both are for the owner. The specification is written with the recommended answers.

1. **May the tooltip and the warning icon of a wiki link sometimes be late?** Today they are right at
   each return to the preview. With kept results, they can stay old in two cases: VS Code reports a
   new file just after the return, or it reports a moved folder without its files. The first is
   corrected at the next return, the second at the next Markdown file created or deleted. A click is
   always right, and corrects the kept result. Recommended: yes.
2. **If C1 shows that the search is already fast, do we leave the wiki links as they are?** This half
   carries the only visible risk (question 1), and its cost was never measured. Recommended: yes,
   below 100 ms for the 20 links. The change request then ships the find bar alone, with the wiki link
   figures in the pull request.
