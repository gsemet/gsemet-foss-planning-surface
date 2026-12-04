# Change specification: comments on images and links, and the comment thread feature clip

The behaviour contract is CR-543's specification, with its Amendment 1 and the Chief of Staff's
rulings at its end: `C:/Users/gaeta/Projets/gsemet-foss-planning-surface/projects/markdown-okf-schema-studio/changes/4-batch/2-actives/543-comment-threads-in-file/03-change-spec.md`. The accepted limits and the open point are in
`02-answers.md` here.

## Where the work starts

- Base: `origin/main` (`f2fb635` or later), which holds pull request 606 up to `82e1868`.
- CR-543's rounds 9 to 11 are uncommitted in its worktree
  `C:/Users/gaeta/Projets/markdown-okf-schema-studio.worktrees/batch-11-CR-543` (on `82e1868`,
  26 modified files). Bring that diff onto this change's branch. Leave that worktree as it is.
- CR-543's last hand-back and `work/coder/r9.md` to `r11` say what is done and what is left.
- The clip's storyboard, scenario, stage and first trial take are in `C:/Users/gaeta/Projets/gsemet-foss-planning-surface/projects/markdown-okf-schema-studio/changes/4-batch/2-actives/543-comment-threads-in-file/work/clip/`.

## What this change delivers

1. A comment on a selection that ends in an image's alt text or an automatic link puts its marker
   just outside that construct, and the highlight covers it: no widening to the block, table or list,
   outside the accepted limits. Requirements, tests, user doc and writing skill follow.
2. The open point of the last Inspector findings of rounds 9 to 11, none left open.
3. The feature clip `comment-thread-in-file`, per
   `docs/demo-video/guidelines/feature-clip-process.guidelines.md` and CR-543's
   `work/clip-answer-1.md`: second trial take, approval, real take with a VSIX built from this
   change's head, the clip in `docs/demo-video/clips/comment-thread-in-file/` and in the pull request
   body. The agent in the clip is scripted and both the clip's file and the body say so.

## Pull request

References issue 604 without closing keyword. Body: what is fixed, the accepted limits with their
source text, the clip. A CHANGELOG line as the project asks. No Copilot footer or trailer.

## Proof

Tests for each fixed form (written source, unchanged render, highlighted text); `just preflight`
passes at the head; CI green, a heavy run included; the Verifier at the pushed head; the clip kit's
check passes and no picture shows a user name, home folder or path.
