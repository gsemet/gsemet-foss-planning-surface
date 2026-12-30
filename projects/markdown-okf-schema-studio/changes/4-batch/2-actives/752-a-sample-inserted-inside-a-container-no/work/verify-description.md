# CR-752 PR description check: VERIFIED (three Known gaps items)

Head: b350ed5ebe668d4255a76c47fb36a20daf68ba43

open: none for the description. C10 (CI green) stays UNVERIFIED in `verify.md`: checks pending.

Scope: the three Known gaps items failed by the second pass (`verify.md`, "FAILED: PR description"). The rest of the description is carried from that pass (b350ed5, same head).

## The posted text (b350ed5)

`gh pr view 912 --json headRefOid,isDraft,state`: head b350ed5ebe668d4255a76c47fb36a20daf68ba43, draft, open; the worktree's `git rev-parse HEAD` is the same, status clean.

`gh pr view 912 --json body -q .body` saved as `scratch/pr-body.posted-b350ed5.md`; `grep -Fxn -f scratch/replacements.txt` (the three `Replacement:` texts of `verify.md`) matches three whole lines, 68, 69 and 70. `diff` with `pr-body.md`: one trailing empty line only.

- Line 68, the `(x y)=` gap: posted as asked, now names the definition case. Proof: `verifier/evidence/gaps-b350ed5.txt` ("gap 1", definition list), `alert-b350ed5.txt`.
- Line 69, the table gap: posted as asked, one column and two columns told apart. Proof: `verifier/evidence/gap2-b350ed5.txt`.
- Line 70, the footnote gap: posted as asked, says the footnote is no longer shown. Proof: `verifier/evidence/footnote-gone-b350ed5.txt`.

## CI at b350ed5

`gh pr checks 912`: static, static-unit, static-windows, static-windows-unit, security, visual-scope, viewer-graph, embed `pending`; the real VS Code jobs `skipping`. No check is red. The posted "CI green" box is unchecked, which is true.
