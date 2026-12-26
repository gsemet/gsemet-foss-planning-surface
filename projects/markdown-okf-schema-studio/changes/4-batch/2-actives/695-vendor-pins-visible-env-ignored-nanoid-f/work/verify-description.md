# CR-695 description pass 2 on PR 833: VERIFIED

Head: 66a494917dc167c2d1480695fba8b64b95a9795c
open: none
Judged: the body as posted on the forge (equal to `work/pr-body.md` but for the last newline).
Wording: none left; the line of pass 1 is applied.

## Claims

All at 66a494917dc167c2d1480695fba8b64b95a9795c. `gh api repos/gsemet/markdown-okf-schema-studio/pulls/833
-H "Accept: application/vnd.github.full+json"` (`scratch/pr-pass2.json`): head 66a4949, draft, open, `posted==pr-body True`;
`git rev-parse HEAD` in the worktree is the same SHA and `git status --porcelain` is empty.
`git diff --no-index scratch/pr-body.checked-1.md pr-body.md`: only unwrapped lines and the one reworded table row.

D1 PASS @66a4949, line breaks (failed in pass 1). The posted HTML (`scratch/body-pass2.html`) has 0 `<br>`, against 13 before.

D2 PASS @66a4949, the rest renders. Same HTML, read again since the whole source moved: 9 headings in order (Summary
to Internal references), 2 tables (the second still inside its list item), 19 list items, 8 checked task boxes,
5 advisory links, no `<img>`, no fold.

D3 PASS @66a4949, the reworded row matches the diff. `git diff f9f3f08 HEAD -- requirements test/security`:
DELIV-031 adds `**/.env` and `**/.env.*` to S3 and S4, and the new S5 lists the package files
(`test/security/builtPackage.test.ts`), as "extended for the two `.env` patterns and the packaging file listing" says.
The rest of the match with the diff is carried from 66a4949: the text is otherwise unchanged and the head has not moved.

D4 PASS @66a4949, carried from 66a4949: stated facts unchanged, proofs listed in pass 1. CI read again in this pass
(`gh pr checks 833`): every job that ran passes, the real VS Code jobs are skipped.

D5 PASS @66a4949, carried from 66a4949: checked boxes and their proofs unchanged; no `STALE` mark; head not moved.

D6 PASS @66a4949, carried from 66a4949: review box unchanged, approved pass recorded at this SHA.

D7 PASS @66a4949, carried from 66a4949: gaps and decisions unchanged.

D8 PASS @66a4949, look: the posted body carries no image (0 `<img>`).
