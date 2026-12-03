## Summary

Review threads started in the preview were stored in `<name>.comments.json` next to the document,
placed by line numbers and a quote. A plain editor or an agent that rewrote the text made the two
files drift apart. Threads are now written into the Markdown file itself, in HTML comments the
preview hides, so a thread follows its passage through any rewrite that keeps its markers.

Fixes #604

## Deliverables

One thread is a start marker, an end marker and a thread block:

```markdown
Select a sentence. <!-- COMMENT:t_1a2b3c4d:start -->This passage is under
review.<!-- COMMENT:t_1a2b3c4d:end --> The next sentence.

<!-- COMMENT:t_1a2b3c4d:thread
<comment id="c_5e6f7a8b" name="Ada" date="2026-12-03T13:00:00.000Z">
Can we clarify this passage?
</comment>
-->
```

A comment is an ordinary edit of the open document: one undo step, saved by you or by autosave.

```mermaid
flowchart LR
  page[page: comment box and highlights] -->|selection| host[session/features/comments.ts]
  host --> doc[documentComments.ts]
  doc --> plan[core/comments: inFileThreads, inFilePlacement, inFileSource]
  plan --> buffer[(open document buffer)]
  host -->|read only, moved on first action| json[(.comments.json)]
  render[core/render/commentMarkers.ts] --> page
```

| | Before | After |
| --- | --- | --- |
| Where a new thread is stored | `<name>.comments.json` | the Markdown file |
| What places it | lines, quote, context | two markers with the thread ID |
| When it is written | at once, to the JSON file | in the editor buffer, saved like any edit |
| Existing `.comments.json` threads | | still shown; moved into the document on reply, resolve or reopen |
| `preview.showComments` off | chips and marks hidden | no threads shown and none created |
| Thread button and `/thread` | `<!-- THREAD` comment | the new format around the block |

## Approved requirements changed

The maintainer agreed to these changes before the work; this pull request requests their review.

- `StRS-MDOKFSTUDIO-REVIEW-001`: threads are read from the document (a comments file stays
  readable); a thread with missing, duplicated or misordered markers is listed as orphaned with its
  reason and kept.
- `StRS-MDOKFSTUDIO-REVIEW-003`: a change is written into the open document as one undo step; no
  comments file is created; a thread of one moves into the document on its first action.
- `StRS-MDOKFSTUDIO-REVIEW-012`: the setting turns review threads off entirely; it still hides the
  gray chips of ordinary HTML comments.
- `StRS-MDOKFSTUDIO-REVIEW-015`: the Thread action inserts a thread in the new format; existing
  `<!-- THREAD` comments are shown, answered and deleted as before.

## Blast radius

Grade: **3**. It changes where review data is written (into users' Markdown files). A revert
restores the old code, but threads already written into documents would then show as nothing (they
are HTML comments) and threads moved out of a JSON file would not return to it.

## Autonomous decisions

Rules of the format and of the gaps in the specification:

- The Thread button puts markers around the block and the thread block below, so one format covers
  every thread.
- Existing `<!-- THREAD` comments are not converted: they have no passage to convert.
- The first reply, resolve or reopen of an orphaned comments-file thread appends it at the end of
  the document without markers: nothing is guessed.
- A comments file whose last thread leaves is kept with an empty list; a renamed document still
  takes its comments file along.
- A selection edge that cannot take a marker widens the thread to the whole top-level block, the
  only placement that cannot change the rendered page.
- No Comment button over code, diagrams and math, as before; tables get a whole-table thread.
- Undo after a comments-file thread moved removes it from the document while the JSON entry is
  gone (Redo brings it back).
- A comment is still refused on a never-saved document.
- With the setting off, the gray chips of ordinary comments stay hidden as before.

Implementation:

- The selection is mapped to source offsets with the rendered-to-source alignment used by "Copy as
  Markdown", not the find-and-replace mapping, which cannot cross formatting.
- On an orphaned thread of the document, reply, resolve, reopen and delete work on your act; a
  thread block with a duplicated ID or that cannot be parsed refuses all four.
- Thread on a nested block (list item, cell) wraps the whole top-level block; on an unchanged
  nested editor the comment box takes the first message; it is not offered with nothing to wrap.
- Text typed in an inserted thread block is escaped on save, so a typed literal `&amp;` reads as `&`.
- When the two selection edges are in different blocks, only the failing edge widens; blank lines
  at the end of a block range are ignored; inside a raw `<details>` the thread block stays inside.
- A new thread block goes after the thread blocks and stand-alone end markers that follow its block.
- The 1000-thread limit is refused with "the document holds too many threads.".
- A comments-file quote that is not found or is ambiguous in its block takes the whole block; an
  anchor that cannot be placed refuses the move; an ID already used or outside the accepted form is
  replaced; offset dates are converted to UTC.
- Delete of a comments-file thread is not refused by an open Markdown edit.
- An unreadable comments file keeps the last read threads; with the setting off it is not read.
- Every change of the shown document posts its threads again.
- The page generates the new IDs; a duplicated thread ID is keyed `id#2` on the page.
- Document threads claim highlighted text before comments-file threads; a range with no text shows
  a badge on its first block; an orphan entry shows its reason in place of the quote.
- The comment box stays open when the setting is turned off while it is open.

Tests and requirements:

- Requirements `SwRS-MDOKFSTUDIO-REVIEW-225` to `-230` are new (proposed);
  `SwRS-MDOKFSTUDIO-REVIEW-119` is rewritten (a save never writes a comments file), so two of its
  scenario tags are gone; `SwRS-MDOKFSTUDIO-TRUST-005` and the comparison page are updated too.
- Three tests of writes on save are removed with that behaviour; the existing table-comment undo
  scenario now also covers a document thread orphaned by removing its row.

## Known gaps

- **UNVERIFIED:** a one-comment save on a large document restyles few elements. The new test covers
  the thread update only; the whole save, with the document edit, restyled about 24,000 elements
  against a limit of 100.
- **UNVERIFIED:** the real VS Code tests and the visual tests of this change have not run yet.

<details>
<summary>Details</summary>

## Changes

- `src/core/comments/inFile*.ts`: format, parsing with states and orphan reasons, escaping, limits,
  selection-to-source mapping, marker placement, edit plans, move of comments-file threads.
- `src/core/render/commentMarkers.ts`: markers render as empty hidden elements; a thread block
  renders nothing.
- `src/session/features/comments.ts`, `documentComments.ts`: threads read from the document on
  every change, merged with read-only comments-file threads; actions edit the buffer only. Saving a
  document no longer writes the comments file.
- `src/page/`: highlight between the markers, orphan reasons, Comment button rules, whole-table
  comment, new Thread action.
- User documentation, README, writing skill, glossary, `preview.showComments` description,
  CHANGELOG.

## Human decisions

- Existing `.comments.json` threads are read-only: no migration command.
- One format; old `<!-- THREAD` comments are still read.
- `preview.showComments` turns the whole feature on or off, on by default; no more JSON storage.
- Code blocks, diagrams and tables are anchored around the whole block for now.
- A comment is written like any edit, and saved by you or autosave.
- The first action on a comments-file thread moves it into the Markdown and removes it from the
  JSON file.
- The tag is the `COMMENT` form: start marker, end marker, thread block.
- The four approved requirement changes listed above.

## Impacts

- New threads appear as hidden comments in the Markdown source and in Git diffs; a renderer that
  escapes raw HTML shows them as text.
- Commenting makes the document dirty; no `.comments.json` is created.
- Screenshots: not attached yet.

## Test plan

- [ ] New or changed tests (they fail on the previous code)
- [ ] Requirements: SwRS updated or added, markers in code and tests, `just requirements-update`
- [ ] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [ ] Local gates
- [ ] Review
- [ ] Verified
- [ ] CI green

## Internal references

CR-543 comments-in-file.

</details>
