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
files on the right; then one of the files is saved again and Studio draws it again. A zoom pans from
the whole window toward Studio, onto the two drawings, and holds there for the redraw; three short
marks follow in turn, one per beat.

## Clip

| Field | Content |
| --- | --- |
| Length | 8.5 s |
| Size *(on screen)* | 1280x720 16:9 |
| Frame rate *(on screen)* | 24 fps |
| Outputs | silent, loops; MP4 (X, release), WebM (docs site), GIF 960 px (release notes, docs pages) |
| Cards | none |
| Logo | top right |
| Setting filmed | none of Studio's settings: every Studio setting at its default (the Cream theme is the default; the files are drawn as saved, on a transparent background); plus one VS Code window setting, "workbench.editor.editorActionsLocation": "hidden", which hides the editor actions of the tab bar so the logo pinned at the top right sits clear of them |
| Filmed on | Windows, VS Code 1.147.0, extension 1.14.1 from the Marketplace (no VSIX) |
| Stage | `stage/design-notes.md` open twice, side by side, each half the width of the window: the built-in text editor on the left (the whole text, no scroll), Studio on the right (reading mode, Cream), with `stage/diagrams/flow.drawio` and `stage/diagrams/flow.excalidraw` |

Off camera (`setup`): the document opened in the text editor, Split Editor Right, the right group
reopened with Studio ("Reopen Editor With..."), the two groups evened ("View: Reset Editor Group
Sizes"), Studio in reading mode and in Cream, both drawings drawn, the page at the top, the pointer
parked off the window (40 px past its right edge), so no pointer shows in the frame. The edit of the
file in draw.io is not filmed: the scenario writes the saved file, as a save from the editor would.

## 1. Two directives name two files

![Frame 0: the document's text in the text editor on the left, the flow and the hand-drawn sketch drawn on the Cream page in Studio on the right](frames/start.png)

![Mark 1: an orange outline around the two directive blocks in the text editor, at 1x](frames/04-mark-1.png)

| Field | Content |
| --- | --- |
| Time | 0 to 2.0 s (mark 1 from 0.3 to 1.5 s at 1x; the zoom starts at 1.5 s and takes 0.6 s) |
| Shot *(filmed)* | The whole window at 1x: the text editor on the left shows the heading, a sentence, the `{drawio}` directive with its file and caption, and the `{excalidraw}` directive with its file and caption. Studio on the right shows the same page: the flow drawn from the draw.io file, the hand-drawn sketch drawn from the Excalidraw file, each with its caption, on the Cream page. From 1.5 s the view zooms and pans toward Studio. |
| Text 1 *(on screen)* | Two **directives** name two files |
| Zoom | drawings, hold to 7.1 s |
| Mark 1 *(on screen)* | Orange outline around the two directive blocks in the text editor, 0.3 to 1.5 s |

## 2. Studio draws them

![Mark 2: an orange outline around the two drawings in Studio, in the zoomed view](frames/05-mark-2.png)

| Field | Content |
| --- | --- |
| Time | 2.0 to 3.4 s (mark 2 from 2.2 to 3.1 s; the zoom is in place from 2.1 s) |
| Shot *(filmed)* | The zoomed view holds on Studio: the flow drawn from the draw.io file above the hand-drawn sketch drawn from the Excalidraw file, each with its caption. |
| Text 2 *(on screen)* | Studio **draws** them |
| Mark 2 *(on screen)* | Orange outline around the two drawings in Studio, 2.2 to 3.1 s |

## 3. The file is saved again, the preview draws it again

![The zoomed view with the flow redrawn, its new Review step in; the sketch and the text unchanged](frames/redrawn.png)

![The held zoom, at the middle of its hold](frames/03-zoomed.png)

![Mark 3: an orange outline around the flow, redrawn with its new Review step](frames/06-mark-3.png)

| Field | Content |
| --- | --- |
| Time | 3.4 to 8.5 s (the draw.io file is written at 3.2 s; the new drawing shows at about 4.2 to 4.4 s; mark 3 from 4.6 to 6.9 s; the zoom ends at 7.1 s and takes 0.6 s; 7.7 to 8.5 s at 1x for the loop) |
| Shot *(filmed)* | The scenario writes the saved version of `flow.drawio` into the workspace: a step "Review" is added in the flow. Studio draws the file again: the flow has one more box and arrow; the Excalidraw sketch and the text do not change. The zoom ends at 7.1 s and the whole window shows again. |
| Text 3 *(on screen)* | Save the file: it is **drawn again** |
| Mark 3 *(on screen)* | Orange outline around the flow, redrawn with its new step, 4.6 to 6.9 s |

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

This revision replaces the owner's ruling A11 ("zoom at exactly 1x"). The owner saw the trial take
(2026-12-02): the rhythm was too slow. He wants a visible zoom with movement, a shorter and faster
clip, marks and captions that arrive sooner, and the redraw sooner. What changed from take 2: 14 s
become 8.5 s; 15 fps become 24 fps (a smoother zoom; the GIF stays at 12 fps); two captions become
three, one per beat, each shorter; one zoom that moves (about 1.55x), on the two drawings in Studio,
instead of a zoom at 1x; three shorter marks in turn, instead of two long ones and one; the file is written at
3.2 s instead of 6.2 s.

- **The zoom (expected, not measured)**: one rect, `drawings`, the two drawings and their captions in
  Studio (the rect of mark 2, about 450 by 255 CSS px from the pictures of take 2) expanded about its
  centre by the factor that gives a kit scale of about 1.55 (about 1.44), then moved to lie inside the
  window. The kit's scale is min(2, window width / rect width, 0.86 x window height / rect height):
  the mark 2 rect alone would give 2, the cap, which is too much. **Expected scale: about 1.5 to
  1.6** (1.55 aimed at; the scenario fails the take if it is not within 0.1 of it). The view pans from
  the whole window toward Studio, centred then clamped to the window's right edge, and crops the
  left pane but for a strip of about 170 CSS px of the text editor at the left edge. The scenario
  records the zoom rect, the expansion and the scale it computes in `check.json`. Mark 1, on the
  text editor, plays at 1x, before the zoom (0.3 to 1.5 s), because that strip would crop it. To zoom
  more or less, change `ZOOM_TARGET` in `scenario.mjs`: a new take.
- **Marks 2 and 3 in the view**: the scenario computes the part of the window the zoomed view shows
  above the caption band with the kit's formulas, and the take fails if mark 2 or mark 3 is not
  inside it.
- **Marketplace install** (proved by take 2, re-proved by take 3): `setup` with no `--vsix`
  installed extension 1.14.1; `check.json` reads `extensionVersion` 1.14.1, `extensionSource`
  `marketplace`, and `vsce show` served 1.14.1 at the time. VS Code 1.147.0 (pinned), device scale
  1.75.
- **Half-width layout** (proved by take 2, re-proved by take 3): the two editor groups are
  579 and 581 CSS px wide in an editor area of 1161 px, before and after "View: Reset Editor Group
  Sizes" run through the Command Palette.
- **Render and redraw times** (proved by take 2, re-proved by take 3): both drawings are
  `rendered` at the end of `setup`; after the write of the saved `flow.drawio` the new picture shows
  723 ms later in take 2 (715 ms in take 1), but 1004 ms and 1156 ms in the two failed attempts of
  take 3: the redraw takes about 0.7 s in take 2 and about 1.0 to 1.16 s in take 3, a real timing on
  this setup. In this storyboard the file is written at 3.2 s and the picture shows at about 4.2 to
  4.4 s, before mark 3 at 4.6 s; the scenario records the redraw time and fails the take, as a finding
  against the feature, if the redraw is later than 4.6 s.
- **Frame rate** (proved by take 2, re-proved by take 3): the screencast gave 2 frames in
  14 s (0.1 raw fps: the screen is static but for the redraw); the kit retimes them to 30 fps, so
  the storyboard's 24 fps holds. The redraw is a cut between two frames, not an animation; the zoom
  and the marks are drawn by the render, at 24 fps.
- **Logo and pointer**: the logo is pinned at the top right by the kit; with the editor actions
  hidden (a VS Code window setting, valid in VS Code 1.147.0: `default`, `titleBar` or `hidden`) it
  no longer sits over the icons at the right end of Studio's tab bar. The real pointer is parked
  off the window, 40 px past its right edge; the kit draws its own pointer at the logged position
  and clips it at the frame, so none shows.
- Pictures: `start`, `directives` (the same moment as `04-mark-1`), `drawn` (the same moment as
  `05-mark-2`), `redrawn` (the same moment as `06-mark-3`) and `03-zoomed` (the middle of the zoom
  hold, 4.3 s, at the redraw: it may still show the flow before it).
- Which change is filmed (proposal): the draw.io flow gains a Review step between Draft and
  Publish (in the saved file, in violet). The Excalidraw sketch does not change.
- `check` passes every line in take 2 (MP4 0.41 MB, WebM 0.27 MB, GIF 1.4 MB at 960 px and 12 fps,
  loop seam SSIM 0.993); take 3: every line passes (MP4 0.46 MB, WebM 0.33 MB, GIF 1.37 MB at 960 px and 12 fps, loop seam SSIM 0.995).

Measured by the take 3 (2026-12-02, after two takes the scenario's own redraw guard refused, see below):

- Extension 1.14.1 from the Marketplace (`extensionSource` marketplace), VS Code 1.147.0, device scale 1.75.
- Groups 579 and 581 CSS px in an editor area of 1161 px, before and after "View: Reset Editor Group Sizes".
- Zoom rect 651 x 366 CSS px (the two drawings with their captions, expanded), kit scale min(2, 1.80, 1.55) = **1.55**.
- Redraw after the write of the saved file: 663 ms in the accepted take. The two refused takes measured 1004 ms and 1156 ms, so the redraw on this machine ranges from 0.66 to 1.16 s; the storyboard writes the file at 3.2 s and starts mark 3 at 4.6 s, which holds for all three.
- Frame 0 shows no pointer and no mark; the logo sits clear of the tab bar's icons (editor actions hidden).
- Length 8.5 s, playback rate 1.006, 2 screencast frames retimed to 30 fps, 24 fps in the clip.

- Not filmed: the edit of the diagram in draw.io (the scenario writes the saved file), the two-pane
  layout (made off camera).
- Cream only: no theme switch, no Dark.
- Not checked by the author: motion, rhythm, the loop as watched.
