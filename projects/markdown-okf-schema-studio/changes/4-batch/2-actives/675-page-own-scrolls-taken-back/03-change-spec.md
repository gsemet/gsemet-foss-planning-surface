# Keep the page on the match or block it was asked to show

Source: `intake/request.md`, `02-answers.md`, and CR-532's archive
(`5-archives/261202-0640-532-scroll-taken-back-after-layout`, its `evidence/`). Code read at `main`
`ea6babe6`. Follow-up of CR-532, which did the same for the reader's own scroll.

## Goal

When the reader asks the page to show something (the next find match, a selected block, a heading of the
contents column), the page goes there and stays there, even when the height of the page has just changed.
Today it can jump back to where it was.

## What happens today

After a height change, `stabilizeLayout` (`src/page/features/scrollCore.ts`) runs one settling pass in the
next animation frame. If a scroll is pending and blocks moved, the pass keeps the scroll only when the reader
made it (wheel, touch, scrolling key within 400 ms, `readerInputAt`). Any other scroll is taken for the
layout's, dropped without a report, and the stored anchor is applied again.

| Case, in headless Chromium | Result | Source |
| --- | --- | --- |
| Find bar, Enter in the frame after a paragraph above was hidden (36 px) | Page back at 164 instead of 4834, match "2 of 11" out of the window | CR-532, `evidence/step3-page-own-scrolls.txt` |
| Find bar, the only match is in a **folded section** | Section unfolds, page stays at 0, match 2532 px down: 2 runs of 2. Same document unfolded: match in the window, 2 of 2 | Run for this specification |
| Contents column, click on a heading right after 36 px, then 146 px, were lost above | Heading rests 36 px, then 146 px, too low; exact with no height change | Run for this specification |

- The folded section needs no rare timing: unfolding is itself the height change. It contradicts
  `SwRS-MDOKFSTUDIO-PREVIEW-042` scenario S2.
- The contents column fails differently: `revealAt` stores an anchor, but reads its line on the positions
  measured before the height change.
- The two runs used the compiled output of 2026-12-17 in the main checkout, not a build of `ea6babe6`. The
  Coder reproduces both on the base first.
- None of this was seen in a real VS Code window.

## Decisions (2026-12-23)

- Owner, "Garder le défilement": right after a height change, the page stays on the match or block asked
  for, for every deliberate scroll of the page.
- Owner, "Tester puis décider", on closing the block editor, the table toolbar and the caret under the
  palette: the Coder runs each; one that rests at the wrong place is fixed, the others are listed as out with
  their reason (section 4).
- Owner, "Séparer", on the `focus()` calls: they leave this change for a second item.
- Chief of Staff: the scrolls the browser makes itself stay out, as a Known issue; the contents column, links
  and line marker are in; "Replace, then go to the next match" is a separate item.

## What changes

### 1. One helper for the page's own scrolls (`scrollCore.ts`)

`ScrollCore` (`src/page/features/pageRuntimeFeatures.ts`) gets one function, for example
`ownScroll(run: () => void)`, that every caller of section 2 uses. Expected behaviour:

| Situation | Result |
| --- | --- |
| The page scrolls on purpose after a height change, before the settling pass | It stays there. That place becomes the anchor, its line read on the new layout |
| The height changes again before the pass | The new anchor is applied: the match or block stays where it was put |
| A block or field editor is open | The edited element's kept position (`state.editAnchor.viewportTop`) follows the scroll |
| `run` does not move the page (the block is already in view) | Nothing is kept: a clamp in the same frame is still the layout's |
| Only the layout moved the page | Unchanged: the stored anchor is applied again, nothing is reported |
| The reader scrolled | Unchanged: CR-532's rule |
| A later scroll in the same frame (the text editor leads, another request) | The last one wins |

The kept scroll is reported once settled, as the same scroll is today with no height change: `previewScroll`
when the preview leads the editor, else `previewState`.

Suggested way: read `window.scrollY`, call `run`, and if the page moved, measure again when
`blocks.moved()`, take the anchor at once with `lineAtScroll`, and forget `expectedScroll`. The pass must
then not lose the report. This needs no timer. A time mark like `READER_INPUT_MARK_MS` is not suitable: it
would also keep a clamp that follows the scroll.

### 2. The callers

`scrollIntoView` and `scrollBy`:

| File | Action |
| --- | --- |
| `src/page/modules/findBar.ts`, the 2 calls of `scrollToCurrent`, only for the entries below | Going to a match |
| `src/page/features/blockSelectionView.ts`, `focusSelectionEnd` | Block selection, also after a move or delete |
| `src/page/features/blankLines.ts`, `select` | Blank line selection |
| `src/page/features/structuralNavigationView.ts`, `takeFocus` | Structural navigation |
| `src/page/features/editMode.ts`, `openMappedEditor` with `reveal` | Opening the editor of another block |
| `src/page/features/pageInput.ts`, the issue badge | Going to the first row with a problem |
| `src/page/modules/labelRename.ts`, `place` | Making room for the rename field |

In the find bar, these entries use the helper:

- typing in the find field, and opening the bar with a query (both run `search(false)`);
- Enter, Shift+Enter and F3 (`move`);
- an option: match case, whole word, regular expression (`toggleOption`, which runs `search(false)`).

`refresh()` stays outside: it runs `search(true)` after a content update, when the reader did not ask to move,
and `initializeContent` (`contentPatch.ts`) restores the reading place after it, as today. Both ways end in
`showCurrent` and `scrollToCurrent`, so the caller must tell them which one it is: wrapping
`scrollToCurrent` alone would take `refresh()` in too.

Modules that do not see `rt` receive the helper through their options (`FindHooks`, `LabelRenameOptions`),
wired in `src/page/runtime.ts`. No layer exception is added.

### 3. Scrolls that already store their anchor

They read their target or its line on positions measured before the height change. When blocks moved since
the last measure, they measure again first:

- `revealElement`, `revealAt` and `navigateToAnchor` (`scrollCore.ts`; contents column, links): before a
  target or a line is computed, `scrollAtLine` of `navigateToAnchor` included.
- The line marker: in `reveal` (`src/page/features/lineMarker.ts`), before `place(true)`. `place` takes the
  position from `rt.scroll.entryForLine`, and measures again only when it opened something that hid the line;
  `reveal` then gives `box.top` to `isOnScreen` and `revealPositionSilently`. Measuring inside
  `revealPositionSilently` would be too late: its position is already computed.

The heading, link target or line then rests where it does with no height change. `revealPositionSilently`
still posts no `previewScroll`.

### 4. Three scrolls to run before deciding

Each calls `programmaticScroll`, then reads a line that may be stale. None was seen to fail.

| Place at `ea6babe6` | Action | Right place |
| --- | --- | --- |
| `src/page/features/blockEditor.ts:106` | Closing a block editor gives back the shift of the palette | The block stays where the reader saw its text |
| `src/page/features/editorChrome.ts:87`, `revealTableToolbar` | The table toolbar appears or changes size | Toolbar fully visible, selected cell in the window |
| `src/page/features/editorChrome.ts:192`, `revealCaretBelowPalette` | The caret is under the palette | Caret in the window, not under the palette |

The Coder runs each on the base with a height change in the same frame, beside a control with none, and
records both. One that rests at the wrong place joins this fix, with a page test that fails on the base. The
others go to "Out of scope" of this specification's result (the PR body), each with its measured reason.

`slashMenu.ts` is not changed: its `scrollIntoView` is there to move the list of the menu, not the page.

### 5. Requirements and documents

- `SwRS-MDOKFSTUDIO-WORK-020`, S4: rows for the deliberate scroll (kept, anchor, reported) and for the one
  that moves nothing. The row on layout scrolls says "no input of the reader and no scroll the page made on
  purpose". The Known issue "a scroll the page makes itself..." is replaced by one on the scrolls the browser
  makes itself (the caret while typing in a field, Tab to a control, dragging a selection to the edge): in the
  frame of a height change, before the pass, they are still taken back to the stored anchor without a report.
  The `focus()` calls of the page have the same possible effect, not seen; the Known issue names them too.
- `SwRS-MDOKFSTUDIO-PREVIEW-042` (S2), `SwRS-MDOKFSTUDIO-PREVIEW-038` and `SwRS-MDOKFSTUDIO-WORK-033`:
  verification notes for the new tests.
- Markers `@implements_req` and `@tests_req`, `just requirements-update`, a dated entry in
  `requirements/tiers/log.md`.
- `docs/scroll-anchoring.md`: R5 ("Programmatic scrolls are silent") says that a scroll the reader asked the
  page for through the helper is reported, unlike the scrolls that apply the anchor or follow the editor; R6
  names this second exception; "Tests" names the new files.
- `CHANGELOG.md`, Unreleased, one `fix:` line. Its wording follows the base result of evidence 5: if the match
  of the folded section is out of the window there, the line names that case first; if not, the line speaks
  only of a height change just before the action and does not say that readers met the folded case.

## Out of scope

- The scrolls the browser makes itself: the caret while typing in a field, Tab to a control, dragging a
  selection to the edge. Known issue of `SwRS-MDOKFSTUDIO-WORK-020`.
- The page's `focus()` calls without `preventScroll`: inbox item `page-focus-scrolls-taken-back`, which starts
  with a run that shows which ones move the page. Read in the code: `checkboxes.ts`, `tabs.ts`, `codeCopy.ts`,
  `inlineThread.ts`, `commentCompose.ts`, `commentThreads.ts`, `labelRename.ts`, `frontmatterListEditor.ts`,
  `frontmatterValueEditor.ts`, `tocColumn.ts`, `findBar.ts` (`close`), `hostDialogs.ts` (`closeDialog`).
- "Replace, then go to the next match": inbox item `replace-then-next-match-out-of-view`.
- Those of the three scrolls of section 4 that rest at the right place on the base.
- CR-532's rule for the reader's scroll, its 400 ms, and the choice between its rules (a) and (b), which the
  request mentions and the answers do not reopen.
- Where each action puts its target (middle, nearest edge, reading line).
- Smooth scrolling: these scrolls stay immediate.

## Evidence

Each test of a changed behaviour fails on the base and passes at the head. The tests of what must not change
(rows marked "Unchanged", the scroll that moves nothing, `refresh()`) pass on both.

1. **Page tests** in a new file, for example `test/page/ownScroll.test.ts` (`runtimeScroll.test.ts` has 1407
   lines for a limit of 1500), on `test/page/runtimeHarness.ts`:
   - each row of the table of section 1;
   - each caller of the table of section 2, with a height change in the same frame;
   - a link (`navigateToAnchor`) and the line marker (`previewRevealLine`), each after a height change: the
     target rests where it does with no height change;
   - `findBar.refresh()` during a content update leaves the reading place as on the base;
   - the run of each of the three scrolls of section 4 on the base, control beside it.
2. **Chromium**, a new file, for example `test/page/ownScrollInChromium.test.ts`, with
   `--disable-smooth-scrolling`. It joins the script that holds `readerScrollInChromium.test.ts` once CR-669
   is merged (`test:breakout` of `package.json` at `ea6babe6`, run by `just ci-visual 1`). The PR gives the
   measured time of the new file and of that script before and after:
   - find bar, Enter in the frame of a height change: the match is in the window and the report carries that
     position. It proves by the order of events that the window was hit, as `hitWindow` does in
     `readerScrollInChromium.test.ts`; the shared probe moves to a helper and is not copied;
   - find bar, the only match in a folded section: unfolded, and the match is in the window;
   - contents column, heading clicked after a height change: same place as with no change, within 1 px;
   - 10 runs of 10 at the head for each; the base result is given beside it.
3. The tests of CR-532 (`readerScrollInChromium.test.ts`, `runtimeScroll.test.ts`) pass with no assertion
   changed, the clamp test above all.
4. `grep -rnE "scrollIntoView|scrollBy\(|programmaticScroll\(" src/page` in the PR's evidence: each line uses
   the helper, measures first (section 3), or has its reason.
5. **Real VS Code window**, `test/integration/findInPreview.test.ts`: the match of the folded section is in the
   window after the query is typed. Today's document is too short to prove it: text without the word "studio"
   is added before "A hidden gem", so that the match, once unfolded, is more than one window (760 px) below
   the top. The test checks that distance. The same test is run on the base in a real window and its result is
   given, pass or fail; it decides the CHANGELOG wording. That job does not run on a pull request:
   `gh workflow run ci.yml --ref <branch> -f heavy=true`.
6. `just requirements-lint`, `just check`, then `just preflight`.

## Open questions

None.
