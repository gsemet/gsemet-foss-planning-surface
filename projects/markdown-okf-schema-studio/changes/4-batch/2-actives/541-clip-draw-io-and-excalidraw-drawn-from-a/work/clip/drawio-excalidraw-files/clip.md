---
title: Feature clip drawio-excalidraw-files
status: draft
date: 2026-12-03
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
| Length | 7.4 s |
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
| Time | 0 to 2.3 s (mark 1 from 0.3 to 1.7 s at 1x; the zoom starts at 1.7 s, takes 0.6 s and lands at 2.3 s) |
| Shot *(filmed)* | The whole window at 1x: the text editor on the left shows the heading, a sentence, the `{drawio}` directive with its file and caption, and the `{excalidraw}` directive with its file and caption. Studio on the right shows the same page: the flow drawn from the draw.io file, the hand-drawn sketch drawn from the Excalidraw file, each with its caption, on the Cream page. From 1.7 s the view zooms and pans toward Studio. |
| Text 1 *(on screen)* | Two **directives** name two files |
| Zoom | drawings, hold to 6.0 s |
| Mark 1 *(on screen)* | Orange outline around the two directive blocks in the text editor, 0.3 to 1.7 s |

## 2. Studio draws them

![Mark 2: an orange outline around the two drawings in Studio, in the zoomed view](frames/05-mark-2.png)

| Field | Content |
| --- | --- |
| Time | 2.3 to 3.6 s (the zoom is in place at 2.3 s; mark 2 from 2.4 to 3.3 s; the draw.io file is written at 3.2 s, with nothing to see yet) |
| Shot *(filmed)* | The zoomed view holds on Studio: the flow drawn from the draw.io file above the hand-drawn sketch drawn from the Excalidraw file, each with its caption. |
| Text 2 *(on screen)* | Studio **draws** them |
| Mark 2 *(on screen)* | Orange outline around the two drawings in Studio, 2.4 to 3.3 s |

## 3. The file is saved again, the preview draws it again

![The zoomed view with the flow redrawn, its new Review step in; the sketch and the text unchanged](frames/redrawn.png)

![The held zoom at about 4.15 s, with no mark: the flow just before or just after its redraw](frames/03-zoomed.png)

![Mark 3: an orange outline around the flow, redrawn with its new Review step](frames/06-mark-3.png)

| Field | Content |
| --- | --- |
| Time | 3.6 to 7.4 s (the new drawing shows when Studio has drawn it, expected between about 3.9 and 4.4 s; mark 3 from 4.4 to 5.8 s; the zoom starts back at 6.0 s and takes 0.6 s; 6.6 to 7.4 s at 1x for the loop) |
| Shot *(filmed)* | The scenario writes the saved version of `flow.drawio` into the workspace at 3.2 s: a step "Review" is added in the flow. Studio draws the file again: the flow has one more box and arrow; the Excalidraw sketch and the text do not change. From 6.0 s the view goes back to the whole window. |
| Text 3 *(on screen)* | Save the file: it is **drawn again** |
| Mark 3 *(on screen)* | Orange outline around the flow, redrawn with its new step, 4.4 to 5.8 s |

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

This is the storyboard of trial take 4. Until take 4 is filmed and rendered, the pictures above and
the videos in this folder are take 3's.

### What changed against take 3

You asked for the pacing recommendations to be applied ("Applique les reco"):

- **Closer zoom**: about 1.75x instead of 1.55x.
- **Mark 1 stays longer**: 0.3 to 1.7 s (was 0.3 to 1.5 s), and the zoom starts at 1.7 s (was 1.5 s).
- **Caption 2 waits for the zoom**: it comes in at 2.3 s, when the zoom has landed (it came in at
  2.0 s, just before the landing).
- **Mark 2**: still 0.9 s long, 2.4 to 3.3 s (was 2.2 to 3.1 s).
- **Mark 3**: 4.4 to 5.8 s (was 4.6 to 6.9 s). It fades in near the redraw and no longer sits for
  2.3 s on a still picture.
- **Earlier way out**: the zoom holds to 6.0 s (was 7.1 s); the whole window is back from 6.6 s,
  0.8 s before the loop.
- **Shorter**: 7.4 s (was 8.5 s). Beats: 0 to 2.3, 2.3 to 3.6, 3.6 to 7.4 s.

### One departure from what you asked

You asked for the file write to move 0.2 s later, with marks 2 and 3. **It does not: the file is
still written at 3.2 s, not at 3.4 s.** Mark 3 now starts at 4.4 s; a write at 3.4 s would leave
Studio 1.0 s to draw, and it has taken up to 1.16 s. Your list also asks to write the file early
enough for mark 3 (or to accept that slow takes are refused). A write at 3.2 s leaves 1.2 s. So the
write now happens just before mark 2 ends (3.3 s); nothing changes on screen at that moment.

### Where the redraw lands against mark 3

A mark has a fixed time, a redraw does not: it cannot land exactly on every take. The figures below
are computed from redraw times of earlier takes, with the write at 3.2 s; they are not take 4's.

- Fast redraw (0.66 to 0.72 s, takes 1 to 3): the new flow shows at about 3.9 s, about 0.5 s before
  mark 3 starts to fade in (4.4 to 4.6 s). The new flow stands unmarked for that half second.
- Slow redraw (1.0 s and 1.16 s, two attempts of take 3 that the guard of that day refused): the new
  flow shows at about 4.2 to 4.4 s, about 0.2 to 0.04 s before mark 3 starts. The 1.16 s case passes
  with very little margin.
- Slower than about 1.2 s: the scenario fails the take, as a finding against the feature, because
  mark 3 would outline the old picture; the take is done again.

Take 4: redraw time (`redrawMs`) (to fill: take 4); new drawing seen at (`redrawnAt`)
(to fill: take 4); mark 3 logged at (`mark3At`) (to fill: take 4); the redraw landed
(to fill: take 4) s before mark 3 started (`redrawLead`).

### The zoom and the marks

- **The zoom (expected for take 4, not measured)**: one rect, `drawings`, the two drawings and their
  captions in Studio (the rect of mark 2) expanded about its centre so the kit's scale is 1.75, then
  moved to lie inside the window. The kit's scale is min(2, window width / rect width, 0.86 x window
  height / rect height); mark 2's rect alone would give 2, the cap. Computed from the rects take 3
  measured (window 1169 x 660 CSS px, mark 2 455 x 256): zoom rect about 577 x 324, scale 1.75. The
  view crops the left pane but for a strip of about 80 CSS px of the text editor (about 170 in take
  3). The scenario fails the take if the scale is not within 0.1 of 1.75. Mark 1, on the text editor,
  plays at 1x, before the zoom, because the zoomed view would cut it. To zoom more or less, change
  `ZOOM_TARGET` in `scenario.mjs`: a new take.
- **Marks 2 and 3 in the view**: the scenario computes the part of the window the zoomed view shows
  above the caption band with the kit's formulas, and the take fails if mark 2 or mark 3 is not
  inside it. With take 3's rects both fit; the margin above and below mark 2 is about 34 CSS px.
- **Pictures**: `start`; `directives` and `04-mark-1` (the same moment, 1.0 s); `drawn` and
  `05-mark-2` (2.85 s); `redrawn` and `06-mark-3` (5.1 s). `03-zoomed` is the middle of the held
  zoom, from its landing (2.3 s) to the hold end (6.0 s): about 4.15 s. That is inside the window
  where the redraw happens, so it may show the flow before or after it, and it has no mark.

### Kept from take 3 (to be proved again by take 4)

- **Marketplace install**: `setup` with no `--vsix` installed extension 1.14.1 (`extensionSource`
  `marketplace`), VS Code 1.147.0 (pinned), device scale 1.75. Take 4: (to fill: take 4).
- **Half-width layout**: the two editor groups were 579 and 581 CSS px wide in an editor area of
  1161 px, before and after "View: Reset Editor Group Sizes". Take 4: (to fill: take 4).
- **Frame rate**: take 3's screencast gave 2 frames (0.2 raw fps: the picture is still but for the
  redraw); the kit retimes them to 30 fps, so the storyboard's 24 fps holds. The redraw is a cut
  between two frames, not an animation; the zoom and the marks are drawn by the render, at 24 fps.
- **Logo and pointer**: with the editor actions hidden, the logo sat clear of the tab bar's icons in
  take 3, and frame 0 showed no pointer. Take 4: (to fill: take 4).

### Measured by take 4

- Zoom rect (to fill: take 4); scale (to fill: take 4); visible part of the zoomed view
  (to fill: take 4).
- `redrawMs`, `redrawnAt`, `mark3At`, `redrawLead`: see "Where the redraw lands against mark 3".
- File written at (`writtenAt`) (to fill: take 4); mark 2 ended at (`mark2EndAt`) (to fill: take 4).
- What `03-zoomed` shows, the old or the new flow: (to fill: take 4).
- `check` results (every line, file sizes, loop seam SSIM): (to fill: take 4).
- Playback rate (to fill: take 4).

### Other notes

- This line of takes replaces your earlier ruling A11 ("zoom at exactly 1x"): after the first trial
  take (2026-12-02) you asked for a visible zoom with movement and a shorter, faster clip.
- Which change is filmed (proposal): the draw.io flow gains a Review step between Draft and
  Publish (in the saved file, in violet). The Excalidraw sketch does not change.
- Not filmed: the edit of the diagram in draw.io (the scenario writes the saved file), the two-pane
  layout (made off camera).
- Cream only: no theme switch, no Dark.
- Not checked by the author: motion, rhythm, the loop as watched.
