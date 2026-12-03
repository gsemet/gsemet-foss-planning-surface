## Summary

Studio draws draw.io diagrams and Excalidraw drawings kept in their own files, but the two documentation pages that explain it show nothing in motion. This adds a 6.8 second feature clip: a Markdown document includes a draw.io file and an Excalidraw file with the `{drawio}` and `{excalidraw}` directives, Studio draws both, and when the draw.io file is saved again the flow is drawn again with its new step.

## Deliverables

The clip, filmed with extension 1.14.1 installed from the Marketplace:

![A Markdown document in the text editor beside Studio: the drawio and excalidraw directives each name a file, Studio draws the flow and the hand-drawn sketch, and when the draw.io file is saved again with a Review step the flow is drawn again](https://github.com/gsemet/markdown-okf-schema-studio/raw/146e768040e1accf25f223c748bb8f94fdb82c15/docs/demo-video/clips/drawio-excalidraw-files/drawio-excalidraw-files.gif)

- MP4: https://github.com/gsemet/markdown-okf-schema-studio/raw/146e768040e1accf25f223c748bb8f94fdb82c15/docs/demo-video/clips/drawio-excalidraw-files/drawio-excalidraw-files.mp4
- WebM: https://github.com/gsemet/markdown-okf-schema-studio/raw/146e768040e1accf25f223c748bb8f94fdb82c15/docs/demo-video/clips/drawio-excalidraw-files/drawio-excalidraw-files.webm
- Storyboard: [clip.md](https://github.com/gsemet/markdown-okf-schema-studio/blob/146e768040e1accf25f223c748bb8f94fdb82c15/docs/demo-video/clips/drawio-excalidraw-files/clip.md)

| Time | Caption | What shows |
| --- | --- | --- |
| 0 to 2.8 s | Include **Excalidraw** and **draw.io** from external files | the whole window for a quarter of a second, then a close view of the text; the two directive blocks are outlined; from 2.4 s the view moves to Studio |
| 2.8 to 6.8 s | Agent or human edit files, they are **rendered directly** in your Markdown | the two drawings in Studio; the draw.io file is saved again, the flow is drawn again with its Review step (4.1 s) and is outlined until 6.0 s |

## Changes

- `docs/demo-video/clips/drawio-excalidraw-files/`: the stage, the storyboard, the scenario, and the rendered MP4, WebM, GIF, poster, contact sheet, key frames and `check.json` (MP4 and WebM at 1280x720 and 24 fps, GIF at 960 px and 12 fps, binaries in Git LFS).
- `docs/user/drawio.md` and `docs/user/excalidraw.md`: the clip's GIF under the example of a drawing kept in its own file.
- Tests: the shipped storyboard, stage texts and scenario checks in the clip kit, and one site test per page that plays the clip.

## Impacts

No visual change in the extension (no `src/` or `sphinx/` file changes). The draw.io and Excalidraw pages of the user docs gain the clip shown in Deliverables.

## Blast radius

Grade: 1. Documentation, clip kit tests and site tests only; a plain `git revert` restores the previous state.

## Test plan

The branch is one commit, `146e768`. Its earlier commits were squashed into it without changing a file, so a check marked "carried" ran on the same files before the squash.

- [x] New or changed tests (storyboard, stage, check and site tests): pass at `146e768`; that they fail without the shipped clip files was shown at `146e768` (carried from `4cd2203`)
- [x] Requirements at `146e768`: No behaviour change (two added test markers on `SwRS-MDOKFSTUDIO-CORE-095`)
- [x] Changelog at `146e768`: No user-facing change (no `feat` or `fix` commit)
- [x] Local gates at `146e768`: `just preflight` passes on Windows (static and security stages): unit 5881 pass, 8 skipped, 0 fail; clip kit 70; security scan 0 blocking findings
- [x] Review at `146e768` (carried from `4cd2203`): an independent review approved it
- [x] CI green at `146e768` (`checks`, `static`, `static-windows`, `security`, `viewer-graph`; the visual and real VS Code window jobs did not run)

## What the clip proves

Proved by the take in a real VS Code 1.147.0 window, with its results committed at `146e768` (`check.json`: passed, all 20 lines): the text editor and Studio are side by side, each half the width; both files are drawn in the Cream theme; after the saved version of the draw.io file is written, that drawing is drawn again with a new picture (seen 705 ms after the write), while the document and the Excalidraw drawing are unchanged. A second, separate take of the committed clip folder at `146e768` (carried from `4cd2203`) also drew both files and drew the draw.io file again (767 ms after the write). The edit in draw.io itself is not filmed: the take writes the saved file.

| Host | VS Code | Extension | Expected | Proof |
| --- | --- | --- | --- | --- |
| Windows | 1.147.0 | Marketplace 1.14.1 | side by side; both drawn in Cream; the changed file drawn again; check passes | the take and its `check.json` at `146e768` (carried from `4cd2203`) |
| macOS | 1.147.0 | Marketplace 1.14.x | the same | not proved |
| Linux | 1.147.0 | Marketplace 1.14.x | the same | not proved |

## Known gaps

- macOS and Linux are not proved: the clip was filmed and checked on Windows only.
- Motion, rhythm and the loop as watched are not checked by the take: they are judged by watching.

## Autonomous decisions

- One clip covers both directives, with neutral demo files: a draw.io flow and a hand-drawn Excalidraw sketch. The change filmed is a violet Review step added to the draw.io flow; the sketch does not change.
- The clip is filmed with the extension installed from the Marketplace, not with a build of this branch.
- Studio's page scrollbar is made transparent for the take only, with no layout change; a reader's preview shows it.
- Its GIF goes on the two documentation pages, under the example of a drawing kept in its own file.
- No requirement is added or changed, as no behaviour changes.
- The clip's script writes out the demo file texts, so that a test compares them with the files.

