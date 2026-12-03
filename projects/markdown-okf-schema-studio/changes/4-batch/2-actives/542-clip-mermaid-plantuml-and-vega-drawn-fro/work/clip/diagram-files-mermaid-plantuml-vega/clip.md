---
title: Feature clip diagram-files-mermaid-plantuml-vega
status: draft
date: 2026-12-03
---

# Feature clip: diagram-files-mermaid-plantuml-vega

**This is the live storyboard.** The clip is built from this file: edit any row marked
*(on screen)*, save, and run `just clip diagram-files-mermaid-plantuml-vega render`, then `check`.
Rows marked *(filmed)* describe the footage of the take: changing them means a new take.
`**bold**` in a text takes the orange accent (put the closing `**` at the very end of a word, after
no punctuation, else the accent runs on).

One continuous shot: Studio on the left, the same document in the text editor on the right, each
half the width of the window. Three directives name three files. A zoom of 1.75 goes onto the
Mermaid Sankey in Studio, the page scrolls under the held zoom to the PlantUML and Vega-Lite
drawings, then the view comes back to the start. One caption and one mark per beat.

## Clip

| Field | Content |
| --- | --- |
| Length | 7.8 s |
| Size *(on screen)* | 1280x720 16:9 |
| Frame rate *(on screen)* | 24 fps |
| Outputs | silent, loops; MP4 (X, release), WebM (docs site), GIF 960 px (release notes, docs pages) |
| Cards | none |
| Logo | top right |
| Setting filmed | none of Studio's settings (Cream is the default theme); one VS Code window setting, "workbench.editor.editorActionsLocation": "hidden", so the logo sits clear of the tab bar's icons |
| Filmed on | Windows, VS Code 1.147.0, extension 1.14.1 from the Marketplace (no VSIX) |
| Stage | `stage/energy-note.md` open twice, side by side: Studio on the left (reading mode, Cream), the built-in text editor on the right (the whole text, no scroll), with `stage/diagrams/energy.mmd`, `stage/diagrams/supply.puml` and `stage/charts/output.vl.json` |

Off camera (`setup`): the document opened in the text editor, Split Editor Right, the left group
reopened with Studio ("Reopen Editor With..."), the two groups evened ("View: Reset Editor Group
Sizes"), Studio in reading mode and in Cream, the preview set to scroll on its own (the toolbar's
anchor button), the three drawings drawn, both panes at the top, the pointer parked off the window.

## 1. Three directives, three files

![Frame 0: the Sankey and the PlantUML sequence drawn on the Cream page in Studio on the left, the three directive blocks in the text editor on the right](frames/start.png)

![Mark 1: an orange outline around the three directive blocks in the text editor, at 1x](frames/04-mark-1.png)

| Field | Content |
| --- | --- |
| Time | 0 to 2.3 s (mark 1 from 0.3 to 1.7 s at 1x; the zoom starts at 1.7 s and takes 0.6 s) |
| Shot *(filmed)* | The whole window at 1x. On the right the text editor shows the `{mermaid}`, `{uml}` and `{vega-lite}` directives, each with its file, caption and alt text. On the left Studio shows the Sankey and the sequence diagram drawn from the first two files; the chart is just below the fold. |
| Text 1 *(on screen)* | Three directives, three diagram **files** |
| Zoom | drawings, hold to 6.5 s |
| Mark 1 *(on screen)* | Orange outline around the three directive blocks in the text editor, 0.3 to 1.7 s |

## 2. The Mermaid Sankey

![Mark 2: an orange outline around the Sankey and its caption, in the zoomed view](frames/05-mark-2.png)

| Field | Content |
| --- | --- |
| Time | 2.3 to 4.7 s (mark 2 from 2.4 to 3.9 s; the page scrolls from 4.0 s) |
| Shot *(filmed)* | The zoomed view holds on the Sankey: Solar, Wind and Hydro feed the Grid, which feeds Homes, Industry and Transport, in the theme's chart colours, with its caption. |
| Text 2 *(on screen)* | A **Mermaid** Sankey from its .mmd file |
| Mark 2 *(on screen)* | Orange outline around the Sankey and its caption, 2.4 to 3.9 s |

## 3. PlantUML and Vega-Lite

![Mark 3: an orange outline around the PlantUML sequence and the Vega-Lite chart with their captions](frames/06-mark-3.png)

![The zoomed view after the scroll](frames/others.png)

| Field | Content |
| --- | --- |
| Time | 4.7 to 7.8 s (the page has scrolled by 4.7 s; mark 3 from 4.9 to 6.4 s; the zoom ends at 6.5 s and takes 0.6 s, while the page scrolls back to the top) |
| Shot *(filmed)* | Under the same zoom Studio has scrolled: the PlantUML sequence from its `.puml` file and the Vega-Lite bar chart from its `.vl.json` file, each with its caption. The zoom goes out, the page returns to the top, and the loop starts again. |
| Text 3 *(on screen)* | **PlantUML** and **Vega-Lite** files, too |
| Mark 3 *(on screen)* | Orange outline around the two drawings and their captions, 4.9 to 6.4 s |

Expected result, the scenario's check (read from the preview and from disk):

- the Mermaid block is rendered, its picture is a Sankey (`aria-roledescription="sankey"`) with none
  of the ten Tableau10 colours;
- the PlantUML block is rendered with a picture and the page shows no error;
- the Vega-Lite block is rendered with a live SVG;
- each block shows its caption;
- one text editor beside Studio, showing the three directive lines;
- the workspace holds the four stage files and nothing else, each byte for byte its `stage/` copy.

## Review notes

Choices for you at this storyboard hand-back:

1. **The preview scrolls on its own.** At the defaults, scrolling Studio also scrolls the text
   editor. `setup` presses the toolbar's anchor button off camera, so the directive lines stay still
   on the right. No setting changes. A reader at the defaults would see the editor follow. The other
   choice is to let it follow (a new take).
2. **PlantUML keeps its own light colours** (lavender boxes), not Cream's: its diagrams follow light
   or dark only (`docs/user/plantuml.md`). No caption claims theme colours for it. The Sankey and the
   chart do take the theme's colours.
3. **Frame 0 shows two of the three drawings**: the chart is below the fold and shows in beat 3.
4. **The zoom crops the text editor** to a strip of about 84 px at the right edge (line numbers and
   a character or two). The Studio half is whole.
5. **The chart is flat** (360 by 66) and the Sankey is 430 by 240 (set in the `.mmd` file's own
   front matter), so each zoomed view holds its drawings.

Framing: your rhythm ruling (short, a visible zoom) replaces the spec's zoom at about 1x over both
panes. One zoom rect, scale 1.75; the page scrolls under it for beat 3. This clip writes no file, so
nothing is drawn again on screen.

- No `!include` in the PlantUML file: its source is never on screen, so it would show nothing.
- At 1x the caption pill covers the bottom of the sequence diagram and its caption in Studio.
- While the zoom goes out and the page scrolls back, Studio's sticky heading may show for a few
  frames.
- The kit's `03-zoomed` picture falls at the first frames of the scroll.
- Not filmed: the layout, the anchor button, the files themselves.
- Cream only: no theme switch, no Dark.
- Not checked by the author: motion, rhythm, the loop as watched.

Measured by the trial take (2026-12-03):

- Extension 1.14.1 from the Marketplace (`extensionSource` marketplace; the Marketplace's latest at
  that time was 1.14.1), VS Code 1.147.0, device scale 1.75, window 1169 by 660.
- Groups 579 and 581 px in an editor area of 1161 px, before and after "View: Reset Editor Group
  Sizes".
- Zoom rect 668 by 324 px at x 0, y 192; scale 1.75. Studio scrolls 288 px and is back at the top at
  7.21 s.
- Filmed 7.85 s, 68 screencast frames, playback rate 1.007.
- `check` passes every line: MP4 0.78 MB, WebM 0.44 MB, GIF 1.83 MB (960 px, 12 fps), loop seam
  SSIM 0.994. The directive lines and the Sankey's labels read in the 960 px GIF.
