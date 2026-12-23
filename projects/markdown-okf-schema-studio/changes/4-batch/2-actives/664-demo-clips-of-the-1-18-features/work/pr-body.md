## Summary

The review comments page did not show the comment features of 1.18.0 at work, and its one clip still said that threads are stored in a `.comments.json` file, while they are now in the Markdown itself. This adds four short recorded clips next to the text that explains them, and removes the old one.

## Deliverables

Four clips in `docs/user/review-comments.md`, each a real recording of the extension built from this branch:

| Clip | What it shows | Length |
|---|---|---|
| `discussions-in-markdown` | comment, reply and resolve with the Markdown text beside the preview, then the public CFM specification | 19.5 s |
| `comment-edge-grips` | the two ends of a comment's passage dragged | 9 s |
| `comment-picture-frame` | a comment on part of a picture | 8 s |
| `comment-whole-code-block` | a thread on a whole code block | 10 s |

## Changes

- `docs/demo-video/clips/`: four new clip folders (storyboard, scenario, stage, MP4, WebM, GIF, poster, evidence); `comment-thread` deleted.
- `docs/user/review-comments.md`: the four GIFs, and one sentence on the thread of a whole code block.
- `test/site/siteClips.test.ts`: one test on that page.

## Impacts

Readers of the documentation see the new clips; on the documentation site each plays as a looping video, and the Videos page lists the new ones instead of the old one. No change to the extension.

## Blast radius

Documentation, media and one test; a plain `git revert` restores the previous page and clip.

Grade: 1

## Autonomous decisions

- The code block and the picture are two clips: together the trial take ran 15 s.
- The last beat of the discussions clip reaches the CFM specification through a link in the filmed document: opening the page in a tab beforehand showed the example author names.

## Known gaps

- Not filmed: the Studio canvas. It is a panel of the GitHub Copilot App, not a VS Code window.
- Not filmed: the Copilot question and answer thread. Copilot writes its reply in that same canvas.
- After **Thread** on a whole code block and save, the block is outlined but shows no badge until **Refresh**. The clip claims no badge; the older sentence of the page saying such a block shows its badge is unchanged.
- The clips were filmed on Windows only.

<details>
<summary>Details</summary>

## Human decisions

- The clips go in the documentation only, not in the README or the release notes.
- What cannot be filmed with the clip kit is reported, never imitated.
- The old `comment-thread` clip is deleted in this pull request.

## Test plan

- [x] New or changed tests (they fail on the previous code)
- [x] Requirements: no behaviour change
- [x] Changelog: no user-facing change
- [ ] Local gates: `just check` on the change before commit: pass
- [ ] Review
- [ ] CI green

</details>
