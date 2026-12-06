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

## Rulings of the Chief of Staff on CR-543's merged hand-back, 2026-12-04

CR-543's folder is now under the batch's done folder; its `work/handback-merged.md` says what is done
and left. Take `work/rounds-9-11.patch` there (applies on `origin/main` `f2fb635`); it is not
inspector-approved.

1. **Plain words in a later four-space paragraph of a footnote or definition list:** inline markers
   around exactly the selection wherever the Studio render is unchanged (text precedes the start
   marker). A plain Markdown reader showing the marker text in its code block is a known limit, as for
   backtick-fenced directives. A start at that paragraph's first character may widen: known limit.
2. **A one-token footnote definition followed only by a title:** no safe place, widens: known limit,
   as (a).
3. **(b), the `<img>` that is its own HTML block:** a safe place was found
   (`work/coder/r10-own-block-img.patch`). Finish and test it so the highlight is exact; keep it as a
   limit only if it proves unsafe, and say why.
4. No "awaiting a decision" passage ships. The literal-backslash limit is added to the user doc.
5. Performance: measure again at this change's head with CR-543's pass rule (O-100): edit off at most
   100 elements in the three setups; edit on, fewer elements than a one-word edit on the base and at
   most 1.30 times its time without the file write. Figures in the pull request body.
6. The commits use the project's `Assisted-by` trailer only.
7. The clip: all eight changes of CR-543's `work/clip-answer-1.md` are open.
8. `main`'s push run 47280337900 failed in `integration (1)` (`checkbox-toggle`, webview timeout);
   the Chief of Staff re-ran it. If it fails again, debug it in this change.

## Amendment: cut short (2026-12-04, the owner)

Scope is now: the image and URL fixes, whatever else is already no worse than `main` (`f2fb635`),
and the clip. Stop the sweep. Wherever a placement, a "Copy as Markdown" result or what a plain
Markdown reader shows is still worse than `main`, return to `main`'s behaviour there; no further
improvement is attempted. What stays unfixed is named in the PR body, in the user documentation
where a user meets it, and listed with source text in the hand-back and in `04-leftovers.md` of this
folder.

## Accepted exception (2026-12-04, the owner)

Ruling on A-43, given by the Chief of Staff in order O-127: the owner chose (a), "Merger telle
quelle".

- **Exception to "no regression against `main`":** a comment ending on an own-line `<img>` that
  closes a directive or a GitHub alert can add 14px of preview space where an HTML comment or a `$$`
  block is directly above it, a definition over two lines is directly above or after it, or an
  `{index}` directive is directly after it. `main` adds none. This is accepted and ships.
- **Wrong wording, accepted in this pull request:** the user documentation, the writing skill and
  `SwRS-MDOKFSTUDIO-REVIEW-226` say such a passage takes the whole block; in these forms it does
  not. It is corrected later.
- No further round and no head move: the head stays `76bebdc4c5b70b842bd6a97f63ef2527152fa0b6`.
- Follow-up for both: `1-inbox/own-line-img-closing-a-directive-adds-pr`.
- The rest of this specification and its amendment stand.
