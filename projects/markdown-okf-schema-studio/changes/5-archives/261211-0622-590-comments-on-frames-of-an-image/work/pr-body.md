## Summary

A reviewer could only comment an image as a whole, and could not say which button or which corner of a screenshot the comment is about. In the preview, the reviewer now drags one or several rectangular frames on a picture and comments on them. The picture and its Markdown are not altered.

## Deliverables

Frames are stored in the thread block of the Markdown file, in the picture's own pixels, so preview zoom, page width and displayed size do not shift them:

```markdown
Click <!-- COMMENT:t_9c8d7e6f:start -->![The settings page](images/settings.png)<!-- COMMENT:t_9c8d7e6f:end --> to open it.

<!-- COMMENT:t_9c8d7e6f:thread
<target kind="image" image="1" src="images/settings.png">
<frame x="1210" y="36" width="388.5" height="96"/>
</target>
<comment id="c_1a2b3c4d" name="Ada" date="2026-12-10T13:00:00.000Z">
These two buttons should be aligned.
</comment>
-->
```

```mermaid
flowchart LR
  D[page: drag on a picture] -->|create message: rank, address, frames| H[host: image comments]
  H -->|one edit| M[Markdown: markers and thread block]
  M -->|read| F[core: find the picture again]
  F -->|found or not found| O[page: frames drawn over the picture]
```

## Changes

- The thread block gains a `<target kind="image">` element with 1 to 20 `<frame>` elements; an unreadable one makes the block invalid, never rewritten.
- Frames work on Markdown and reference images, `<img>`, `{image}`, `{figure}`, SVG files and inline SVG pictures. Diagrams, broken pictures and pictures with no native size take none.
- Frames are drawn in a layer over the content, so the rendered picture, copy as Markdown and HTML export are unchanged.
- A picture that is no longer there keeps its thread on the whole picture with "Target not found".
- The review skill's comment script lists the frames and keeps them on reply.
- Fixed on the way: an included paragraph holding only an image is again treated as included content.

## Impacts

Before is the main branch at 0c1d79a, where a thread with frames shows as orphaned and a drag draws nothing; after is b2fce84.

Drawing two frames:

| | Before | After |
| --- | --- | --- |
| Light | ![before drawing light](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/d8cccd325e7b6e92c198ee10648323b941abba60/before-drawing-light.png) | ![after drawing light](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/d8cccd325e7b6e92c198ee10648323b941abba60/after-drawing-light.png) |
| Dark | ![before drawing dark](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/d8cccd325e7b6e92c198ee10648323b941abba60/before-drawing-dark.png) | ![after drawing dark](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/d8cccd325e7b6e92c198ee10648323b941abba60/after-drawing-dark.png) |

Saved comments at zoom 70 %:

| | Before | After |
| --- | --- | --- |
| Light | ![before saved 70 light](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/d8cccd325e7b6e92c198ee10648323b941abba60/before-saved-70-light.png) | ![after saved 70 light](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/d8cccd325e7b6e92c198ee10648323b941abba60/after-saved-70-light.png) |
| Dark | ![before saved 70 dark](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/d8cccd325e7b6e92c198ee10648323b941abba60/before-saved-70-dark.png) | ![after saved 70 dark](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/d8cccd325e7b6e92c198ee10648323b941abba60/after-saved-70-dark.png) |

At zoom 200 % the frames stay over the same areas:

![after saved 200 light](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/d8cccd325e7b6e92c198ee10648323b941abba60/after-saved-200-light.png)

A picture that is no longer there:

![after notfound popover 70 light](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/d8cccd325e7b6e92c198ee10648323b941abba60/after-notfound-popover-70-light.png)

Known gaps:

- Frames are drawn with a mouse or a pen only, not by touch or keyboard.
- The frames come after the page content in the Tab order.
- A picture that begins its line of a footnote takes no frame.
- A drag started in about the first second of a preview, while the toolbar hint is shown, can place the frame lower than pressed or draw none.
- Frames of a saved comment cannot be moved, resized or removed yet.

## Blast radius

- **2**: several features or shared code; revert is possible but needs checks or follow-ups.

Grade: 2. The preview's pointer handling and the review script change, and the comment format only gains an element, so existing files read as before. After a revert, a thread with frames written by this version shows as orphaned and is not rewritten.

## Autonomous decisions

- Several frames can be drawn while the comment box is open; a plain click on an image inside a link still follows the link.
- At most 20 frames per comment, each at least 8 by 8 pixels as shown, values stored with at most two decimals.
- A picture replaced by a smaller one keeps its frames, cut to the picture; a frame wholly outside it is not drawn and the whole picture is outlined instead.
- A drag that starts on a saved frame, with no popover open, draws a new frame.
- A broken picture and a picture with no native size take no frame.
- An inline SVG picture is found by its position among the pictures, with no address, and its frames are measured from the top-left of its `viewBox`.
- A comment with frames marks nothing else between its markers; frames can also be drawn in edit mode, and where the markers must widen to the whole block.
- The review skill lists the frames and keeps them on reply, as it does for a code passage.
- Pictures inside containers (`<details>`, tabs, sections) carry two invisible line attributes in the preview, removed from the export, so that their frames can be saved.

## Approved requirements changed

StRS-MDOKFSTUDIO-REVIEW-003: "selects text" becomes "selects text or draws frames on an image", with a rationale line and a step option for drawing frames.

## Test plan

- [x] New or changed tests (they fail on the previous code): at b2fce84
- [x] Requirements: SwRS added and updated, markers in code and tests, `just requirements-update`: at a62b23e
- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`: at b2fce84
- [x] Local gates: `just preflight` and `just requirements-ids-check origin/main` at a62b23e (on Windows the visual, integration, acceptance and performance stages are left to CI)
- [x] Review: approved at a62b23e
- [x] CI green: pull request checks at b2fce84; real VS Code integration, acceptance, performance and stress at a62b23e (b2fce84 differs by one changelog line)

🤖 Generated with [Claude Code](https://claude.com/claude-code)
