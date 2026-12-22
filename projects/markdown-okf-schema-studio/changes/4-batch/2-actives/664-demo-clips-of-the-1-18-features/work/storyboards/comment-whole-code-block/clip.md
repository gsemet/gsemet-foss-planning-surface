---
title: Feature clip comment-whole-code-block
status: draft
date: 2026-12-22
---

# Feature clip: comment-whole-code-block

## Clip

| Field | Content |
| --- | --- |
| Length | 10.0 s |
| Size *(on screen)* | 1280x720 16:9 |
| Frame rate *(on screen)* | 15 fps |
| Outputs | silent, loops; WebM (docs site), GIF 960 px (docs page), MP4 |
| Cards | none |
| Logo | top right |
| Setting filmed | `markdownOkfSchemaStudio.comments.authorName`: `Reviewer` (the kit's profile) |
| Filmed on | Windows, VS Code 1.147.0, extension VSIX built from the branch |
| Stage | `stage/install.md` |

## 1. Start the thread

| Field | Content |
| --- | --- |
| Time | 0 to 5.2 s |
| Shot *(filmed)* | Studio in edit mode. The editor of the code block, Thread, the message, save. |
| Text 1 *(on screen)* | **Thread** in the editor of a code block comments on the whole block |
| Badge save *(on screen)* | Ctrl+Enter / ⌘Enter |

![The message typed in the thread block of the editor](frames/thread-typed.png)

## 2. Read it

| Field | Content |
| --- | --- |
| Time | 5.2 to 10.0 s |
| Shot *(filmed)* | The block is outlined; a click on it opens the thread. |
| Text 2 *(on screen)* | The block is **outlined**: click it to read the thread |

![The block after save: outlined, with no badge below it](frames/outlined.png)

![The thread of the code block opened from the outlined block](frames/opened.png)

## Review notes

- Draft, trial take of round 1. All kit checks pass (`check.json`). Sheet: `contact-sheet.png`.
- **Finding, a difference from the specification.** After **Thread** and Ctrl+Enter, the block gets its outline
  but no badge below it: still none 5 s later, nor after leaving edit mode; the badge shows after **Refresh**,
  and at once when the file is opened with the thread in it. `docs/user/review-comments.md` says the block is
  outlined and shows its badge. The clip opens the thread by a click on the outlined block and does not press
  Refresh. Reproduction: `work/probes/code-badge/`.
- Split from `comment-code-and-picture`: the combined trial take was 15.0 s, over 12 s.
- `window.zoomLevel` 1.1, so that the thread block of the editor stays above the caption; its last line `-->`
  and the editor's buttons are under the caption.
- The popover shows the take's date and time.
