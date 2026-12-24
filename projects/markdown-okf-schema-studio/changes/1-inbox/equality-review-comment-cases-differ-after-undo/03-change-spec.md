# Undo gives back the same edit bars after a scroll

Source: `intake/request.md`, `02-answers.md`. Follow-up of CR-673 (PR #794). Code read at `main` `2ad92058`.

## Goal

After an edit is undone, the page is the one a fresh load gives, edit bars included. The nine Studio cases of
`docs/user/review-comments.md` in the edit equality tests, marked to-do today, pass and count.

## What happens today

The request says that undo leaves an extra insert point (the "+" bar between two blocks). The cause is
elsewhere: undo builds the right bars, and the freshly loaded page has too few.

- Edit mode builds bars only for the blocks in the **measured zone**: the viewport and one viewport on each
  side (`src/page/features/handleZone.ts`, `src/page/features/blockLayout.ts`, `SwRS-MDOKFSTUDIO-EDIT-138`).
- A scroll that stays inside the zone does not measure it again (`ensure` in `blockLayout.ts`).
- Turning edit mode on (`applyEditMode` in `src/page/features/editMode.ts`) calls `rt.handleZone.build(true)`,
  which uses the zone as last measured, so possibly the zone of another scroll position.
- A content patch, such as an undo, calls `rt.scroll.measure()` first (`initializeContent` in
  `src/page/features/contentPatch.ts`), so its zone is the one of the current position.

Measured for this specification, on the first case, in a 640 px high Studio frame:

| Page | Scroll | Zone used ends at | Bars after lines |
| --- | --- | --- | --- |
| Loaded, then edit mode turned on | 454 | 1280 (measured at scroll 0) | 1 to 69 |
| Edited, edit mode on, then undone | 454 | 1734 (measured at scroll 454) | the same, then 79, 81, 87, 102 |

The text and the height of the two pages are equal. The missing bars are below the view, which ends at 1094:
the reader sees no difference.

In all nine cases the only difference is these four bars. With the zone measured again just before edit mode
is turned on (a `resize` event sent by the probe), all nine are equal, both with edit mode on and after undo.

The page test (`test/page/editEqualityInChromium.test.ts`) does not see this: its zone covers the whole page.

These runs used the build present in the CR-673 worktree, whose page bundle is older than its last rebase. The
Coder reproduces the nine failures on the base first.

## What changes

### 1. Edit mode measures the zone when it is turned on

When the reader turns edit mode on, the bars and handles are built for the zone of the current scroll
position, as after a content patch. The place is `applyEditMode`, in the branch that calls
`rt.handleZone.build(true)`, or `handleZone` itself.

- `rt.scroll.measure()` tells its listeners, and `handleZone` is one of them: the handles must still be built
  once per toggle, not twice.
- The path of a content patch does not change: `initializeContent` already measures before it builds.
- `threadChange.ts` also calls `build(true)`. It avoids a new measure on purpose, so it does not change.
- Turning edit mode on does not move the page.
- The work of a toggle still does not grow with the document.

### 2. The to-do marks

In `test/host-web/editEqualityInChromium.test.ts`, `divergenceOf` loses its line for shipped documents
(`document.base === undefined`). That line covers two documents:

- `docs/user/review-comments.md`: its nine cases pass with section 1;
- `docs/how-we-test.md`: its nine cases already pass today, in CR-673's evidence and in the probe.

The reason the line gives ("the Studio loads a new document") is no longer true: both documents were patched in
every case. The comment above the function is updated. The marks for the frontmatter and for the `eq` role stay.

`stateOf`, `differenceOf` and the steps of `runCase` do not change: the test is not made more tolerant.

### 3. Requirements and documents

- `SwRS-MDOKFSTUDIO-EDIT-138`, S1: edit mode turned on after a scroll builds the handles of the zone around the
  current position. Its verification notes name the new test.
- `SwRS-MDOKFSTUDIO-WORK-015`, S13: a verification note says that the Studio cases of the two shipped documents
  count.
- Markers, `just requirements-update`, a dated entry in `requirements/tiers/log.md`.
- Changelog: no line, since the reader sees no difference. The pull request says "No user-facing change".

## Decisions

From `02-answers.md`, 2026-12-24:

1. Owner: this item is treated now, in the running batch, batch-16.
2. Chief of Staff: undo must give back the same page as before the edit. The cause is fixed, and the nine to-do
   cases become passing cases.

## Out of scope

- The to-do cases of the frontmatter and of the `eq` role.
- Measuring the zone at each scroll, or removing the bars of blocks that left the zone. So a page where edit
  mode was turned on, then scrolled by less than one viewport, can still gain bars out of view at the next edit
  (question 1).
- The size of the zone.
- The layout of the equality shards and their time limits.

## Evidence

- **C1**: on the base, the nine Studio cases of `docs/user/review-comments.md` fail at "after undo" once their
  mark is removed. At the head they pass, with no to-do. Both outputs are given.
- **C2**: at the head, the nine Studio cases of `docs/how-we-test.md` pass with no to-do.
- **C3**: a new test in `test/page/editHandlesNearViewportInChromium.test.ts`, with the shipped zone margin:
  load, scroll by less than one viewport, turn edit mode on. Every top-level block that starts in the viewport
  or within one viewport of it has its bar. It fails on the base and passes at the head.
- **C4**: in the same situation, the scroll position is the same before and after the toggle, and the handles
  are built once.
- **C5**: the other tests of `editHandlesNearViewportInChromium.test.ts` pass with no assertion or limit
  changed, above all "the elements a toggle and a block open touch do not grow with the size of the document".
- **C6**: the time to turn edit mode on, on a large document, base and head side by side on the same machine,
  with the number of runs. A slowdown beyond the spread of the runs is reported, not hidden.
- **C7**: `just ci-equality 4` passes locally with Chromium, then every `equality` shard is green in CI at the
  pushed head. The only to-do cases left are those of the frontmatter and of the `eq` role.
- **C8**: `just requirements-lint` and `just check` pass, and the pull request CI is green at the same commit.

## Open questions

For the Chief of Staff:

1. The cause is not in undo, and no reader sees the difference. This specification keeps the decision and fixes
   the cause in the product, with one more measure per toggle. It does not promise equal bars out of view after
   every sequence of scrolls (see "Out of scope"). Is that limit accepted? Recommended: yes. The alternative is a
   test that ignores bars outside the view, with no product change.
2. Removing the mark also makes the nine cases of `docs/how-we-test.md` count, which the request does not name.
   Is that accepted? Recommended: yes, they already pass and their stated reason is no longer true.
