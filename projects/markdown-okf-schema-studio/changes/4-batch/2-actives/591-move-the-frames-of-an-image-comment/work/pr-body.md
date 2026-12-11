## Summary

A reviewer can draw frames on a picture to comment on a part of it, but the frames were then fixed
for life: a frame drawn a little off, one too many, or a picture replaced under a new address could
only be fixed by deleting the thread and losing its discussion. This pull request lets the reviewer
correct the frames of a saved comment, with the pointer, while its popover is open.

It is stacked on #677, which adds the frames; only the commits on top of that branch are new here.

## Deliverables

With the popover of an image comment open, the reviewer can:

- drag a frame to move it, or drag one of its eight grips to resize it;
- remove a frame with its **×** (the last frame has none);
- drag on the picture to add a frame (up to 20), to give frames to a comment on a whole picture
  whose two markers surround that picture only, or to set a new target when the old one is not found.

Each change writes only the `<target>` element of the thread, as one undo step. The picture, its
Markdown and the comment markers are never altered.

```mermaid
sequenceDiagram
    participant Reviewer
    participant Page as Preview page
    participant Host as Extension
    participant File as Markdown file
    Reviewer->>Page: drag a frame, release
    Page->>Host: previewCommentRetarget (rank, picture, native size, frames)
    Host->>Host: check the picture, check changed or new frames
    alt accepted
        Host->>File: rewrite the target element (one undo step)
        Host-->>Page: threads posted again
    else refused
        Host-->>Page: reason, frames go back
    end
```

## Changes

- Page: new module `src/page/modules/imageRetarget.ts` (move, resize, remove, draw), with grips and
  remove controls on the existing frame overlay.
- Protocol: the existing `previewCommentRetarget` message accepts an image target.
- Host: `src/session/features/imageComments.ts` plans the write. A frame equal to a stored one is
  written as stored, byte for byte; only changed or new frames are checked against the picture size.
- A new frame drawn to the edge of a picture whose size has more than two decimals can now be
  saved (it was refused).
- User guide, glossary and requirements updated.

## Impacts

The popover of an image comment being edited is placed beside its picture, or above or below it, so
that, when there is room, it does not cover the frames. No rendered syntax changes: files written by the previous version
are read as before.

| Open popover | Before (`b2fce84`) | After (`9a0b9e6`) |
| --- | --- | --- |
| Light | ![before light](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/2cabda4a4832fdb5c1c6d2ba2f14c89855007477/before-popover-light-b2fce84.png) | ![after light](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/2cabda4a4832fdb5c1c6d2ba2f14c89855007477/after-popover-light-9a0b9e6.png) |
| Dark | ![before dark](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/2cabda4a4832fdb5c1c6d2ba2f14c89855007477/before-popover-dark-b2fce84.png) | ![after dark](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/2cabda4a4832fdb5c1c6d2ba2f14c89855007477/after-popover-dark-9a0b9e6.png) |

## Blast radius

Several features share the comment popover and the thread block writer, so a revert needs the
comment checks run again; files already written stay readable.

Grade: 2

## Autonomous decisions

- A mouse click on a picture the open comment can take frames on, or on one of its frames, leaves
  the popover open (it closed it before). Enter and Space still open and close it. On a linked
  picture, such a click on the open comment's highlight, outline or frame does not follow the link.
- The popover of an image comment goes beside its pictures, else below or above them (shorter if
  needed) so the frames stay reachable; when no side has room it can still cover them.
- Dragging, rather than clicking, another picture of the open comment closes the popover like a
  press outside it.
- The zoom and width checks of a moved frame run in a Chromium page test
  (`test/page/modules/imageRetarget.test.ts`).

## Known gaps

- Mouse or pen only: frames cannot be moved, resized or drawn by touch, and there is no keyboard
  way to change them.
- **To fix before merge:** the user guide says each change "is written to the file at once". It
  edits the open document; the file is not saved until you or autosave save it.
- After a refused change, opening another comment from its highlight, badge or entry and coming back
  can show the old reason again.
- The user guide does not say that a click on a frame of the open comment does not follow the link
  of a linked picture.

## Test plan

- [x] New or changed tests (they fail on the previous code, except one session guard that already passed;
      the real VS Code scenario ran at the head only)
- [x] Requirements: SwRS updated or added, markers in code and tests, `just requirements-update`
- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [x] Local gates at `9a0b9e6`: `just preflight` passed (on Windows: static and security stages),
  `just requirements-ids-check` passed
- [x] Review: approved, committed as `9a0b9e6`
- [ ] Verified: not yet, one sentence of the user guide is wrong (see Known gaps)
- [x] CI green: pull request checks and the full run 48715246754 at `9a0b9e6`

## Internal references

CR-591 `image-comments`.
