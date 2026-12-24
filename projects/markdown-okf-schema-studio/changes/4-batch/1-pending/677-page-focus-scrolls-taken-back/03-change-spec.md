# Keep the page in place when the focus moves or is given back

Source: `intake/request.md`, `02-answers.md`. Code read at `main` `2ad92058`. Follow-up of CR-675
(`page-own-scrolls-taken-back`, PR #792, merged), which left the focus moves out.

## Goal

Two cases, with opposite results:

1. **The focus moves to an element the reader asked for** (the next radio option, a new item of a list field).
   If it is out of view, the browser scrolls the page to it. The page must stay there, even when its height
   changed just before or changes just after. Today that scroll can be taken back, leaving the focused element
   out of view.
2. **The focus is given back when the find bar or a dialog closes.** The page must not move. Today, when a block
   had the focus before Ctrl+F, Escape scrolls the page back to that block, away from the match just found.
   This needs no height change.

Both are read in the code; nobody has seen them fail. The work therefore starts with a run that shows which
calls move the page, and only those are changed.

## What happens today

- After a height change, `stabilizeLayout` (`src/page/features/scrollCore.ts`) runs one settling pass in the
  next animation frame. A scroll that is neither the reader's nor made through `ownScroll` is taken for the
  layout's: the stored anchor is applied again and nothing is reported.
- `rt.scroll.ownScroll(run)`, added by CR-675, runs a deliberate scroll of the page. If the page moved, the new
  place becomes the anchor and is reported once; if it did not, nothing is kept. With an editor open, the edited
  element's kept position follows.
- `focus()` without `preventScroll: true` lets the browser scroll the page. None of these calls uses `ownScroll`.
- With a block or field editor open, the pass puts the edited element back where it was on screen. In a list
  field, adding an item is itself a height change, so that case may need no rare timing. The run checks it first.
- `close` in `src/page/modules/findBar.ts` (Escape and the Close button) and `closeDialog` in
  `src/page/features/hostDialogs.ts` give the focus back with a plain `focus()`. The dialogs are those of an
  embedded page; VS Code never sends the messages that open them.

## Decisions (owner)

- 2026-12-23: keep the scroll. A focus move that scrolls on purpose keeps the page where it was put.
- 2026-12-23: start with a run that shows which focus calls move the page; change only those.
- 2026-12-24: treated now, in batch-16.
- 2026-12-24: Escape in the find bar leaves the page on the match found, even when a block had the focus before
  Ctrl+F. Closing a dialog does not move the page either. The focus is still given back; the page does not
  scroll to it. This is part of this change.

## What changes

### 1. The run, before any change to `src/`

In headless Chromium, on the base, on pages built by `test/page/chromiumPage.ts`. The fake page of
`test/page/runtimeHarness.ts` cannot answer: its `focus()` moves the page for every element, fixed ones included.

For each call below, trigger the real action (key, click, drop, host message) with the element to focus outside
the window, when the reader can reach that state. Record `window.scrollY` just before and just after the call.
The page "moves" when the two differ; the scroll of a box inside the page does not count.

| File | Calls without `preventScroll` | Expected from the code, to confirm |
| --- | --- | --- |
| `src/page/features/checkboxes.ts` | `handleRadioKey`: arrows, Home, End in a radio group | Can move |
| `src/page/features/frontmatterListEditor.ts` | 8 calls: move, drop, end of drag, neighbour, remove, Enter, add, `focus()` | Can move |
| `src/page/modules/tabs.ts` | `choose`: arrows, Home, End in a tab set | Can move |
| `src/page/modules/codeCopy.ts` | Shift+Tab from the Copy button back to the code block | Can move |
| `src/page/modules/inlineThread.ts` | Reply pressed with an empty field | Can move |
| `src/page/modules/findBar.ts` | `close`: focus given back | Can move |
| `src/page/features/hostDialogs.ts` | `closeDialog`: focus given back | Can move |
| `src/page/modules/codeCopy.ts` | Tab from the code block to the Copy button | Fixed on screen: does not move |
| `src/page/modules/findBar.ts` | The 3 calls on the find field | Fixed: does not move |
| `src/page/features/hostDialogs.ts` | The 4 calls inside an open dialog | Fixed: does not move |
| `src/page/modules/commentCompose.ts` | 3 calls in the comment box | Fixed: does not move |
| `src/page/modules/commentThreads.ts` | 2 calls in the thread popover | Fixed: does not move |
| `src/page/modules/labelRename.ts` | The rename field | Fixed: does not move |
| `src/page/modules/tocColumn.ts` | Escape, focus back to the rail | Fixed: does not move |

- `listEditor.focus()` in `frontmatterValueEditor.ts` (opening the field, and the refocus after a refused save
  through `focusControl`) ends in the `focus()` of the list editor: run both paths.
- For the find bar: a block has the focus, Ctrl+F, a query whose match is far from that block, Escape. For the
  dialogs: a `previewConfirm` message, the page scrolled away from the focused element, then Cancel.
- The run also starts from `grep -rnE "\.focus(\?\.)?\(" src/page` at the head under test, so a call added since
  `2ad92058` is not missed.
- For each call that moves the page, a second run adds a height change in the same frame and records where the
  page rests, and whether the scroll is reported.
- Output: one table in the CR's evidence, a line per call: action, `scrollY` before and after, moves or not,
  taken back or not. A state the reader cannot reach is written as such, with the reason.

### 2. The focus moves that scroll on purpose: the scroll is kept

Each call the run shows moving the page goes through `ownScroll`, except the two of section 3. A call that does
not move the page stays as it is.

- `frontmatterListEditor.ts` has `rt`: it calls `rt.scroll.ownScroll`.
- `checkboxes.ts`, `tabs.ts`, `codeCopy.ts` and `inlineThread.ts` receive the function through their options or
  parameters, wired in `src/page/runtime.ts` as for `labelRename.ts`. No layer exception is added.
- Only the `focus()` call goes inside `ownScroll`. A handler of `blur`, `focusin` or `focusout` that runs during
  the call may scroll the page itself: the run says so if one does, and that scroll must not be kept as the
  page's own.
- No `preventScroll` is added to these calls: the element that takes the focus must still come into view.
- `ownScroll` itself does not change. If the run shows that it does not suffice, stop and report to the Chief of
  Staff.

### 3. The focus given back on closing: the page does not scroll

If the run confirms that they move the page, these two calls pass `{ preventScroll: true }` and do not use
`ownScroll`:

- `findBar.ts`, `close`: Escape and the Close button, which share it. The page stays where it is: on the current
  match, or where the reader scrolled since.
- `hostDialogs.ts`, `closeDialog`: every way a confirmation or the file picker closes (an answer, Cancel, Escape,
  a file picked, another dialog that replaces it).

Which element gets the focus back does not change, nor does the refusal of `canRestoreFocus` (an editor whose
final save is on its way). When the height changed just before the closing, the page also stays on the match: the
find bar's own scroll is already the anchor, since CR-675.

If the run shows that no call of sections 2 and 3 moves the page, `src/` does not change: the Coder reports it
before going on, and only the text on the `focus()` calls in the Known issue of section 4 changes.

### 4. Requirements and documents

- `SwRS-MDOKFSTUDIO-WORK-020`, S4: the row "a scroll the page makes on purpose" also names the focus moves
  changed by section 2. In the Known issue on the browser's own scrolls, the last sentence, on the `focus()`
  calls, is removed; the rest stays. Verification notes name the new tests.
- `SwRS-MDOKFSTUDIO-PREVIEW-041`, S1: Escape gives the focus back to where it was, and the page does not scroll
  to it: it stays on the match. Verification note.
- `SwRS-MDOKFSTUDIO-EMBED-022`, S5: when a confirmation or picker closes, the focus goes back to where it was
  and the page does not scroll. Verification note.
- The requirement of each action changed by section 2 gets a verification note: `MDEXT-006` (radio), `MYST-023`
  (tabs), `GFM-010` (Copy button), `FM-026` (list field), `REVIEW-030` (inline thread), all
  `SwRS-MDOKFSTUDIO-`. Only those whose call changed.
- Markers `@implements_req` and `@tests_req`, `just requirements-update`, a dated entry in
  `requirements/tiers/log.md`.
- `docs/scroll-anchoring.md`: the second exception of R6 also covers the focus moves of section 2.
- `CHANGELOG.md`, Unreleased: one `fix:` line. It names the closing of the find bar and of a dialog if the run
  confirmed them, and only the actions of section 2 the run showed taken back. No line if there is none.

## Out of scope

- Scrolls the browser makes itself (caret while typing, Tab, dragging a selection): still a Known issue. So a key
  pressed after Escape acts from the element that got the focus back, and may bring the page to it.
- `focus()` calls that already pass `preventScroll: true`.
- Where the browser puts the focused element, and which element takes the focus.
- The rules of CR-532 (reader's scroll, 400 ms) and the scrolls CR-675 already treats.
- "Replace, then go to the next match": inbox item `replace-then-next-match-out-of-view`.

## Evidence

- **C1**: the table of the run on the base, complete against the `grep` of section 1, with the commit, the
  Chromium version and the script or test that produced it.
- **C2**: each call of that `grep` at the head is one of: through `ownScroll` and "moves" in C1; one of the two
  closings of section 3, with `preventScroll: true` and "moves" in C1; unchanged, with its reason. No call that
  does not move the page was changed.
- **C3**: page tests in `test/page/ownScroll.test.ts`, one per call changed by section 2, with a height change in
  the same frame: the page rests, and reports, as the same action does with the change already settled. Each
  fails on the base and passes at the head; one that passes on the base is named, with why.
- **C4**: page tests: a call changed by section 2 whose element is already in view keeps nothing, and the stored
  anchor is applied again. With the list field open, a second height change leaves the focused item where the
  scroll put it.
- **C5**: Chromium, in `test/page/ownScrollInChromium.test.ts` (already in `test:breakout`, run by
  `just ci-visual 1`), with the probe of `scrollProbe.ts`: if they are among the calls changed by section 2, an
  item added to a list field taller than the window, and an arrow key in a radio group taller than the window
  during a height change. The focused element is in the window and the position is reported. If one of them is
  not changed, another call changed by section 2 takes its place, when there is one. Result on the base beside
  it, 10 runs of 10 at the head, and the time of the file before and after.
- **C6**: the existing tests of `ownScroll.test.ts`, `ownScrollInChromium.test.ts`, `runtimeScroll.test.ts`,
  `readerScrollInChromium.test.ts`, `modules/findBar.test.ts`, `runtimeFindFromBlockEditor.test.ts` and
  `hostDialogs.test.ts` (all in `test/page/`) pass with no assertion changed.
- **C7**: `just requirements-lint` and `just check` pass, then `just preflight` passes or the pull request's CI is
  green at the same commit.
- **C8**: Chromium, in the file of C5: a block has the focus, Ctrl+F, a match far from it, Escape. The bar is
  closed, that block has the focus again, `scrollY` is the same before and after within 1 px, and the place of
  the match is in the window. Once with no height change, once with a height change in the frame of the Escape;
  in the second, the match stays in the window once the page has settled. The first case fails on the base.
- **C9**: Chromium, in the file of C5: a confirmation opened by `previewConfirm` while an element out of the
  window has the focus, closed with Cancel and, in another run, with Escape. The element has the focus again and
  `scrollY` does not change. Fails on the base.
- **C10**: page tests in `modules/findBar.test.ts` and `hostDialogs.test.ts`: the focus is given back with
  `preventScroll: true`, by Escape and the Close button of the bar, and by an answer and Escape in a dialog.

If no call of section 2 moves the page, C3, C4 and C5 do not apply. If the run shows that a closing of section 3
does not move the page, its part of C8, C9 and C10 does not apply. C1, C2, C6 and C7 always do.

## Questions for the Chief of Staff

None.
