# Release 1.15.0 report

Published on 2026-12-04 (times are UTC).

## Release

- Tag: `v1.15.0` at `a6e80842573e85fb3776508d2cff6168a3a4c090`, made by CI's `tag-release`.
- GitHub release: https://github.com/gsemet/markdown-okf-schema-studio/releases/tag/v1.15.0
  (published 16:33:48, not a draft, marked latest; assets: the VSIX, `comment-thread-in-file.png`,
  `comment-highlight-words.png`; both images load).
- Version pull request: https://github.com/gsemet/markdown-okf-schema-studio/pull/608, merged by
  rebase at 16:19:44 by the steering session under the grant (02-answers A9).

## CI runs

| What | Run | Head | Result |
| --- | --- | --- | --- |
| Heavy run on `main` before the version commit | 47280337900 | `f2fb635f` | success, 16 jobs, 5 skipped |
| Pull request 608 checks | 47372272029 | `4ae77c2c` | success, 9 jobs, 10 skipped |
| Version push on `main` | 47374687664 | `a6e80842` | success on the first attempt |
| Release VSIX (dispatched, `main`) | 47376987307 | `a6e80842` | success on the first attempt |

Version push, job by job: `static`, `static-windows`, `security`, `visual-scope`, `visual`,
`visual-2`, `viewer-graph`, `release-check`, `integration (1)`, `integration (2)`,
`acceptance (trust-security)`, `stress (1)`, `stress (2)`, `report`, `checks`, `tag-release`,
`release`, `pages / build-site`, `pages / deploy-pages` succeeded; `perf-547`, `toc-loop` and
`gallery` were skipped. No job was re-run.

## Channels

- VS Code Marketplace: publish step green at 16:33:41; HTTP 200 for 1.15.0 at the first check,
  16:35:56 (about 2 minutes).
- Open VSX: publish step green at 16:33:54; 404 at 16:35:56 and once a minute after, HTTP 200 at
  16:43:09 (about 9 minutes). No recovery dispatch.
- Pages: https://gsemet.github.io/markdown-okf-schema-studio/ deployed from `a6e80842` at 16:35:14,
  HTTP 200.

## Issues closed by this release

- https://github.com/gsemet/markdown-okf-schema-studio/issues/604 (comment threads in the Markdown
  file), closed by pull request 606.

Proposed comment, **not posted** (the owner approves it first):

> Released in https://github.com/gsemet/markdown-okf-schema-studio/releases/tag/v1.15.0

The open review reply on issue 604 stays unposted.

## Left to the owner

- The announcement thread: `docs/releases-notes/2026-12-04-v1.15.0/tweet.md`, not posted.
- The issue comment above.

## Clip

None in this release (02-answers A10): step 7 of the release guideline does not apply. Pull request
607 and its clip are not part of 1.15.0.
