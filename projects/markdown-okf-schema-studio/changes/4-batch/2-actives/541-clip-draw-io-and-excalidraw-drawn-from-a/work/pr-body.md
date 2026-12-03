## Summary

Studio draws draw.io diagrams and Excalidraw drawings kept in their own files, but the two documentation pages that explain it show nothing in motion. This adds a 7.4 second feature clip: a Markdown document names a draw.io file and an Excalidraw file with the `{drawio}` and `{excalidraw}` directives, Studio draws both beside the text, and when the draw.io file is saved again the flow is drawn again with its new step.

## Deliverables

The clip, filmed with extension 1.14.1 installed from the Marketplace:

![A Markdown document in the text editor beside Studio: two directives name two files, Studio draws the flow and the hand-drawn sketch, and when the draw.io file is saved again with a Review step the flow is drawn again](https://github.com/gsemet/markdown-okf-schema-studio/raw/@HEAD@/docs/demo-video/clips/drawio-excalidraw-files/drawio-excalidraw-files.gif)

- MP4: https://github.com/gsemet/markdown-okf-schema-studio/raw/@HEAD@/docs/demo-video/clips/drawio-excalidraw-files/drawio-excalidraw-files.mp4
- WebM: https://github.com/gsemet/markdown-okf-schema-studio/raw/@HEAD@/docs/demo-video/clips/drawio-excalidraw-files/drawio-excalidraw-files.webm
- Storyboard: [clip.md](https://github.com/gsemet/markdown-okf-schema-studio/blob/@HEAD@/docs/demo-video/clips/drawio-excalidraw-files/clip.md)

| Time | Caption | What shows |
| --- | --- | --- |
| 0 to 2.3 s | Two directives name two files | the whole window; the two directive blocks are outlined, then the view zooms toward Studio |
| 2.3 to 3.6 s | Studio draws them | the two drawings are outlined |
| 3.6 to 7.4 s | Save the file: it is drawn again | the flow, with its new Review step, is outlined; then back to the whole window |

## Changes

- `docs/demo-video/clips/drawio-excalidraw-files/`: the stage, the storyboard, the scenario, and the rendered MP4, WebM, GIF, poster, contact sheet, key frames and `check.json` (MP4 and WebM at 1280x720 and 24 fps, GIF at 960 px and 12 fps, binaries in Git LFS).
- `docs/user/drawio.md` and `docs/user/excalidraw.md`: the clip's GIF under the example of a drawing kept in its own file.
- Tests: the shipped storyboard, stage texts and scenario checks in the clip kit, and one site test per page that plays the clip.

## Impacts

No visual change in the extension (no `src/` or `sphinx/` file changes). The draw.io and Excalidraw pages of the user docs gain the clip shown in Deliverables.

## Blast radius

Grade: 1. Documentation, clip kit tests and site tests only; a plain `git revert` restores the previous state.

## Test plan

- [ ] New or changed tests (they fail on the previous code)
- [ ] Requirements: No behaviour change (`just requirements-update` leaves nothing to change; two added test markers on `SwRS-MDOKFSTUDIO-CORE-095`)
- [ ] Changelog: No user-facing change (no `feat` or `fix` commit)
- [ ] Local gates
- [ ] Review
- [ ] CI green

## What the clip proves

Proved by the take in a real VS Code 1.147.0 window (`check.json`: passed, all 20 lines): the text editor and Studio are side by side, each half the width; both files are drawn in the Cream theme; after the saved version of the draw.io file is written, that drawing is drawn again with a new picture (seen 609 ms after the write), while the document and the Excalidraw drawing are unchanged. The edit in draw.io itself is not filmed: the take writes the saved file.

| Host | VS Code | Extension | Expected | Proof |
| --- | --- | --- | --- | --- |
| Windows | 1.147.0 | Marketplace 1.14.1 | side by side; both drawn in Cream; the changed file drawn again; check passes | the take, `check.json` |
| macOS | 1.147.0 | Marketplace 1.14.x | the same | not proved |
| Linux | 1.147.0 | Marketplace 1.14.x | the same | not proved |

## Known gaps

- The redrawn flow first appears at 3.88 s and its outline starts at 4.4 s, so it shows about half a second without the outline; the storyboard was approved with this timing.
- macOS and Linux are not proved: the clip was filmed and checked on Windows only.
- Motion, rhythm and the loop as watched are not checked by the take: they are judged by watching.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
