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

![The held zoom at about 4.15 s: the flow already redrawn, with its Review step, and no mark yet](frames/03-zoomed.png)

![Mark 3: an orange outline around the flow, redrawn with its new Review step](frames/06-mark-3.png)

| Field | Content |
| --- | --- |
| Time | 3.6 to 7.4 s (the new drawing shows when Studio has drawn it, at 3.83 s in take 4; mark 3 from 4.4 to 5.8 s; the zoom starts back at 6.0 s and takes 0.6 s; 6.6 to 7.4 s at 1x for the loop) |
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

This is the storyboard of trial take 4. The take is filmed, rendered and checked: the pictures above
and the videos in this folder are take 4's.

### What changed against take 3

You asked for the pacing recommendations to be applied ("Applique les reco"):

- **Closer zoom**: about 1.75x instead of 1.55x.
- **Mark 1 stays longer**: 0.3 to 1.7 s (was 0.3 to 1.5 s), and the zoom starts at 1.7 s (was 1.5 s).
- **Caption 2 waits for the zoom**: it comes in at 2.3 s, when the zoom has landed (it came in at
  2.0 s, just before the landing).
- **Mark 2**: still 0.9 s long, 2.4 to 3.3 s (was 2.2 to 3.1 s).
- **Mark 3**: 4.4 to 5.8 s (was 4.6 to 6.9 s). It no longer sits for 2.3 s on a still picture, but it
  does not land exactly on the redraw (see below).
- **Earlier way out**: the zoom holds to 6.0 s (was 7.1 s); the whole window is back from 6.6 s,
  0.8 s before the loop.
- **Shorter**: 7.4 s (was 8.5 s). Beats: 0 to 2.3, 2.3 to 3.6, 3.6 to 7.4 s.

### One departure from what you asked

You asked for the file write to move 0.2 s later, with marks 2 and 3. **It does not: the file is
still written at 3.2 s, not at 3.4 s.** Mark 3 now starts at 4.4 s; a write at 3.4 s would leave
Studio 1.0 s to draw, and it has taken up to 1.16 s. Your list also asks to write the file early
enough for mark 3 (or to accept that slow takes are refused). A write at 3.2 s leaves 1.2 s. So the
write now happens just before mark 2 ends (3.3 s); nothing changes on screen at that moment. Take 4
measured: new drawing seen at 3.76 s (`redrawnAt`), mark 3 logged at 4.41 s (`mark3At`).

### Where the redraw lands against mark 3

**Mark 3's fade-in does not land on the redraw (your point 5).** In the final MP4 the new flow first
appears at 3.83 s and mark 3 starts at 4.4 s: the new flow stands unmarked for about 0.57 s. The
redraw of take 4 was the fastest so far, 0.56 s (`redrawMs`). By the scenario's own clock the lead
was 0.64 s (`redrawLead`). The contact sheet's time labels are not exact: its tile labelled 3.700
already shows the new flow.

A mark has a fixed time, a redraw does not. With the times as they are, a slower redraw leaves a
shorter gap (up to 1.16 s has been seen); a redraw slower than about 1.2 s fails the take, because
mark 3 would outline the old picture, and the take is done again.

**Your option: start mark 3 earlier, at about 3.9 s.**

- On this trial footage it needs no new take: edit the "Mark 3" row, then render and check.
- For the real take, the guard in `scenario.mjs` must move to 3.9 s too (it stays at 4.4 s if only
  the row changes, and a slow take could then pass with mark 3 around the old flow). The guard would
  then refuse any redraw slower than about 0.7 s, so slower takes are done again. Of the six redraw
  times seen so far (0.56, 0.66, 0.72, 0.72, 1.0 and 1.16 s), only the first two would pass.

### The zoom and the marks

- **The zoom**: one rect, `drawings`, the two drawings and their captions in Studio (the rect of
  mark 2) widened about its centre to give a scale of 1.75. Mark 1, on the text editor, plays at 1x,
  before the zoom, because the zoomed view would cut it. The view crops the left pane but for a blank
  strip of the text editor at the left, about 160 px of the 1280 px frame, with no text in it. To
  zoom more or less, change `ZOOM_TARGET` in `scenario.mjs`: a new take.
- **Marks 2 and 3 in the view**: both fit whole in the zoomed view (see `05-mark-2` and `06-mark-3`).
- **Pictures**: `start`; `directives` and `04-mark-1` (the same moment, 1.0 s); `drawn` and
  `05-mark-2` (2.85 s); `redrawn` and `06-mark-3` (5.1 s). `03-zoomed` is the middle of the held
  zoom, about 4.15 s: it shows the redrawn flow, with its Review step, and no mark.
- **Frame rate**: the screencast gave 2 frames (0.3 raw fps: the picture is still but for the
  redraw); the kit retimes them to 30 fps, so the storyboard's 24 fps holds. The redraw is a cut
  between two frames, not an animation; the zoom and the marks are drawn by the render, at 24 fps.

### Measured by take 4

- **Install**: extension 1.14.1 from the Marketplace (no `--vsix`; the version the Marketplace served
  on 2026-12-03), VS Code 1.147.0 (pinned), device scale 1.75.
- **Half-width layout**: editor groups 579 and 581 CSS px wide in an editor area of 1161 px, before
  and after "View: Reset Editor Group Sizes".
- **Logo and pointer**: frame 0 shows no pointer and no mark; the logo sits clear of Studio's tab bar
  and toolbar.
- **Zoom** (CSS px, window 1169 x 660): rect 577 x 324 at (579, 163); scale 1.75; visible part
  x 501 to 1169, y 164 to 487. About 34 px free above and below mark 2.
- **Action**: file written at 3.2 s (`writtenAt`), mark 2 ended at 3.3 s (`mark2EndAt`). Redraw
  figures: see "Where the redraw lands against mark 3".
- **Check**: passed, all 20 lines ok. MP4 7.417 s, 0.47 MB; WebM 0.34 MB; GIF 960 px, 1.35 MB; loop
  seam SSIM 0.995 (0.98 or more asked); playback rate 1.006.

### Other notes

- This line of takes replaces your earlier ruling A11 ("zoom at exactly 1x"): after the first trial
  take (2026-12-02) you asked for a visible zoom with movement and a shorter, faster clip.
- Which change is filmed (proposal): the draw.io flow gains a Review step between Draft and
  Publish (in the saved file, in violet). The Excalidraw sketch does not change.
- Not filmed: the edit of the diagram in draw.io (the scenario writes the saved file), the two-pane
  layout (made off camera).
- Cream only: no theme switch, no Dark.
- Not checked by the author: motion, rhythm, the loop as watched.
