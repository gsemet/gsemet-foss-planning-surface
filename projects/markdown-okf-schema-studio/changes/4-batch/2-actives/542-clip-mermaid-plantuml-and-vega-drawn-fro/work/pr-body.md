## Summary

Studio draws a Mermaid diagram, a PlantUML diagram and a Vega-Lite chart kept in their own files, but the documentation shows none of it in motion. This adds a 9 second feature clip: a note names three files with three directives, Studio draws all three beside the text, and the view then moves to the directive lines. The clip kit gains the camera move (a pan) that this ending needs.

## Deliverables

The clip, filmed with extension 1.14.1 installed from the Marketplace:

![A note names three diagram files with three directives, shown as text beside Studio: Studio draws the Mermaid Sankey, the PlantUML sequence and the Vega-Lite bar chart from them, then the view pans from the drawings to the three directive lines](https://github.com/gsemet/markdown-okf-schema-studio/raw/fdff7a3da622a2e660a4ad40aa9aee85b95d5c28/docs/demo-video/clips/diagram-files-mermaid-plantuml-vega/diagram-files-mermaid-plantuml-vega.gif)

- MP4: https://github.com/gsemet/markdown-okf-schema-studio/raw/fdff7a3da622a2e660a4ad40aa9aee85b95d5c28/docs/demo-video/clips/diagram-files-mermaid-plantuml-vega/diagram-files-mermaid-plantuml-vega.mp4
- WebM: https://github.com/gsemet/markdown-okf-schema-studio/raw/fdff7a3da622a2e660a4ad40aa9aee85b95d5c28/docs/demo-video/clips/diagram-files-mermaid-plantuml-vega/diagram-files-mermaid-plantuml-vega.webm
- Storyboard: [clip.md](https://github.com/gsemet/markdown-okf-schema-studio/blob/fdff7a3da622a2e660a4ad40aa9aee85b95d5c28/docs/demo-video/clips/diagram-files-mermaid-plantuml-vega/clip.md)

| Time | Caption | What shows |
| --- | --- | --- |
| 0 to 2.3 s | Three directives, three diagram files | the whole window; the three directive blocks are outlined, then the view zooms onto Studio |
| 2.3 to 4.7 s | A Mermaid Sankey from its .mmd file | the Sankey is outlined, then the page scrolls |
| 4.7 to 6.5 s | PlantUML and Vega-Lite files, too | the sequence diagram and the bar chart are outlined |
| 6.5 to 9.0 s | Include and see external diagrams directly in Markdown | the view pans, at the same zoom, to the three directive lines, which are outlined; the clip ends there and loops |

A storyboard can now move the held zoom to a second part of the window:

```text
| Zoom | drawings, hold to 9.0 s |
| Pan  | raw, 6.5 to 7.4 s |        <- new, optional row
```

```js
await t.pan("raw", rect);             // new scenario helper
```

## Changes

- `docs/demo-video/clips/diagram-files-mermaid-plantuml-vega/`: the stage, the storyboard, the scenario, and the rendered MP4, WebM, GIF, poster, contact sheet, key frames and `check.json` (MP4 and WebM at 1280x720 and 24 fps, GIF at 960 px and 12 fps, binaries in Git LFS).
- Clip kit: an optional `Pan` row and the `t.pan(id, rect)` helper; the camera is now a pure function (`remotion/src/camera.mjs`) used by `Clip.tsx`. With a pan the zoom may hold to the end of the clip. The clip guideline describes it.
- `docs/user/mermaid.md` and `docs/user/charts.md`: the clip's GIF.
- Tests: the camera and the `Pan` row, the shipped storyboard, stage texts and scenario checks, and one site test per page that plays the clip.

## Impacts

No visual change in the extension (no `src/` or `sphinx/` file changes). The Mermaid and charts pages of the user docs gain the clip shown in Deliverables. Clips without a `Pan` row are framed as before.

This pull request is stacked on #598 (the draw.io and Excalidraw clip): it targets that pull request's branch and shows only its own three commits, and merging it also merges #598 below it. Both add tests to `storyboard.test.mjs`, `check.test.mjs` and `siteClips.test.ts`; the rebase onto #598's head `fea10a4` had no conflict.

## Blast radius

Grade: 2. The clip kit's framing code is shared by every clip's render. It does not ship in the extension, and a plain `git revert` restores the previous state.

## Test plan

- [x] New or changed tests at `fdff7a3`: the camera, the `Pan` row, the shipped storyboard, stage texts and checks, and one site test per page (they pass in the local run at this commit; that they fail without the kit change and the clip files was shown at `51fb773`, the same three commits before the rebase onto #598)
- [x] Requirements at `fdff7a3` (carried from `51fb773`: the same three commits, rebased): No behaviour change (`just requirements-update` leaves nothing to change; two added test markers on `SwRS-MDOKFSTUDIO-CORE-095`)
- [x] Changelog at `fdff7a3`: No user-facing change (no `feat` or `fix` commit)
- [x] Local gates at `fdff7a3`: `just preflight` run at this commit passes on Windows (static and security stages): unit 5881 pass, 8 skipped, 0 fail; clip kit 70; security scan 0 blocking findings
- [x] Review at `fdff7a3` (carried from `51fb773`: the same three commits, rebased): an independent review approved them
- [x] CI green at `fdff7a3` (`static`, `static-windows`, `security`, `viewer-graph`; the visual and real VS Code window jobs did not run)

## What the clip proves

Proved by the take in a real VS Code 1.147.0 window, with its results in `check.json` (every line passes): Studio in reading mode and the text editor side by side, each half the width; the Mermaid file drawn as a Sankey in the theme's chart colours; the PlantUML file drawn with no error; the Vega-Lite file drawn as a live chart; each with its caption; the three directive lines on screen; no stage file changed. A second, separate take of the committed clip folder at `51fb773` also passes every check line; at `fdff7a3` the clip folder and the kit's non-test code are unchanged, and no take was made there.

| Host | VS Code | Extension | Expected | Proof |
| --- | --- | --- | --- | --- |
| Windows | 1.147.0 | Marketplace 1.14.1 | three files drawn beside their directives; check passes | the take and `check.json`; a second take at `51fb773` |
| macOS | 1.147.0 | Marketplace 1.14.x | the same | not proved |
| Linux | 1.147.0 | Marketplace 1.14.x | the same | not proved |

## Known gaps

- The scroll to the second and third drawings is less even than in the trial cut approved with the storyboard: two frames stand still (about 4.3 and 4.5 s) and the largest step is 121 px, against one still frame and 114 px. The kit puts the captured frames on a 25 fps grid before sampling them at 24 fps, so each take falls differently; this is the most even of five takes.
- The kit also keeps captured frames in their arrival order, and `check` measures neither this nor the uneven step. A first take whose frames arrived out of order passed `check` and was discarded. Fixing the kit is a separate change.
- No test runs the pan from the take to the rendered clip: the camera and the `Pan` row are tested, and this clip's take is the end-to-end proof.
- The preview is set to scroll on its own before filming, so the directive lines stay still. At the default settings the text editor follows the preview.
- PlantUML keeps its own colours; the Sankey and the chart take the theme's.
- macOS and Linux are not proved: the clip was filmed and checked on Windows only.
- Motion, rhythm and the loop as watched are not checked by the take: they are judged by watching.

## Autonomous decisions

- The clip's script writes out the demo file texts, so that a test compares them with the files.
- No `!include` in the PlantUML file: its source is never on screen, so it would show nothing.
- The same scenario was filmed five times and the take with the most even scroll among the usable ones is kept, although it is still less even than the trial cut approved with the storyboard.
