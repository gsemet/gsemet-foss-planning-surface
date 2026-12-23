# CR-664 description pass (PR 785), second short pass

Result: VERIFIED
Head: 2d02aea9b25f0fc3bf2254af84a4008060b26c03
open: none
Wording: none

Judged: the one failed claim, the three Wording lines and everything else that changed since
`scratch/pr-body.checked-1.md`. The rest is carried.

## Privacy look (judged at 2d02aea9)

As posted: "Done by the AI agent that filmed them on the final takes (`99fb2d8`), and by an independent AI
reviewer on the pushed files (`2d02aea`)." The claim of an unrecorded first reviewer is gone.

- Filming agent, final takes: `work/coder/r2.md`, "Privacy look (Coder, at 99fb2d83, final takes)".
- Independent AI reviewer, pushed files: `work/verify.md`, section 5 (SHA 2d02aea9).

## Wording lines of the first pass (judged at 2d02aea9)

All three applied. `git diff --no-index scratch/pr-body.checked-1.md pr-body.md` shows these and the privacy
sentence, nothing else.

- "public specification of the comment syntax (CFM, Collaborative Flavored Markdown)", paragraph and alt
  text; the expansion is the title of `docs/cfm/0.1/index.md`.
- "a trial recording of both in one ran 15 s".
- "What the repository's clip recording tool cannot film is reported, never imitated."

## Posted and rendered (judged at 2d02aea9)

- `gh pr view 785 --json body` equals `work/pr-body.md` but for a last blank line
  (`verifier/evidence/pr-body.posted.md`); head 2d02aea9b25f0fc3bf2254af84a4008060b26c03, draft.
- `gh api repos/gsemet/markdown-okf-schema-studio/pulls/785` (`body_html`): the headings in order, four
  images at the same pinned URLs with their alt text, the Details summary, the changed sentences as text.
- `gh pr checks 785`: checks, embed, security, static, static-windows, viewer-graph, visual-scope pass; the
  others skipped.

## Carried

carried from 2d02aea9: same head, text unchanged since the first pass: links, the diff against the claims, the
summary, figures, decisions, gaps, test plan and boxes, and the images (none new or changed, none opened).
