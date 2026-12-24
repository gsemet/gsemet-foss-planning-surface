# Show the next match after Replace in the find bar

Source: `intake/request.md`, `02-answers.md`. Code read at `main` `2ad92058`, which contains CR-675 (PR #792,
"Keep the page on the match or block it was asked to show"). CR-675 left this case out.

## Goal

When the reader replaces a match from the find bar, the page shows the next match, wherever it is in the
document. Today the bar moves on to it, but the page stays where it was.

## What happens today

It is reproduced. The run used headless Chromium 159, a document of 160 paragraphs and a window 640 px high.
"Zebra" is in paragraphs 40, 100 and 140; paragraph 40 is the current match.

| Action | Bar | Page | Next match |
| --- | --- | --- | --- |
| Replace, with Enter in the replace field | "1 of 2" | stays at 1212 | 2493 px below the top of the window, not visible |
| Replace again | "1 of 1" | stays at 1212 | 3948 px below the top, not visible |
| Replace, with the button | "1 of 2" | stays at 1212 | 2493 px below the top, not visible |
| Replace with "Zebra two", which matches the query again | "2 of 3" | stays at 1212 | 2493 px below the top, not visible |
| Replace the last match (paragraph 140) | "2 of 2" | stays at 4851 | the bar goes back to paragraph 100, 1146 px above the top, not visible |
| Replace, next match in paragraph 43 | "1 of 2" | stays at 1212 | visible: nothing to fix |

Each case was run once. The page script was built from `2ad92058`; the host was the embedded Studio's, from a
build made a few hours earlier. It was not run in a real VS Code window.

The cause, in order:

1. The host answers the replacement. `runReplace` (`src/page/modules/findBar.ts`) keeps the index of the next
   match in `desiredIndex`.
2. The new content arrives about 60 to 140 ms later. `initializeContent`
   (`src/page/features/contentPatch.ts`) calls `find.refresh()`, which searches again and scrolls to the match.
3. Later in the same call, `rt.scroll.restoreState()` applies the reading place the host sent
   (`initialAnchor`), which is the one from before the replacement. The scroll of step 2 is lost.

The timing does not matter: every update that carries a reading place does this.

## Decision (2026-12-24)

Chief of Staff, under the owner's standing decision to keep a deliberate scroll (2026-12-23): after Replace,
the next match is in view. Reproduce first; if it cannot be reproduced, say so and change no behaviour.

The run above reproduces it. The Coder confirms it with the new tests on the base before changing the code.

## What changes

### 1. The page

"Next match" is the match the bar makes current after the replacement, as it chooses it today.

| Situation | Result |
| --- | --- |
| Replace (button, or Enter in the replace field), next match out of view | The page scrolls to it and stays there, with the same placement as Enter in the find field: the middle of the window |
| The next match is already in view | The page does not move |
| The next match is in a folded section | The section unfolds and the match is in view |
| The next match is in a table or code block scrolled sideways | It is brought into view inside its box, as today |
| The height of the page changes just after | The match stays in view (CR-675's rule) |
| The host refuses the replacement | The page does not move |
| No match is left | The page does not move; the bar says "No results" |
| The bar was closed before the new content arrived | The page does not move |
| A content update that does not come from Replace (typing in the text editor, a refresh) | Unchanged: the reading place is kept, even with the bar open |

The scroll serves one replacement only: a later update never triggers it again.

The new position becomes the page's anchor and is reported once, like any scroll the reader asks for. So when
the preview leads the text editor, the text editor follows to the next match.

Suggested way, tried in memory on the cases above, where it brought every out-of-view match into view:

- `findBar.ts`: `findMatches` notes that its search consumed the `desiredIndex` of a Replace. A new method of
  `FindBar` then shows the current match through `hooks.ownScroll(scrollToCurrent)`, once, if the bar is open.
- `contentPatch.ts`: `initializeContent` calls that method right after `rt.scroll.restoreState()`.

Calling `ownScroll` inside `refresh()` is not enough: `restoreState()` runs after it and applies `initialAnchor`.

A replacement that changes nothing (the same text) gets a successful answer but no content update, so
`desiredIndex` stays set today. It must not be left for a later, unrelated update, which would then scroll.

### 2. Requirements and documents

- `SwRS-MDOKFSTUDIO-PREVIEW-042`: a new scenario for the match shown after Replace, with its boundaries. The S4
  row on a content update says it is about updates that do not come from Replace. Verification notes for the
  new tests.
- `SwRS-MDOKFSTUDIO-WORK-020`, S4: a row for this scroll, which wins over the anchor of the new render.
- Markers `@implements_req` and `@tests_req` at the code and at each test, `just requirements-update`, and a
  dated entry in `requirements/tiers/log.md`.
- `docs/scroll-anchoring.md`: R5 names this scroll; R6 names it as an exception to `initialAnchor`; "Tests"
  names the new file.
- `docs/user/find.md`, "Replace": the page shows the next match.
- `CHANGELOG.md`, Unreleased: one `fix:` line.

## Out of scope

- Which match becomes current after Replace.
- "Replace all": it keeps today's behaviour unless question 1 says otherwise.
- Where a match is placed in the window, and smooth scrolling.
- A full reload of the preview, which closes the find bar.
- The page's `focus()` calls: inbox item `page-focus-scrolls-taken-back`.

## Evidence

C1 to C3 fail on the base and pass at the head. C4 passes on both.

- **C1**: Chromium with the real page and the real host, in a new file, for example
  `test/host-web/findReplaceInChromium.test.ts`, on `hostPage.ts`. With a next match more than one window away,
  after Replace by Enter and by the button, the current match is in the window, the bar shows the expected
  count, and the text has only that match replaced. A second Replace shows the match after it. The file joins
  `test:breakout` in `package.json` and the list in `test/build/test_workflows.py`.
- **C2**: same file: the replacement that matches the query again, the last match, and a next match in a folded
  section. Each ends with the current match in the window.
- **C3**: page test, in `test/page/ownScroll.test.ts`: after Replace, a content update that carries the old
  `initialAnchor` leaves the page on the next match. The position is reported once, and a height change just
  after keeps the match in view.
- **C4**: page tests of what must not move: next match already in view, refused replacement, no match left, bar
  closed before the update, an update that does not come from Replace. The existing test "a search run again
  for a content update leaves the reading place to the anchor" passes with no assertion changed.
- **C5**: page test: after a replacement by the same text, a later unrelated content update does not scroll the
  page.
- **C6**: a real VS Code window, in `test/integration/findInPreview.test.ts`: after one Replace whose next match
  is more than one window away, the match is in the window, with the text editor beside the preview. The
  test leaves the document as it found it, since the stress plan repeats this scenario. The same test is run on the base and its
  result is given, pass or fail. This job does not run on a pull request:
  `gh workflow run ci.yml --ref <branch> -f heavy=true`.
- **C7**: the tests of CR-675 (`ownScroll.test.ts`, `ownScrollInChromium.test.ts`) and
  `test/page/modules/findBar.test.ts` pass with no existing assertion changed.
- **C8**: `just requirements-lint` and `just check` pass, then `just preflight`, or the pull request's CI is
  green at the same commit.

## Open questions for the Chief of Staff

1. **Replace all.** When some matches cannot be replaced, the bar makes the first one left current. In the run it
   was 3948 px below the top and the page did not move. Should the page go to it? Recommended: no. The reader
   did not ask to go to a match, and the note already gives the count.
2. **Replacing the last match.** The bar goes back to the match before it, while Enter in the find field wraps
   to the first one. If the replacement matches the query again, the bar stays on the match just replaced.
   Should Replace wrap to the first match? Recommended: a separate item, because it changes which match is
   chosen. This change only shows the match the bar chooses.
3. **Replacing by the same text.** Nothing changes in the document, no update arrives, and the bar stays on
   "1 of 3" although it says "Replaced 1 match". Should it move to the next match? Recommended: a separate item.
   This change only makes sure no later update scrolls because of it (C5).
