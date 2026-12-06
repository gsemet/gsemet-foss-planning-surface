# Release 1.15.1 report

Published on 2026-12-06 (times are UTC).

## Release

- Tag: `v1.15.1` at `8d44f0bf0db7ca41d8a3cb30d9d66d29340c8825`, made by CI's `tag-release` at 09:29:58.
- GitHub release: https://github.com/gsemet/markdown-okf-schema-studio/releases/tag/v1.15.1
  (published 09:31:14, not a draft; assets: `markdown-okf-schema-studio.vsix`,
  `comment-image-before-after.png`, `comment-thread-in-file.gif`; the body is the reviewed
  `release-notes.md`, image links pointing to the release assets).
- Version pull request: https://github.com/gsemet/markdown-okf-schema-studio/pull/609, merged by
  rebase at 09:17:19 by the steering session under the grant (releases=1).
- Ships: pull request 607 (a comment keeps an image or a URL whole, the widened comment on an image
  that ends a note or alert) and the comment thread feature clip.

## CI runs

| What | Run | Head | Result |
| --- | --- | --- | --- |
| Heavy run on `main` before the version commit | 47421300083 | `0e617fde` | success, heavy jobs included |
| Pull request 609 checks | 47631279153 | `3e16a206` | success |
| Version push on `main` | 47632307349 | `8d44f0bf` | success on the first attempt |
| Release VSIX (dispatched, `main`) | 47633426054 | `8d44f0bf` | success on the first attempt, 1m19s |

Version push, job by job: `static`, `static-windows`, `security`, `visual-scope`, `visual`,
`visual-2`, `viewer-graph`, `release-check`, `integration (1)`, `integration (2)`,
`acceptance (trust-security)`, `stress (1)`, `stress (2)`, `report`, `checks`, `tag-release`,
`release`, `pages / build-site`, `pages / deploy-pages` succeeded; `perf-547`, `toc-loop` and
`gallery` were skipped. No job was re-run. Release VSIX: every step green, the Marketplace step
at 09:31:09, the GitHub release attach step at 09:31:15, the Open VSX step at 09:31:18.

## Channels

- VS Code Marketplace: HTTP 200 for 1.15.1 at the first check, within 3 minutes of the publish step.
- Open VSX: the publish step green at 09:31:18; 404 on every check once a minute until 09:43,
  HTTP 200 at 09:44:16 (about 13 minutes). No recovery dispatch. It was past the 10-minute mark of
  the guideline but under its 15 minutes, so no step log was read.
- Pages: https://gsemet.github.io/markdown-okf-schema-studio/ deployed at 09:33:11, HTTP 200.

## Issues closed by this release

None: pull request 607 and the clip carry no closing reference (`gh pr view 607 --json
closingIssuesReferences` is empty). No comment to post, no approval to ask.

## Left to the owner

- The announcement thread: `docs/releases-notes/2026-12-06-v1.15.1/tweet.md`, not posted.
- Step 7 (clip): drag `comment-thread-in-file.mp4` from the release folder into the GitHub release
  at the clip highlight in place of its GIF line, check the page plays it without the GIF, and
  attach it to post 1 of the thread. Not done by the agent.

## Clip

`comment-thread-in-file` (MP4 and GIF in the release folder). The GIF is in the release body and its
asset is attached; step 7 (the MP4 in the release body, post 1) is the owner's and was not done.
No frame of the PNG or of four sampled frames of the GIF shows the user name or the home folder.
