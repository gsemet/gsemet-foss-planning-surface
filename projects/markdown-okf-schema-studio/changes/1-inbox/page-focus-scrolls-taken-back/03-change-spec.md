# Keep the page where a focus move put it after a height change

Source: `intake/request.md`, `02-answers.md`. Code read at `main` `2ad92058`. Follow-up of CR-675
(`page-own-scrolls-taken-back`, PR #792, merged), which left the focus moves out.

## Goal

When an action of the reader moves the focus to an element out of view (the next radio option, a new item of a
list field), the browser scrolls the page to it. The page must stay there, even when its height changed just
before or changes just after. Today that scroll can be taken back, leaving the focused element out of view.

This is read in the code; nobody has seen it fail. The work therefore starts with a run that shows which calls
move the page, and only those are changed.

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

## Decisions (owner)

- 2026-12-23: keep the scroll. A focus move that scrolls on purpose keeps the page where it was put.
- 2026-12-23: start with a run that shows which focus calls move the page; change only those.
- 2026-12-24: treated now, in batch-16.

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
- The run also starts from `grep -rnE "\.focus(\?\.)?\(" src/page` at the head under test, so a call added since
  `2ad92058` is not missed.
- For each call that moves the page, a second run adds a height change in the same frame and records where the
  page rests, and whether the scroll is reported.
- Output: one table in the CR's evidence, a line per call: action, `scrollY` before and after, moves or not,
  taken back or not. A state the reader cannot reach is written as such, with the reason.

### 2. The calls that move the page

Each call the run shows moving the page goes through `ownScroll`; the others stay as they are.

- `frontmatterListEditor.ts` and `hostDialogs.ts` have `rt`: they call `rt.scroll.ownScroll`.
- `findBar.ts` already has `hooks.ownScroll`.
- `checkboxes.ts`, `tabs.ts`, `codeCopy.ts` and `inlineThread.ts` receive the function through their options or
  parameters, wired in `src/page/runtime.ts` as for `labelRename.ts`. No layer exception is added.
- Only the `focus()` call goes inside `ownScroll`. A handler of `blur`, `focusin` or `focusout` that runs during
  the call may scroll the page itself: the run says so if one does, and that scroll must not be kept as the
  page's own.
- No `preventScroll` is added: the element that takes the focus must still come into view.
- `ownScroll` itself does not change. If the run shows that it does not suffice, stop and report to the Chief of
  Staff.

If the run shows that no call moves the page, `src/` does not change: only the texts of section 3 do, and the
Coder reports it before going on.

### 3. Requirements and documents

- `SwRS-MDOKFSTUDIO-WORK-020`, S4: the row "a scroll the page makes on purpose" also names the focus moves
  changed. In the Known issue on the browser's own scrolls, the last sentence, on the `focus()` calls, is
  removed; the rest stays. Verification notes name the new tests.
- The requirement of each changed action gets a verification note: `MDEXT-006` (radio), `MYST-023` (tabs),
  `GFM-010` (Copy button), `FM-026` (list field), `REVIEW-030` (inline thread), `PREVIEW-041` (find bar),
  `EMBED-022` (dialogs), all `SwRS-MDOKFSTUDIO-`. Only those whose call changed.
- Markers `@implements_req` and `@tests_req`, `just requirements-update`, a dated entry in
  `requirements/tiers/log.md`.
- `docs/scroll-anchoring.md`: the second exception of R6 also covers the focus moves.
- `CHANGELOG.md`, Unreleased: one `fix:` line that names only the actions the run showed taken back. No line if
  there is none.

## Out of scope

- Scrolls the browser makes itself (caret while typing, Tab, dragging a selection): still a Known issue.
- `focus()` calls that already pass `preventScroll: true`.
- Where the browser puts the focused element, and which element takes the focus.
- The rules of CR-532 (reader's scroll, 400 ms) and the scrolls CR-675 already treats.
- "Replace, then go to the next match": inbox item `replace-then-next-match-out-of-view`.

## Evidence

- **C1**: the table of the run on the base, complete against the `grep` of section 1, with the commit, the
  Chromium version and the script or test that produced it.
- **C2**: each call of that `grep` at the head either goes through `ownScroll` and is "moves" in C1, or is
  unchanged with its reason. No call that does not move the page was changed.
- **C3**: page tests in `test/page/ownScroll.test.ts`, one per changed call, with a height change in the same
  frame: the page rests, and reports, as the same action does with the change already settled. Each fails on
  the base and passes at the head; one that passes on the base is named, with why.
- **C4**: page tests: a changed call whose element is already in view keeps nothing, and the stored anchor is
  applied again. With the list field open, a second height change leaves the focused item where the scroll put it.
- **C5**: Chromium, in `test/page/ownScrollInChromium.test.ts` (already in `test:breakout`, run by
  `just ci-visual 1`), with the probe of `scrollProbe.ts`: if they are among the changed calls, an item added to
  a list field taller than the window, and an arrow key in a radio group taller than the window during a height
  change. The focused element is in the window and the position is reported. If one of them is not changed,
  another changed call takes its place, when there is one. Result on the base beside it, 10 runs of 10 at the
  head, and the time of the file before and after.
- **C6**: the existing tests of `ownScroll.test.ts`, `ownScrollInChromium.test.ts`, `runtimeScroll.test.ts` and
  `readerScrollInChromium.test.ts` pass with no assertion changed.
- **C7**: `just requirements-lint` and `just check` pass, then `just preflight` passes or the pull request's CI is
  green at the same commit.

If no call moves the page, C3, C4 and C5 do not apply; C1, C2, C6 and C7 do.

## Questions for the Chief of Staff

1. **Closing the find bar or a dialog.** Read in the code, not run: when the focus was on a block before
   Ctrl+F, Escape gives it back to that block and the browser scrolls there, so the page leaves the match just
   found. This happens with no height change too. This change would make that scroll reliable. Is it wanted, or
   should Escape leave the page on the match? Proposed: keep today's behaviour here, and file a separate inbox
   item if the run confirms it.
