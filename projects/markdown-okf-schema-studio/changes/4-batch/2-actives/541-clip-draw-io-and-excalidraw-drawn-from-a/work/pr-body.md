## Summary

**Draft: the maintainer rejected the clip below. A new clip is being prepared; this pull request is not to be merged as it is.**

Studio draws draw.io diagrams and Excalidraw drawings kept in their own files, but the two documentation pages that explain it show nothing in motion. This adds a 7.4 second feature clip: a Markdown document names a draw.io file and an Excalidraw file with the `{drawio}` and `{excalidraw}` directives, Studio draws both beside the text, and when the draw.io file is saved again the flow is drawn again with its new step.

## Deliverables

The clip, filmed with extension 1.14.1 installed from the Marketplace:

![A Markdown document in the text editor beside Studio: two directives name two files, Studio draws the flow and the hand-drawn sketch, and when the draw.io file is saved again with a Review step the flow is drawn again](https://github.com/gsemet/markdown-okf-schema-studio/raw/77a68d6d4ef9af552e20cfbad68c03aa314fb4c8/docs/demo-video/clips/drawio-excalidraw-files/drawio-excalidraw-files.gif)

- MP4: https://github.com/gsemet/markdown-okf-schema-studio/raw/77a68d6d4ef9af552e20cfbad68c03aa314fb4c8/docs/demo-video/clips/drawio-excalidraw-files/drawio-excalidraw-files.mp4
- WebM: https://github.com/gsemet/markdown-okf-schema-studio/raw/77a68d6d4ef9af552e20cfbad68c03aa314fb4c8/docs/demo-video/clips/drawio-excalidraw-files/drawio-excalidraw-files.webm
- Storyboard: [clip.md](https://github.com/gsemet/markdown-okf-schema-studio/blob/77a68d6d4ef9af552e20cfbad68c03aa314fb4c8/docs/demo-video/clips/drawio-excalidraw-files/clip.md)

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

- [x] New or changed tests at `77a68d6` (carried from `fea10a4`, clean rebase onto `main`) (storyboard, stage, check and site tests; they fail without the shipped clip files)
- [x] Requirements at `77a68d6` (carried from `fea10a4`, clean rebase onto `main`): No behaviour change (`just requirements-update` leaves nothing to change; two added test markers on `SwRS-MDOKFSTUDIO-CORE-095`)
- [x] Changelog at `77a68d6` (carried from `fea10a4`, clean rebase onto `main`): No user-facing change (no `feat` or `fix` commit)
- [x] Local gates at `77a68d6` (carried from `fea10a4`, clean rebase onto `main`): `just preflight` run at `fea10a4` passes on Windows (static and security stages): unit 5879 pass, 8 skipped, 0 fail; clip kit 58; security scan 0 blocking findings
- [x] Review at `77a68d6` (carried from `fea10a4`, clean rebase onto `main`): an independent review approved it
- [x] CI green at `77a68d6` (`static`, `static-windows`, `security`, `viewer-graph`; the visual and real VS Code window jobs did not run)

## What the clip proves

Proved by the take in a real VS Code 1.147.0 window, with its results committed at `77a68d6` (carried from `fea10a4`) (`check.json`: passed, all 20 lines): the text editor and Studio are side by side, each half the width; both files are drawn in the Cream theme; after the saved version of the draw.io file is written, that drawing is drawn again with a new picture (seen 609 ms after the write), while the document and the Excalidraw drawing are unchanged. A second, separate take of the committed clip folder at `77a68d6` (carried from `fea10a4`, clean rebase onto `main`) also drew both files and drew the draw.io file again (682 ms after the write). The edit in draw.io itself is not filmed: the take writes the saved file.

| Host | VS Code | Extension | Expected | Proof |
| --- | --- | --- | --- | --- |
| Windows | 1.147.0 | Marketplace 1.14.1 | side by side; both drawn in Cream; the changed file drawn again; check passes | the take and `check.json` at `77a68d6` (carried from `fea10a4`) |
| macOS | 1.147.0 | Marketplace 1.14.x | the same | not proved |
| Linux | 1.147.0 | Marketplace 1.14.x | the same | not proved |

## Known gaps

- The redrawn flow first appears at 3.88 s and its outline starts at 4.4 s, so it shows about half a second without the outline; the storyboard was approved with this timing.
- macOS and Linux are not proved: the clip was filmed and checked on Windows only.
- Motion, rhythm and the loop as watched are not checked by the take: they are judged by watching.

## Autonomous decisions

- One clip covers both directives, with neutral demo files: a draw.io flow and a hand-drawn Excalidraw sketch. The change filmed is a violet Review step added to the draw.io flow; the sketch does not change.
- The clip is filmed with the extension installed from the Marketplace, not with a build of this branch.
- Its GIF goes on the two documentation pages, under the example of a drawing kept in its own file.
- No requirement is added or changed, as no behaviour changes.
- The clip's script writes out the demo file texts, so that a test compares them with the files.
- The title of the test commit is shorter than first planned, to stay within the project's 71 characters.
