# Show the next match after Replace in the find bar

Source: `intake/request.md`, `02-answers.md`. Code read at `main` `2ad92058`, which contains CR-675 (PR #792,
"Keep the page on the match or block it was asked to show"). CR-675 left this case out.

## Goal

When the reader replaces a match from the find bar, the bar moves on to the next match and the page shows it,
wherever it is in the document. After the last match, the next one is the first, as with Enter in the find
field. Replacing a match by the same text moves on too.

## What happens today

The problem is reproduced. The run used headless Chromium 159, a document of 160 paragraphs and a window 640 px
high. "Zebra" is in paragraphs 40, 100 and 140; paragraph 40 is the current match unless the table says
otherwise.

| Action | Bar | Page | Next match |
| --- | --- | --- | --- |
| Replace, with Enter in the replace field | "1 of 2" | stays at 1212 | 2493 px below the top of the window, not visible |
| Replace again | "1 of 1" | stays at 1212 | 3948 px below the top, not visible |
| Replace, with the button | "1 of 2" | stays at 1212 | 2493 px below the top, not visible |
| Replace with "Zebra two", which matches the query again | "2 of 3" | stays at 1212 | 2493 px below the top, not visible |
| Replace the last match (paragraph 140) | "2 of 2" | stays at 4851 | the bar goes back to paragraph 100, 1146 px above the top, not visible |
| Replace with "Zebra", the same text | "1 of 3", with "Replaced 1 match" | stays at 1212 | the bar does not move on |
| Replace, next match in paragraph 43 | "1 of 2" | stays at 1212 | visible: nothing to fix |

Each case was run once. The page script was built from `2ad92058`; the host was the embedded Studio's, from a
build made a few hours earlier. It was not run in a real VS Code window.

Why the page stays:

1. The host answers the replacement. `runReplace` (`src/page/modules/findBar.ts`) keeps the index of the next
   match in `desiredIndex`.
2. The new content arrives about 60 to 140 ms later. `initializeContent`
   (`src/page/features/contentPatch.ts`) calls `find.refresh()`, which searches again and scrolls to the match.
3. Later in the same call, `rt.scroll.restoreState()` applies the reading place the host sent
   (`initialAnchor`), which is the one from before the replacement. The scroll of step 2 is lost.

The timing does not matter: every update that carries a reading place does this.

Why the bar does not wrap: `findMatches` limits the wanted index to the last match left. When the replacement
matches the query again, that is the match just replaced.

Why the same text does not move on: the bar moves only when new content arrives. The embedded host sends none
when the text is unchanged (`applyEdits` in `src/host-web/webDocumentStore.ts`).

## Decisions (2026-12-24)

1. Chief of Staff, under the owner's standing decision to keep a deliberate scroll (2026-12-23): after Replace,
   the next match is in view. Reproduce first; if it cannot be reproduced, say so and change no behaviour. The
   run above reproduces it. The Coder confirms it with the new tests on the base before changing the code.
2. Chief of Staff: Replace all does not move the page to a match left over.
3. Owner: replacing the last match wraps to the first one, as Enter does.
4. Owner: replacing a match by the same text moves on to the next match.

The owner put 3 and 4 in this change. It is done in batch-16.

## What changes

### 1. Which match is next

| Replaced match | Next match |
| --- | --- |
| Not the last one | The one after it, as today, also when the replacement matches the query again |
| The last one | The first match of the document, whether or not the replacement matches the query again |
| Any, by the same text | The match after it; after the last one, the first. The note still says "Replaced 1 match" |
| The only one, and the result still matches the query | That match |

"The same text" means that the replacement leaves the Markdown source as it was. It is judged on the final
replacement text, so `$&` with the regular expression option counts. A match that spans a wrapped line break
and is replaced by the same words with a space does change the source: it is an ordinary replacement.

The rule is for Replace only. After any other content update, the bar keeps its index, limited to the last match,
as today.

### 2. What the page shows

| Situation | Result |
| --- | --- |
| Replace (button, or Enter in the replace field), next match out of view, below or above | The page scrolls to it and stays there, with the same placement as Enter in the find field: the middle of the window |
| Replace by the same text, next match out of view | The same, whether or not the host sends a content update afterwards |
| The next match is already in view | The page does not move |
| The next match is in a folded section | The section unfolds and the match is in view |
| The next match is in a table or code block scrolled sideways | It is brought into view inside its box, as today |
| The height of the page changes just after | The match stays in view (CR-675's rule) |
| The host refuses the replacement | The page and the current match do not move |
| No match is left | The page does not move; the bar says "No results" |
| The bar was closed before the new content arrived | The page does not move |
| Replace all, with or without matches left over | The page does not move; the bar makes the first match left current, as today |
| A content update that does not come from Replace (typing in the text editor, a refresh) | Unchanged: the reading place is kept, even with the bar open |

The scroll serves one replacement only: a later update never triggers it again. This includes a Replace or a
Replace all that changed nothing, which today leaves `desiredIndex` set for the next update.

The new position becomes the page's anchor and is reported once, like any scroll the reader asks for. So when
the preview leads the text editor, the text editor follows to the next match.

### 3. Suggested way

The results above are fixed; the way is the Coder's choice. The first two points were tried in memory on the
cases that send new content, where they brought every out-of-view match into view. The others were not tried.

- `findBar.ts`: `findMatches` notes that its search consumed the `desiredIndex` of a Replace, not of a Replace
  all. A new method of `FindBar` then shows the current match through `hooks.ownScroll(scrollToCurrent)`, once,
  if the bar is open.
- `contentPatch.ts`: `initializeContent` calls that method right after `rt.scroll.restoreState()`. Calling
  `ownScroll` inside `refresh()` is not enough: `restoreState()` runs after it and applies `initialAnchor`.
- `findBar.ts`: `replaceCurrent` passes index 0 when the replaced match is the last one.
- Same text: only the host knows whether the source changes. `handleFindReplace`
  (`src/session/features/sourceEdits.ts`) can compare the planned edits with the text, as `applyWrittenEdits`
  does. When none changes it, the host answers success without applying them and says so in
  `previewFindReplaceResult` with an optional field. The page then moves on at once, and leaves nothing pending.

For the last point, the VS Code host (`src/host-vscode/documents.ts`) hands such an edit to VS Code today. Whether VS
Code then reports a change was not checked. If it does, the update has no changed block, so `find.refresh()`
does not run, and it can carry the old reading place, which would take the page back. Not applying the edit
avoids both, as the embedded host already does.

### 4. Requirements and documents

- `SwRS-MDOKFSTUDIO-PREVIEW-042`: a new scenario for the match chosen and shown after Replace, with the wrap,
  the same text, Replace all and the other boundaries above. The S4 row on a content update says it is about
  updates that do not come from Replace. Verification notes for the new tests.
- `SwRS-MDOKFSTUDIO-PREVIEW-043`: a row for a replacement that leaves the source as it was, if the host's
  handling or answer changes.
- `SwRS-MDOKFSTUDIO-WORK-020`, S4: a row for this scroll, which wins over the anchor of the new render.
- Markers `@implements_req` and `@tests_req` at the code and at each test, `just requirements-update`, and a
  dated entry in `requirements/tiers/log.md`.
- `docs/scroll-anchoring.md`: R5 names this scroll; R6 names it as an exception to `initialAnchor`; "Tests"
  names the new file.
- `docs/user/find.md`, "Replace": the page shows the next match, and after the last match the bar goes to the
  first.
- `CHANGELOG.md`, Unreleased: one `fix:` line that covers the match in view, the wrap and the same text.

## Out of scope

- A page that moves after Replace all.
- A replacement that contains the query more than once, and a regular expression replacement such as `$1` whose
  result matches the query again: except for the wrap and the same text, the match chosen is today's.
- Where a match is placed in the window, and smooth scrolling.
- A full reload of the preview, which closes the find bar.
- The page's `focus()` calls: inbox item `page-focus-scrolls-taken-back`.

## Evidence

C1, C2, C3, C9 and C10 fail on the base and pass at the head. C4 passes on both.

- **C1**: Chromium with the real page and the real host, in a new file, for example
  `test/host-web/findReplaceInChromium.test.ts`, on `hostPage.ts`. With a next match more than one window away,
  after Replace by Enter and by the button, the current match is in the window, the bar shows the expected
  count, and the text has only that match replaced. A second Replace shows the match after it. The file joins
  `test:breakout` in `package.json` and the list in `test/build/test_workflows.py`.
- **C2**: same file: the replacement that matches the query again, and a next match in a folded section. Each
  ends with the current match in the window.
- **C3**: page test, in `test/page/ownScroll.test.ts`: after Replace, a content update that carries the old
  `initialAnchor` leaves the page on the next match. The position is reported once, and a height change just
  after keeps the match in view.
- **C4**: page tests of what must not move: next match already in view, refused replacement, no match left, bar
  closed before the update, Replace all with matches left over, an update that does not come from Replace. The
  existing test "a search run again for a content update leaves the reading place to the anchor" passes with no
  assertion changed.
- **C5**: page tests: after a Replace by the same text, and after a Replace all that changes nothing, a later
  unrelated content update neither scrolls the page nor changes the current match.
- **C6**: a real VS Code window, in `test/integration/findInPreview.test.ts`, with the text editor beside the
  preview and a next match more than one window away. After one Replace the match is in the window. After one
  Replace by the same text the bar has moved on, the match is in the window and the document is unchanged. The
  test leaves the document as it found it, since the stress plan repeats this scenario. The same test is run on
  the base and its result is given, pass or fail. This job does not run on a pull request:
  `gh workflow run ci.yml --ref <branch> -f heavy=true`.
- **C7**: the tests of CR-675 (`ownScroll.test.ts`, `ownScrollInChromium.test.ts`) and
  `test/page/modules/findBar.test.ts` pass with no existing assertion changed.
- **C8**: `just requirements-lint` and `just check` pass, then `just preflight`, or the pull request's CI is
  green at the same commit.
- **C9**: the wrap. In the Chromium file of C1, replacing the last of several matches makes the first one
  current ("1 of N") and shows it in the window, with a replacement that does not match the query and with one
  that does. In `findBar.test.ts`, the only match replaced by a text that still matches stays current.
- **C10**: the same text. In the Chromium file of C1, a Replace by the same text on the first of three matches
  shows "2 of 3" with the match in the window, on the last one it shows "1 of 3", and the text is unchanged.
  In `findBar.test.ts`, `$&` with the regular expression option also moves on. A test of the match over a wrapped
  line break shows that the source is changed and the bar moves on by one match, not two. A page test shows that
  an update with no changed block and the old `initialAnchor`, received after the move, does not take the page
  back; if the host no longer applies such an edit, a session test that it applies none replaces this page test.

## Open questions for the Chief of Staff

None. The three questions of the first version are answered in `02-answers.md` and are decisions 2 to 4 above.
