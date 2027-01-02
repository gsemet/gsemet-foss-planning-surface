# A block's line stays right after a comment change and a patch

Words used here:

- **Thread change**: a comment created, replied to or deleted that changes only its thread. The page
  takes it in place (`applyThreadChange`, `src/page/features/threadChange.ts`), without a render.
  When the thread block adds or removes lines, the page renumbers the line attributes of the blocks
  below it.
- **Records**: what `installContentMorph` (`src/page/modules/contentMorph.ts`) keeps for each
  top-level block the host sent: its key and its source positions (`Recorded`, in the `sources`
  map). A content patch, by delta (`applyDelta`) or whole (`replace`), compares these records with
  the incoming HTML to decide which block to keep and which line attributes to write on it.
- **Stale record**: a record whose positions are not those the page shows. A patch that then brings
  a block back to the lines the record holds sees no move, writes nothing, and the block keeps the
  wrong `data-line`. An edit of that block then writes at the wrong line.

The code was read at `1e4a54f4` (main) and at the head of CR-633's branch
(`chantier/batch-15/cr-633-the-page-touches-only-the-blocks-an-edit`). Line numbers are those of
`1e4a54f4`.

## 1. Goal

After any sequence of comment changes and edits, a block's `data-line` is its source line, so an edit
of that block writes at the right line. This is a bug fix: no behaviour choice, nothing new is
visible, no command, setting, message or card changes.

## 2. What is already known

The request was filed on 2026-12-16, from an imitation in Chromium, before CR-632 merged
(`e590d28c`, 2026-12-17). CR-632 added `ContentMorph.followThreadChange`
(`src/page/modules/contentMorph.ts:365`), which `applyThreadChange` calls
(`threadChange.ts:350`) right after it renumbers the page. It renumbers each record's positions
(`renumberedPosition`) and its key text when the block holds a tab or radio identifier
(`renumberedSource`, both in `src/page/modules/contentMorphThreadChange.ts`), records the added
top-level markers, and forgets the records of the blocks that got or lost a marker.

CR-632 also added a test of this very case, through `createStudio` in Chromium:
`test/host-web/commentThenEditInChromium.test.ts`, case "a comment is created, then an edit brings
the blocks back to their former lines", which carries `@tests_req SwRS-MDOKFSTUDIO-WORK-015#S16`.
Scenario S16 of `SwRS-MDOKFSTUDIO-WORK-015` already states the expected result (second row).

What is not proven yet:

- The VS Code Studio. The test above runs the web host only.
- Both patch paths. That case does not fix the path its edit takes (`path` is unset), so the whole
  content path (`replace`) may never have been exercised after a thread change.
- A deletion followed by an edit that brings the blocks back. The deletion case edits a block
  elsewhere.
- Edit mode on, with blank-line blocks and insertion bars below the comment. CR-633 adds an in-place
  renumbering of the blank-line blocks after a delta (`blankLines.untouchedBy`, `numberedFor`), a
  second record of lines that a thread change sits between.

The expected outcome is "not reproduced", but the CR is decided by the reproduction, not by this
reading.

## 3. Order

This CR starts after CR-633 is merged, on a branch from `origin/main` that contains it.

- CR-633 edits `src/page/modules/contentMorph.ts`, and its specification forbids another Driver on
  that file beside it. A fix here would land in that file.
- CR-633 does not change the records. Its diff of `contentMorph.ts` only makes `applyDelta` return
  the blocks it added, removed and moved (`change`); `Recorded`, `record`, `followThreadChange`,
  `replace`, `copyPositions`, `shiftRecordedPosition` and `shiftRecordedKey` are unchanged, and it
  does not touch `threadChange.ts` or `contentMorphThreadChange.ts`.
- It does change what follows a delta (blank lines renumbered in place, features treated for the
  changed blocks only). The reproduction must run on that result, not before it.

## 4. What changes

### 4.1 Reproduce in the Studio first

The Driver reproduces in the VS Code Studio, in the integration harness (`test/integration/`, run by
`npm run test:integration`, a real VS Code window), before any code change. The sequences, each in a
document with headings long enough to be rendered by chunks (at least 16,384 characters and 120
lines), with the comment on a passage in the middle so the blocks below change line:

1. A comment created, then an edit that brings the blocks below back to their former lines (the text
   without the thread block, with a block above and one below changed), as the CR-632 case does.
2. The same, with an edit that makes the host send the whole content (no delta). The Driver finds a
   way the Studio itself takes, for example lines added in the first section without a heading, which
   moves the later chunk cuts (known issue of WORK-015), and says which.
3. A comment deleted, then an edit that brings the blocks back to the lines they had with it.
4. Sequences 1 and 3 with edit mode on, with blank lines and an insertion bar below the comment.

For each, the result compares the `data-line` of every top-level block (and of the blank-line blocks
and bars in edit mode) with those of a freshly loaded preview of the same text, and records which
path the patch took (delta or whole). The Driver may run the sequences in a real window by hand
first; the record of what was run and seen goes in `evidence/`.

### 4.2 Not reproduced

When no sequence shows a wrong line:

- No change in `src/`.
- The sequences of 4.1 stay as an integration test, in a file of its own or in
  `test/integration/commentAnchors.test.ts`, listed in `test/shared/e2eGroups.ts` (group
  `review-annotations`) the way the other integration files are. It carries
  `@tests_req SwRS-MDOKFSTUDIO-WORK-015#S16`.
- When the whole content path (sequence 2) or the deletion (sequence 3) is reached by no existing
  Chromium test, a case is added to `test/host-web/commentThenEditInChromium.test.ts` with `path`
  fixed, so the path the Studio takes is pinned in the default CI too and not only in the heavy one.
- The pull request body says why the Studio cannot reach the stale record: `followThreadChange`
  keeps the records with the page after each thread change, on both patch paths.

### 4.3 Reproduced

When a sequence shows a wrong line:

- The failing sequence is kept as the regression test (integration, and its Chromium case in
  `commentThenEditInChromium.test.ts`), red on the head before the fix, the red output in
  `evidence/`.
- The fix makes the records follow every renumbering the page does after a thread change, in
  `followThreadChange` and `contentMorphThreadChange.ts`, or in what CR-633 added for the blank-line
  blocks, as the cause requires. When the page and the record cannot be kept equal, the record of
  the block is forgotten (`sources.delete`, as for a touched block), so the next patch rebuilds it:
  a line number is never left behind.
- The page after the patch equals a freshly loaded page.

### 4.4 Requirements

The Driver reads `requirements/guidelines/requirements.guidelines.md` and
`requirements/guidelines/project.guidelines.md` first and looks up each id in the tree, never from
memory.

- `SwRS-MDOKFSTUDIO-WORK-015`, scenario S16, second row, already says the result. The new tests
  carry `@tests_req SwRS-MDOKFSTUDIO-WORK-015#S16`. When the reproduction finds a path the row does
  not name (the whole content, a deletion, edit mode), the Driver widens the row's input to say so.
- With a fix: the `@implements_req` markers of the code it touches stay or move with it
  (`WORK-015`, `REVIEW-076`), and `requirements/tiers/log.md` gets a dated entry.
- `just requirements-update` runs in both cases.

### 4.5 Changelog and pull request

- Reproduced: one changelog line under fixes, with the pull request number: an edit after a comment
  change could write at a wrong line.
- Not reproduced: no changelog line (nothing changes for the user). The pull request body gives the
  sequences run, the path each took, and why the stale record cannot happen.

## 5. Out of scope

- The cost of an edit after a comment (CR-632, CR-614) and the work the page does after a patch
  (CR-633).
- The chunk cuts that move after lines added without a heading (known issue of WORK-015): used here
  to reach the whole content path, not changed.
- Threads stored in the file, and the comment UI.
- A new CI job, and the release.

## 6. Evidence

Each check reads the files of the head under test, never a copy.

1. The reproduction record of 4.1 in `evidence/`: the sequences, the path each patch took, and the
   lines compared with a freshly loaded preview, on the head that contains CR-633.
2. Not reproduced: the integration test green; a deliberate defect (for example `followThreadChange`
   that leaves the positions of the records as they were) makes it red, the output in `evidence/`,
   the defect not committed. The same defect makes the Chromium case of the path pinned red.
3. Reproduced: the regression test red before the fix and green after, both outputs in `evidence/`.
4. `test/host-web/commentThenEditInChromium.test.ts` and both `editEqualityInChromium` tests are
   green.
5. `just check`, `just requirements-lint`, `just security-scan` and `just preflight` are green, and
   `gh workflow run ci.yml --ref <branch> -f heavy=true` is green at the final head (the integration
   test runs only there). Its URL is in the evidence.

## 7. Questions for the Chief of Staff

None. The answers settle the order, the bug-fix nature and both outcomes; this specification only
names how to reach each path in the Studio.
