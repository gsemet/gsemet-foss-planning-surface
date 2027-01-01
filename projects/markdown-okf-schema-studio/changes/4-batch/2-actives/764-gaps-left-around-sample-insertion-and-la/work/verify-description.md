# CR-764 description check (PR 937)

Result: VERIFIED, with 1 wording note.
Head: 0c27cae6a393894d72d8c3556937043feb068d3d
open: none

## Checks (all at 0c27cae unless said; no suite run)

- Posted text: `gh pr view 937 --json title,body,headRefOid,isDraft` gives head 0c27cae, draft true. The body equals `work/pr-body.md` (diff: one trailing empty line). Title `fix(editor): keep labels, footnotes and fences intact on insertion`.
- Rendering: headings, one fenced sketch, one 3-column table, bullet and task lists; no fold, image or empty section.
- Diff: `git diff --stat 25884c7ae 0c27cae` (21 files). The delta is reflected: the Code block row, `blockEditActions.ts` and `codeBlockDirective.ts` under Changes, the Known gaps line on a quote or list item, the Test plan lines. The rest is as judged at 330db09.
- Proofs: claims C1 to C12 of `verify.md`; the Code block row and the quote or list item gap, `verifier/evidence/probe3-delta.txt`.
- Boxes: tests, `verifier/evidence/tests-base.log` and `probe3-delta.txt` (the previous code fails what the new Code block tests assert); requirements, the SwRS and marker diff and `work/coder/r4.md`; changelog, two lines in `CHANGELOG.md`; local gates, the `just check` note at 330db09 and `work/coder/r4.md` for the fix; review, the `log CR-764` notes "r4 approved at 330db09, committed as 0c27cae".
- Unchecked: "Verified against the specification" (this pass) and "CI green" (`gh pr checks 937`: 1 pass, 15 pending, 6 skipped).
- Gaps: no UNVERIFIED claim, capture or accepted failure in `verify.md`. No `STALE` mark. No `issue:` line. No internal reference.
- Images: none.

## Wording

Wording: Deliverables: "Code block, nothing selected, inside a backtick directive" -> "Code block and Code-block (MyST), nothing selected, inside a backtick directive"
