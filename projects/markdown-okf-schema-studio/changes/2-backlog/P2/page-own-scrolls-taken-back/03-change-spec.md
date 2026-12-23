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

## Decision (owner, 2026-12-23)

"Garder le défilement": right after a height change, the page stays on the match or block asked for, for
every deliberate scroll of the page.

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
| `src/page/modules/findBar.ts`, `scrollToCurrent` (2 calls) | Typing a query, Enter, Shift+Enter, F3, an option |
| `src/page/features/blockSelectionView.ts`, `focusSelectionEnd` | Block selection, also after a move or delete |
| `src/page/features/blankLines.ts`, `select` | Blank line selection |
| `src/page/features/structuralNavigationView.ts`, `takeFocus` | Structural navigation |
| `src/page/features/editMode.ts`, `openMappedEditor` with `reveal` | Opening the editor of another block |
| `src/page/features/pageInput.ts`, the issue badge | Going to the first row with a problem |
| `src/page/modules/labelRename.ts`, `place` | Making room for the rename field |

`focus()` calls without `preventScroll` that can move the page to an element, all through the helper:
`checkboxes.ts` (radio arrows), `tabs.ts`, `codeCopy.ts`, `inlineThread.ts`, `commentCompose.ts`,
`commentThreads.ts`, `labelRename.ts`, `frontmatterListEditor.ts`, `frontmatterValueEditor.ts`, `tocColumn.ts`
(rail), and the focus given back by `findBar.ts` (`close`) and `hostDialogs.ts` (`closeDialog`). A call whose
element is always in the window (the find field, the buttons of a modal dialog) stays as it is.

Modules that do not see `rt` receive the helper through their options (`FindHooks`, `LabelRenameOptions`),
wired in `src/page/runtime.ts`. No layer exception is added.

### 3. Scrolls that already store their anchor (`scrollCore.ts`)

`revealAt` (contents column, links), `navigateToAnchor` and `revealPositionSilently` (line marker) measure
again before they compute a target or read a line, when blocks moved since the last measure. The heading,
link target or line then rests where it does with no height change. `revealPositionSilently` still posts no
`previewScroll`.

### 4. Unchanged on purpose

- `findBar.refresh()`, the search run again after a content update: the reader did not ask to move. It does
  not use the helper, and `initializeContent` (`contentPatch.ts`) still restores the reading place after it.
- `slashMenu.ts`: its `scrollIntoView` moves the list of the menu, not the page.

### 5. Requirements and documents

- `SwRS-MDOKFSTUDIO-WORK-020`, S4: rows for the deliberate scroll (kept, anchor, reported) and for the one
  that moves nothing. The row on layout scrolls says "no input of the reader and no scroll the page made on
  purpose". The Known issue "a scroll the page makes itself..." is removed.
- `SwRS-MDOKFSTUDIO-PREVIEW-042` (S2), `SwRS-MDOKFSTUDIO-PREVIEW-038` and `SwRS-MDOKFSTUDIO-WORK-033`:
  verification notes for the new tests.
- Markers `@implements_req` and `@tests_req`, `just requirements-update`, a dated entry in
  `requirements/tiers/log.md`.
- `docs/scroll-anchoring.md`: R6 names this second exception; "Tests" names the new files.
- `CHANGELOG.md`, Unreleased, one `fix:` line that names the folded section, the case readers meet.

## Out of scope

- CR-532's rule for the reader's scroll, its 400 ms, and the choice between its rules (a) and (b), which the
  request mentions and the answers do not reopen.
- Where each action puts its target (middle, nearest edge, reading line).
- Smooth scrolling: these scrolls stay immediate.

## Evidence

Each behaviour test fails on the base and passes at the head.

1. **Page tests** in a new file, for example `test/page/ownScroll.test.ts` (`runtimeScroll.test.ts` has 1407
   lines for a limit of 1500), on `test/page/runtimeHarness.ts`:
   - each row of the table of section 1;
   - each caller of the first table of section 2, with a height change in the same frame;
   - at least the radio arrows, the tabs and the focus given back by the find bar for the `focus()` calls;
   - `findBar.refresh()` during a content update leaves the reading place as on the base.
2. **Chromium**, a new file, for example `test/page/ownScrollInChromium.test.ts`, added to `test:breakout` in
   `package.json` (run by `just ci-visual 1`), with `--disable-smooth-scrolling`:
   - find bar, Enter in the frame of a height change: the match is in the window and the report carries that
     position. It proves by the order of events that the window was hit, as `hitWindow` does in
     `readerScrollInChromium.test.ts`; the shared probe moves to a helper and is not copied;
   - find bar, the only match in a folded section: unfolded, and the match is in the window;
   - contents column, heading clicked after a height change: same place as with no change, within 1 px;
   - 10 runs of 10 at the head for each; the base result is given beside it.
3. The tests of CR-532 (`readerScrollInChromium.test.ts`, `runtimeScroll.test.ts`) pass with no assertion
   changed, the clamp test above all.
4. `grep -rnE "scrollIntoView|scrollBy\(|\.focus(\?\.)?\(\)" src/page` in the PR's evidence: each line uses
   the helper or has its reason.
5. `test/integration/findInPreview.test.ts` checks that the match of its folded section is in the window, in a
   real VS Code window. That job does not run on a pull request: `gh workflow run ci.yml --ref <branch> -f heavy=true`.
6. `just requirements-lint`, `just check`, then `just preflight`.

## Questions for the Chief of Staff

1. **Scrolls the browser makes itself** (the caret while typing in a field, Tab to a control, dragging a
   selection to the edge): the request names the caret, but the page's code does not make them. Leave them out?
   Recommended: yes, written as a Known issue of `WORK-020`. This specification assumes it.
2. **Section 3** (contents column, links, line marker): the request does not name them; "every deliberate
   scroll" seems to cover them, and the contents column fails in a run. Keep them in this CR? Recommended: yes.
3. **Replace, then the next match**: by code reading, the find bar moves to the next match during the content
   update, and the page then restores the reading place, so a far match may stay out of view. Not run. Same
   CR? Recommended: no, a separate inbox item, because it changes what an edit does to the reading place.
