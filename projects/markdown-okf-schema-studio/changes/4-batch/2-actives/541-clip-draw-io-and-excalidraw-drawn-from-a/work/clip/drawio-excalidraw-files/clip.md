---
title: Feature clip drawio-excalidraw-files
status: draft
date: 2026-12-02
---

# Feature clip: drawio-excalidraw-files

**This is the live storyboard.** The clip is built from this file: edit any row marked
*(on screen)*, save, and run `just clip drawio-excalidraw-files render`, then `check`. Rows marked
*(filmed)* describe the footage of the take: changing them means a new take. `**bold**` in a text
takes the orange accent.

The clip is one continuous shot: the Markdown document in the text editor on the left, Studio on
the right, each half the width of the window. The two directives read on the left and draw the two
files on the right; then one of the files is saved again and Studio draws it again. A light zoom
spans both panes and three marks follow in turn.

## Clip

| Field | Content |
| --- | --- |
| Length | 14 s |
| Size *(on screen)* | 1280x720 16:9 |
| Frame rate *(on screen)* | 15 fps |
| Outputs | silent, loops; MP4 (X, release), WebM (docs site), GIF 960 px (release notes, docs pages) |
| Cards | none |
| Logo | top right |
| Setting filmed | none: every setting at its default (the Cream theme is the default; the files are drawn as saved, on a transparent background) |
| Filmed on | Windows, VS Code 1.147.0, extension 1.14.1 from the Marketplace (no VSIX) |
| Stage | `stage/design-notes.md` open twice, side by side, each half the width of the window: the built-in text editor on the left (the whole text, no scroll), Studio on the right (reading mode, Cream), with `stage/diagrams/flow.drawio` and `stage/diagrams/flow.excalidraw` |

Off camera (`setup`): the document opened in the text editor, Split Editor Right, the right group
reopened with Studio ("Reopen Editor With..."), the two groups evened ("View: Reset Editor Group
Sizes"), Studio in reading mode and in Cream, both drawings drawn, the page at the top, the pointer
parked off the content. The edit of the file in draw.io is not filmed: the scenario writes the saved
file, as a save from the editor would.

## 1. Two directives, two files

![Frame 0: the document's text in the text editor on the left, the flow and the hand-drawn sketch drawn on the Cream page in Studio on the right](frames/start.png)

![Mark 1: an orange outline around the two directive blocks in the text editor](frames/04-mark-1.png)

![Mark 2: an orange outline around the two drawings in Studio](frames/05-mark-2.png)

| Field | Content |
| --- | --- |
| Time | 0 to 5.5 s (no pointer move; the zoom starts at 0.6 s; the two marks run from 1.2 s) |
| Shot *(filmed)* | The text editor on the left shows the heading, a sentence, the `{drawio}` directive with its file and caption, and the `{excalidraw}` directive with its file and caption. Studio on the right shows the same page: the flow drawn from the draw.io file, the hand-drawn sketch drawn from the Excalidraw file, each with its caption, on the Cream page. |
| Text 1 *(on screen)* | Two **directives** name a draw.io file and an Excalidraw file |
| Zoom | both, hold to 13.2 s |
| Mark 1 *(on screen)* | Orange outline around the two directive blocks in the text editor, 1.2 to 3.2 s |
| Mark 2 *(on screen)* | Orange outline around the two drawings in Studio, 3.4 to 5.4 s |

## 2. The file is saved again, the preview draws it again

![The flow redrawn with its new Review step, after the file was saved again; the sketch and the text unchanged](frames/redrawn.png)

![Mark 3: an orange outline around the flow, redrawn with its new Review step](frames/06-mark-3.png)

| Field | Content |
| --- | --- |
| Time | 5.5 to 14 s (the draw.io file is written at 6.2 s; the new drawing shows from about 7 s; zoom back to the start at 13.2 s for the loop) |
| Shot *(filmed)* | The scenario writes the saved version of `flow.drawio` into the workspace: a step "Review" is added in the flow. Studio draws the file again: the flow has one more box and arrow; the Excalidraw sketch and the text do not change. |
| Mark 3 *(on screen)* | Orange outline around the flow, redrawn with its new step, 7.6 to 12.4 s |
| Text 2 *(on screen)* | The file is saved again: the preview **draws it again** |

Expected result, the scenario's check (visible state, read from the preview; the stage files are
never changed but the one that is saved again):

- At frame 0 the text editor and Studio are side by side, each half the editor area's width within a
  few pixels; the text editor shows every line of the document; Studio is in reading mode, in the
  Cream theme (`data-sphinx-preview-theme-mode="cream"`), and both drawings
  (`.myst-diagram[data-diagram-kind="drawio"]`, `[data-diagram-kind="excalidraw"]`) are at
  `data-render-state="rendered"`.
- After the write, the draw.io drawing is `rendered` again and its `img.myst-diagram-image` `src`
  differs from the one before; the Excalidraw drawing is rendered and unchanged.
- `design-notes.md` and `diagrams/flow.excalidraw` on disk are byte for byte their stage files;
  `diagrams/flow.drawio` is byte for byte the saved version.

## Review notes

What the trial take (two takes, the second after fixing the mark and zoom rects) proved:

- **Marketplace install**: `setup` with no `--vsix` installed extension 1.14.1; `check.json` reads
  `extensionVersion` 1.14.1, `extensionSource` `marketplace`, and `vsce show` served 1.14.1 at the
  time. VS Code 1.147.0 (pinned), device scale 1.75.
- **Half-width layout**: the two editor groups are 579 and 581 CSS px wide in an editor area of
  1161 px, before and after "View: Reset Editor Group Sizes" run through the Command Palette.
- **Render and redraw times**: both drawings are `rendered` at the end of `setup`; after the write of
  the saved `flow.drawio` the new picture shows 723 ms later (first take 715 ms), well before mark 3
  at 7.6 s.
- **Frame rate**: the screencast gave 2 frames in 14 s (0.1 raw fps: the screen is static but for
  the redraw); the kit retimes them to 30 fps, so the storyboard's 15 fps holds. The redraw is a cut
  between two frames, not an animation.
- **Zoom**: one rect, the whole window width and 0.86 of its height, so the scale is exactly 1
  (the zoom is a no-op, as in `wide-table-auto-width`, kept only so the marks show). Any scale above
  1 crops the left and right edges of the two panes. The directive lines and the drawings read in
  the 960 px GIF (a frame was read at 960 px: the 14 px code text is legible). The owner can
  reframe: a rect narrower than the window zooms in and crops an edge.
- `check` passes every line (MP4 0.41 MB, WebM 0.27 MB, GIF 1.4 MB at 960 px and 12 fps, loop seam
  SSIM 0.993).
- Which change is filmed (proposal): the draw.io flow gains a Review step between Draft and
  Publish (in the saved file, in violet). The Excalidraw sketch does not change.
- The logo (top right) sits over the right end of Studio's tab bar; the pointer, parked in
  Studio's empty area, is visible in the lower right.

- Not filmed: the edit of the diagram in draw.io (the scenario writes the saved file), the two-pane
  layout (made off camera).
- Cream only: no theme switch, no Dark.
- Not checked by the author: motion, rhythm, the loop as watched.
