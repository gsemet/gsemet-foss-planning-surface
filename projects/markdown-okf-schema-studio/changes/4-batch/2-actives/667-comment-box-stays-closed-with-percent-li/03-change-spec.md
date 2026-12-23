# Open the comment box on a page that holds a MyST comment line

Source: `intake/request.md` and `02-answers.md`. Code read at `main` `b25bc32e` and at the head of
CR-663 (`a26241bb`, PR #781, not merged).

## Goal

A reviewer selects text on a page whose Markdown holds a `% text` comment line, presses Comment, and
the box opens, wherever the line is in the page. Today the button shows and nothing happens.

## Cause

- A `% text` line is rendered as an HTML comment, which stays in the page as a DOM comment node.
- The page reads a selection with `RawCopyTree` (`src/core/mapping/rawCopyTree.ts`) through the adapter
  `domTree` (`src/page/features/rawCopy.ts`). The class treats every node that is not a text as an
  element. For a comment node, `domTree.tagName` then fails with
  `Cannot read properties of undefined (reading 'toLowerCase')`; `hasClass`, `attributeNames` and
  `attribute` would fail too.
- `domTree` has three users: the comment box (`selectionBetween`, called by
  `src/page/modules/commentCompose.ts`), the release of a comment's grip
  (`src/page/modules/textRetarget.ts`) and the raw copy (Ctrl/Cmd+C, `src/page/features/rawCopy.ts`).
  By code reading, when the raw copy fails this way the browser's own copy runs, so the clipboard gets
  the rendered text and not the Markdown. That was not tried in a browser.

When the box stays closed, as CR-663 checked in headless Chromium:

| Place of the `% c` line | `main` | CR-663's head |
| --- | --- | --- |
| Between blocks, under a heading, between two lines, in a list item, quote, note or footnote | No box | Box |
| Last line of the page | No box | No box, for every selection |
| End of a tight list item, or in a definition | No box | No box for a triple click on that item |
| First line of the page, or right after the front matter | Box (no comment node in the content) | Box |

CR-663 only avoids reaching the node. This CR makes the node readable, so the result no longer depends
on the path of the reading.

## What changes

### 1. The adapter (`src/page/features/rawCopy.ts`)

`domTree` answers for a node that is not an element (`nodeType` other than 1) as for a node with no
name, class or attribute:

- `tagName` gives `""`, `hasClass` gives `false`, `attributeNames` gives `[]`, `attribute` gives `null`;
- `isText`, `data`, `parent` and `children` do not change. `children` keeps the comment nodes: the
  offset of a selection point counts every child node, so leaving them out would move the point.

These are the answers the test adapter of `test/core/mapping/rawCopyTreeEquality.test.ts` (CR-663)
already gives. A comment node then adds no text, is no place for an end of a selection, and is not
chrome. `RawCopyTree`, `selectionBetween`, `commentCompose.ts` and `textRetarget.ts` need no change. No
`try`/`catch` is added around the reading.

### 2. Requirements

- `SwRS-MDOKFSTUDIO-REVIEW-014`: a new boundary scenario: given a page that holds a `% text` line, when
  a comment is saved on a selection, the two ends are sent as on the same page without that line, but
  for the source line numbers. CR-663's "Known issue" about this line is removed.
- `SwRS-MDOKFSTUDIO-EDIT-055`: a detail line: a `% text` line in the page does not stop the raw copy.
- The new tests carry `@tests_req` for these. Then `just requirements-update` and a dated entry in
  `requirements/tiers/log.md`.

### 3. Changelog

`CHANGELOG.md`, under `## Unreleased`: one `fix:` line saying that the comment box opens on a page
holding a `% comment` line, wherever the line is. CR-663's `perf:` line ends with "the box now also
opens on most pages holding a `% comment` line [...] (not yet on a page ending in such a line)": that
part is removed, since it is no longer true.

## Decisions (from `02-answers.md`)

- Short name: `comment-box-stays-closed-with-percent-line`.
- Destination: the running batch, batch-16.
- The owner, 2026-12-23: fix it tonight, as a small CR specified without another question; the box must
  open.
- No spec critic: a narrow fix, with the behaviour settled.

## Order with CR-663

Both CRs touch the same area. The code fix is in lines CR-663 does not change, and it is needed with or
without CR-663. The overlap is in the requirement, the changelog and `commentCompose.test.ts`.

- With CR-663 below this branch: remove its Known issue and its changelog words as said above, and
  reuse the `FakeComment` class it adds to `test/page/modules/commentCompose.test.ts`.
- Without it: there is nothing to remove, and this CR adds that small class itself. Whichever CR lands
  second then removes the outdated text when it rebases.

## Out of scope

- How a `% text` line is rendered or escaped (CR-655), and showing it in the page.
- The speed of the comment box and of Save (CR-663).
- Where the host writes a thread's markers. If a selection that spans a `% text` line is refused or
  misplaced after Save, report it with its source text; do not fix it here.

## Evidence

1. **Unit**, `test/page/modules/commentCompose.test.ts`, with the real `domTree`: with a comment node as
   the last child of the content, a selection in a paragraph opens the box and posts its two ends.
2. **Chromium**, a new test file in `test/page/` on the built page (`buildPage`, `openPage`, `launch` of
   `test/page/chromiumPage.ts`), with real selections. The box opens and no page error is raised for:
   - `one / % a comment line / two`, the page of the request: each paragraph, and a selection from the
     first to the second;
   - a page whose last line is a `% text` line: a word, and a triple click on a paragraph;
   - a tight list item that ends with one, and a definition that holds one: a triple click on the item.

   On the page ending in a `% text` line, Save posts the selected passage, and `planNewThread` writes
   the thread around that passage and leaves the `% text` line as it was
   (`test/page/commentInContainerInChromium.test.ts` shows the method).
3. **Raw copy**, in the same Chromium file: on a page ending in a `% text` line, copying a word of a
   paragraph that has bold text puts its Markdown on the clipboard (`text/plain`) and cancels the
   browser's copy. Copying from the first to the second paragraph of the request's page gives the
   source between them, the `% a comment line` line included.
4. **Before and after**: the tests on a page ending in a `% text` line (unit, box and raw copy) fail on
   the code before the change, on `main` as on CR-663's head, and pass at the head. Both outputs are
   shown. A case that already passes on CR-663's head is named as such.
5. The existing tests of the comment box, the grips and the raw copy pass with their assertions
   unchanged.
6. `just check`, then `just preflight` pass (on Windows, its static and security stages), and the pull
   request's CI is green, visual jobs included (`src/page/` is in their scope).

## Question for the Chief of Staff

1. **Base branch.** CR-663 is verified, but it waits for the owner to merge PR #779. Stack this CR on
   CR-663's branch, or start it from `main`? Recommendation: stack it on CR-663. The Known issue and the
   changelog words are then corrected once, with no conflict. The cost is that this fix cannot merge
   before CR-663; if it must ship first, start from `main`.
