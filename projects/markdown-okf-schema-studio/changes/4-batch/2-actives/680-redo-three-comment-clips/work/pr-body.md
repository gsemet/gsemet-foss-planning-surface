## Summary

Three clips of the review comments page did not tell their whole story: the picture comment never showed what is written in the file, the edge grips started from an existing comment, and the discussion had no request leading to a change. All three are filmed again, under the same names and at the same places.

## Deliverables

| Clip | What it now shows |
| --- | --- |
| `comment-picture-frame` (13 s) | A frame on a dashboard picture, then the Markdown file: the `<frame>` numbers are pixels of the picture itself |
| `comment-edge-grips` (15.5 s) | A plain sentence is commented, then both edges of the comment are moved with the grips |
| `discussions-in-markdown` (23 s) | A reader comments, a scripted agent replies, the reader asks for a change and a picture, both appear, the reader resolves the thread |

GIFS_PENDING

## Changes

- For each of the three clips in `docs/demo-video/clips/`: storyboard, scenario, stage files, the video outputs and their evidence pictures. Stage files no longer used are removed.
- `docs/user/review-comments.md`: the three alt texts.

## Impacts

Readers of the review comments page see the new clips. No change to the extension. The videos were filmed on Windows only.

## Blast radius

- **1**: local and isolated; a plain `git revert` restores the previous behaviour.

Grade: 1, documentation files only.

## Autonomous decisions

- The stored frame numbers have decimals (for example `y="234"` or `x="213.99"`); the clip shows them as Studio writes them.
- At the end of the discussion clip the reopened comment box covers part of the new picture, which is in full view for about 4 s before that.
- The agent in the discussion clip is scripted: the scenario writes the file. Nothing on screen says a model ran.

## Known gaps

- In the picture clip, the caption covers the Save and Cancel buttons, so the click on Save is not seen; the frame then stays and the thread appears.

## Test plan

- [ ] New or changed tests: none; the existing site test of the clips on this page passes unchanged
- [ ] Requirements: no behaviour change
- [ ] Changelog: no user-facing change in the extension
- [ ] Local gates: `just check`, and `just clip <clip> check` for the three clips
- [ ] Review
- [ ] CI green

🤖 Generated with [Claude Code](https://claude.com/claude-code)
