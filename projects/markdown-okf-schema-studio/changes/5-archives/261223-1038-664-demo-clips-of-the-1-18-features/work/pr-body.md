## Summary

The review comments page did not show the comment features of 1.18.0 at work, and its one clip still said that threads are stored in a `.comments.json` file, while they are now in the Markdown itself. This adds four short recorded clips next to the text that explains them, and removes the old one.

## Deliverables

Four clips in `docs/user/review-comments.md`, each a real recording of the extension 1.18.0 built from this branch's base (`99fb2d8`), in VS Code 1.147.0 on Windows.

### discussions-in-markdown

Comment, reply and resolve with the Markdown text beside the preview, then the public specification of the comment syntax (CFM, Collaborative Flavored Markdown). It runs over 12 s because it has four beats.

![Comment, reply and resolve with the Markdown text beside the preview, then the public specification of the comment syntax (CFM, Collaborative Flavored Markdown). It runs over 12 s because it has four beats.](https://github.com/gsemet/markdown-okf-schema-studio/raw/598b8f650e68f0ecbd0d882724c9f944699376e9/docs/demo-video/clips/discussions-in-markdown/discussions-in-markdown.gif)

19.5 s; [MP4](https://github.com/gsemet/markdown-okf-schema-studio/raw/598b8f650e68f0ecbd0d882724c9f944699376e9/docs/demo-video/clips/discussions-in-markdown/discussions-in-markdown.mp4) 1.41 MB, [WebM](https://github.com/gsemet/markdown-okf-schema-studio/raw/598b8f650e68f0ecbd0d882724c9f944699376e9/docs/demo-video/clips/discussions-in-markdown/discussions-in-markdown.webm) 0.87 MB, GIF 2.77 MB; [contact sheet](https://github.com/gsemet/markdown-okf-schema-studio/raw/598b8f650e68f0ecbd0d882724c9f944699376e9/docs/demo-video/clips/discussions-in-markdown/contact-sheet.png), [check results](https://github.com/gsemet/markdown-okf-schema-studio/raw/598b8f650e68f0ecbd0d882724c9f944699376e9/docs/demo-video/clips/discussions-in-markdown/check.json).

### comment-edge-grips

The two ends of a comment's passage, dragged.

![The two ends of a comment's passage, dragged.](https://github.com/gsemet/markdown-okf-schema-studio/raw/598b8f650e68f0ecbd0d882724c9f944699376e9/docs/demo-video/clips/comment-edge-grips/comment-edge-grips.gif)

9 s; [MP4](https://github.com/gsemet/markdown-okf-schema-studio/raw/598b8f650e68f0ecbd0d882724c9f944699376e9/docs/demo-video/clips/comment-edge-grips/comment-edge-grips.mp4) 0.23 MB, [WebM](https://github.com/gsemet/markdown-okf-schema-studio/raw/598b8f650e68f0ecbd0d882724c9f944699376e9/docs/demo-video/clips/comment-edge-grips/comment-edge-grips.webm) 0.21 MB, GIF 0.56 MB; [contact sheet](https://github.com/gsemet/markdown-okf-schema-studio/raw/598b8f650e68f0ecbd0d882724c9f944699376e9/docs/demo-video/clips/comment-edge-grips/contact-sheet.png), [check results](https://github.com/gsemet/markdown-okf-schema-studio/raw/598b8f650e68f0ecbd0d882724c9f944699376e9/docs/demo-video/clips/comment-edge-grips/check.json).

### comment-picture-frame

A comment on part of a picture.

![A comment on part of a picture.](https://github.com/gsemet/markdown-okf-schema-studio/raw/598b8f650e68f0ecbd0d882724c9f944699376e9/docs/demo-video/clips/comment-picture-frame/comment-picture-frame.gif)

8 s; [MP4](https://github.com/gsemet/markdown-okf-schema-studio/raw/598b8f650e68f0ecbd0d882724c9f944699376e9/docs/demo-video/clips/comment-picture-frame/comment-picture-frame.mp4) 0.11 MB, [WebM](https://github.com/gsemet/markdown-okf-schema-studio/raw/598b8f650e68f0ecbd0d882724c9f944699376e9/docs/demo-video/clips/comment-picture-frame/comment-picture-frame.webm) 0.08 MB, GIF 0.33 MB; [contact sheet](https://github.com/gsemet/markdown-okf-schema-studio/raw/598b8f650e68f0ecbd0d882724c9f944699376e9/docs/demo-video/clips/comment-picture-frame/contact-sheet.png), [check results](https://github.com/gsemet/markdown-okf-schema-studio/raw/598b8f650e68f0ecbd0d882724c9f944699376e9/docs/demo-video/clips/comment-picture-frame/check.json).

### comment-whole-code-block

A thread on a whole code block.

![A thread on a whole code block.](https://github.com/gsemet/markdown-okf-schema-studio/raw/598b8f650e68f0ecbd0d882724c9f944699376e9/docs/demo-video/clips/comment-whole-code-block/comment-whole-code-block.gif)

10 s; [MP4](https://github.com/gsemet/markdown-okf-schema-studio/raw/598b8f650e68f0ecbd0d882724c9f944699376e9/docs/demo-video/clips/comment-whole-code-block/comment-whole-code-block.mp4) 0.22 MB, [WebM](https://github.com/gsemet/markdown-okf-schema-studio/raw/598b8f650e68f0ecbd0d882724c9f944699376e9/docs/demo-video/clips/comment-whole-code-block/comment-whole-code-block.webm) 0.20 MB, GIF 0.62 MB; [contact sheet](https://github.com/gsemet/markdown-okf-schema-studio/raw/598b8f650e68f0ecbd0d882724c9f944699376e9/docs/demo-video/clips/comment-whole-code-block/contact-sheet.png), [check results](https://github.com/gsemet/markdown-okf-schema-studio/raw/598b8f650e68f0ecbd0d882724c9f944699376e9/docs/demo-video/clips/comment-whole-code-block/check.json).

Privacy look, for each of the four clips: contact sheet, first and last frames, poster and key frames show the author `Reviewer` only, and no user name, home folder, personal path or example author name. Done by the AI agent that filmed them on the final takes (`99fb2d8`), and by an independent AI reviewer on the pushed files (`2d02aea`).

## Changes

- `docs/demo-video/clips/`: four new clip folders (storyboard, scenario, stage, MP4, WebM, GIF, poster, evidence); `comment-thread` deleted.
- `docs/user/review-comments.md`: the four GIFs, and one sentence on the thread of a whole code block.
- `test/site/siteClips.test.ts`: one test on that page.

## Impacts

Readers of the documentation see the new clips; on the documentation site each plays as a looping video, and the Videos page lists the new ones instead of the old one. No change to the extension.

No visual change in the extension: the before and after of the documentation page is one old GIF replaced by the four clips shown above.

## Blast radius

Documentation, media and one test; a plain `git revert` restores the previous page and clip.

Grade: 1

## Autonomous decisions

- The code block and the picture are two clips: a trial recording of both in one ran 15 s.
- The last beat of the discussions clip reaches the CFM specification through a link in the filmed document: opening the page in a tab beforehand showed the example author names.

## Known gaps

- Not filmed: the Studio canvas. It is a panel of the GitHub Copilot App, not a VS Code window.
- Not filmed: the Copilot question and answer thread. Copilot writes its reply in that same canvas.
- After **Thread** on a whole code block and save, the block is outlined but shows no badge until **Refresh**. The clip claims no badge; the older sentence of the page saying such a block shows its badge is unchanged.
- The clips were filmed on Windows only.
- Small artefacts stay in the frames: a tooltip in the code block clip, the unsaved-file dot after saving in the picture and discussions clips, and the preview's toolbar expanded for about a second over the specification page. The discussions clip also shows "Preview pending" for about half a second while the specification opens.
- A single local `just preflight` run did not pass. On the Windows machine used, ten release-script tests fail when a scoop shim is the first `node` on `PATH`, and four browser tests hang without bundles the run does not build; both sets pass when run apart, and CI is green.

<details>
<summary>Details</summary>

## Human decisions

- The clips go in the documentation only, not in the README or the release notes.
- What the repository's clip recording tool cannot film is reported, never imitated.
- The old `comment-thread` clip is deleted in this pull request.

## Test plan

- [x] New or changed tests (they fail on the previous code)
- [x] Requirements: no behaviour change
- [x] Changelog: no user-facing change
- [x] Local gates at `2d02aea`: requirements log check and no-merge-commits check pass; `just check` passed on the change before the page's paragraph move, after which the site clips test passed; `just preflight` at `2d02aea` passed its security and other static steps, and the two failing test sets passed when run apart (see Known gaps)
- [x] Evidence: before at `99fb2d8`, after at `2d02aea`: the new test fails on the base page and passes here; the built site plays each clip as a looping video
- [x] Review: approved at `2d02aea`, carried to `598b8f6` (clean rebase onto the stack)
- [x] Verified at `2d02aea`, carried to `598b8f6`
- [x] CI green at `598b8f6`

</details>

## Internal references

CR-664 demo-clips, batch 16.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
