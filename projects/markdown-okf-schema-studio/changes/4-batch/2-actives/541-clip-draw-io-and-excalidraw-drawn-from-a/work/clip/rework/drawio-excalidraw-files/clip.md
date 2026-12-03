---
title: Feature clip drawio-excalidraw-files
status: draft
date: 2026-12-03
---

# Feature clip: drawio-excalidraw-files

**Trial take of the rework, not yet approved.** It is not the clip of record: no real take is made
before the owner approves this storyboard. Rows marked *(on screen)* can be edited and rendered again;
rows marked *(filmed)* describe the footage of the take, and changing them means a new take. `**bold**`
in a text takes the orange accent.

One continuous shot: the Markdown document in the text editor on the left, Studio on the right, each
half the width of the window. A zoom of 2 goes onto the two directive blocks in the text editor, the
camera pans, at the same zoom, to the two drawings in Studio, the draw.io file is saved again and
Studio draws it again. The clip ends zoomed on the drawings.

## Clip

| Field | Content |
| --- | --- |
| Length | 6.8 s |
| Size *(on screen)* | 1280x720 16:9 |
| Frame rate *(on screen)* | 24 fps |
| Outputs | silent, loops; MP4 (X, release), WebM (docs site), GIF 960 px (release notes, docs pages) |
| Cards | none |
| Logo | top right |
| Setting filmed | none of Studio's settings (Cream is the default theme). VS Code settings of the throwaway profile: "workbench.editor.editorActionsLocation": "hidden" (the logo sits over a bare tab bar); "editor.scrollbar.vertical": "hidden", "editor.hideCursorInOverviewRuler": true and "editor.overviewRulerBorder": false (no scrollbar strip in the text editor). Font size 14, the kit's |
| Filmed on | Windows, VS Code 1.147.0, extension 1.14.1 from the Marketplace (no VSIX), device scale 1.75 |
| Stage | `stage/design-notes.md` open twice, side by side: the built-in text editor on the left (the whole text, no scroll), Studio on the right (reading mode, Cream), with `stage/diagrams/flow.drawio` and `stage/diagrams/flow.excalidraw` |

Off camera (`setup`): the cursor put on line 1 (its line highlight stays out of the zoomed view), Split
Editor Right, the right group reopened with Studio, the two groups evened, Studio in reading mode and
in Cream, both drawings drawn, both panes at the top, the pointer parked off the window.

## 1. Two files included from the Markdown

![Frame 0: the document in the text editor on the left, the flow and the sketch drawn in Studio on the right](frames/start.png)

![Mark 1 in the zoomed view: an orange outline around the two directive blocks of the text editor](frames/04-mark-1.png)

| Field | Content |
| --- | --- |
| Time | 0 to 2.8 s (whole window to 0.25 s; the zoom lands at 0.83 s; mark 1 from 1.0 to 2.2 s; the pan starts at 2.4 s) |
| Shot *(filmed)* | The whole window for a quarter of a second, then a zoom of 2 onto the text editor: lines 2 to 14, with the `{drawio}` and `{excalidraw}` directives, each naming its file, with its `:caption:` and `:width:` lines. |
| Text 1 *(on screen)* | Include **Excalidraw** and **draw.io** from external files |
| Zoom | directives, hold to 6.8 s |
| Mark 1 *(on screen)* | Orange outline around the two directive blocks in the text editor, 1.0 to 2.2 s |

## 2. A file is saved, Studio draws it

![Half way through the pan: the camera between the text editor and Studio](frames/panning.png)

![The panned view before the new drawing: the flow with three steps and the sketch](frames/03-zoomed.png)

![Mark 2: an orange outline around the redrawn flow, with its new Review step](frames/05-mark-2.png)

| Field | Content |
| --- | --- |
| Time | 2.8 to 6.8 s (the pan ends at 3.2 s; the file is written at 3.38 s; the new flow shows at 4.0 s; mark 2 from 4.1 to 6.0 s; the view holds to the end) |
| Shot *(filmed)* | At the same zoom the camera pans to Studio: the flow drawn from the draw.io file above the sketch drawn from the Excalidraw file, each with its caption. The scenario writes the saved version of `flow.drawio`; Studio draws it again, with one more step, "Review". The sketch does not change. |
| Text 2 *(on screen)* | Agent or human edit files, they are **rendered directly** in your Markdown |
| Pan *(on screen)* | studio, 2.4 to 3.2 s |
| Mark 2 *(on screen)* | Orange outline around the redrawn draw.io flow, 4.1 to 6.0 s |

Expected result, the scenario's check (read from the preview and from disk):

- at the start, one text editor beside Studio, each half the editor area, every line shown and none
  wrapped; Studio in reading mode and in Cream; both drawings rendered;
- after the write, the draw.io drawing is rendered with a new picture, by 4.6 s of the clip, else the
  take fails; the Excalidraw drawing is unchanged;
- `design-notes.md` and `diagrams/flow.excalidraw` on disk are their stage files byte for byte,
  `diagrams/flow.drawio` is the saved version; no dirty tab.

## Review notes

### Measured on this trial (2026-12-03)

- **Install**: extension 1.14.1 from the Marketplace, VS Code 1.147.0 (pinned), device scale 1.75,
  window 1169 by 660 CSS px, editor groups 579 and 581 px wide.
- **Files**: MP4 6.792 s (163 frames, 24 fps, 1280x720), 0.62 MB; WebM 0.41 MB; GIF 960x540, 12 fps,
  1.66 MB. Loop seam SSIM 0.991; playback rate 0.992 (filmed 6.75 s). `check` passes its 20 lines.
- **Camera**: whole window to 0.25 s; zoom from 0.25 to 0.83 s (planned 0.3 to 0.9, see below); pan
  from 2.4 to 3.2 s; no zoom out, no tail at 1x.
- **File and redraw**: written at 3.38 s (planned 3.4); the scenario saw the new picture 563 ms after
  the write; first frame of the MP4 with the new flow: 4.000 s (frame 96).
- **Marks**: mark 1 from 1.0 to 2.2 s, mark 2 from 4.1 to 6.0 s, each with the kit's 0.2 s fade in and
  fade out inside those times (full from 1.2 to 2.0 and from 4.3 to 5.8 s).
- **Captions**: both on one line. Pill width in the 1280 px frame: caption 1 844 px (x 218 to 1061),
  caption 2 1172 px (x 54 to 1225, 54 px of margin on each side); both 59 px high (y 638 to 696). Caption 2
  covers no content; the plan estimated about 1200 px.
- **Takes**: three runs. The first was refused in `setup`, before filming (font size 16). The second
  passed but was replaced (line number 2 half cut, camera 0.1 s late). This is the third.

### Plan points not done exactly as planned

- **Font size 16: not used.** At 16 the sentence on line 3 wraps in half the window
  ([picture](review-frames/trial-fontsize-16-wraps.png)). The kit's 14 is kept; at zoom 2 it reads at
  about 31 px in the 1280 px frame. Size 15 was not tried.
- **Zoom 0.05 to 0.07 s early.** The zoom's time comes from the take, whose clock starts with the
  first screencast frame. That frame came 0.10 s before the scenario's start in the second take and
  0.04 s before it in this one; the scenario allows for 0.10 s.
- **Zoomed lines.** The view shows lines 2 to 14, not 3 to 13: it starts at the top of line 2 so that
  its line number is whole. Starting half way down line 2, as in the second take, cut that number
  ([picture](review-frames/take2-line-number-2-cut.png)). Line 1 and the tab bar are out of the view;
  enlarged, a very faint trace of line 1 shows in the top 3 px
  ([picture](review-frames/edge-text-view-top.png)).

### Seen in the frames, for the owner to judge

- **Studio's own scrollbar shows** in every frame of the second beat (and at frame 0): a dark bar
  about 18 px wide at the right edge, from the top to y 582, with the logo over it
  ([picture](review-frames/f120-mark-2-on-t5.000.png)). The plan hides the text editor's scrollbar
  only, so it is left. A possible remedy, not tried: make the scrollbar slider colors of the throwaway
  profile transparent (`workbench.colorCustomizations`).
- **No caption at 2.8 s.** The kit fades caption 1 out (2.6 to 2.8 s) before caption 2 fades in (2.8
  to 3.0 s), while the camera pans ([picture](review-frames/f067-t2.800.png)).
- **The loop's cross-fade shows two pictures over each other** for 0.25 s (from 6.54 s): the zoomed
  drawings, the whole window and both captions ([picture](review-frames/f159-seam-t6.625.png)). It is
  the kit's seam, and larger here than in a clip that goes back to 1x first.
- **Mark 2 is close to the top edge**: about 13 px of the frame above it. It is whole and clear of the
  logo.
- **Thin edges**: a few pixels of window border show at the left and right edges of the zoomed views
  ([picture](review-frames/edge-sides-text-and-studio.png): left and right edge of the text view, then
  of the Studio view, split by red bars).
- **Contact sheet time labels are not exact**: the tile labelled 3.967 already shows the new flow and
  mark 2.

### What is not filmed

- The edit of the diagram in draw.io or Excalidraw, or by an agent: the scenario writes the saved file
  into the workspace.
- A change of the Excalidraw file; the layout and the first drawing; any theme but Cream.

### Not checked by the author

Motion, rhythm, reading time and the loop as watched: still frames and measurements only. Reading time
available: caption 1 is on screen about 2.8 s for 7 words, caption 2 about 4.0 s for 13 words.
