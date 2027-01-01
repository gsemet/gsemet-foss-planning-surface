# CR-764 description check (PR 937)

Result: VERIFIED, with 2 wording notes.
Head: 330db0976f25390240eb99ef0674f2caeabb460c
open: none

## Checks (all at 330db09; no test run)

- Posted text: `gh pr view 937 --json title,body,headRefOid,isDraft,url` gives head 330db09, draft true, the body of `work/pr-body.md`. Title `fix(editor): keep labels, footnotes and fences intact on insertion`.
- Rendering: headings, one fenced sketch, one 3-column table, bullet and task lists; no fold, image or empty section.
- Diff: `git diff --stat origin/main...HEAD` (16 files) and the diff of `src`, `test`, `requirements` read. Every table row, the four files under Changes, the five Impacts bullets and the three Human decisions match the code, the tests and `03-change-spec.md` (owner decisions 1 to 3).
- Proofs: claims C1 to C12 of `verify.md`. Fence sketch: the `admonition tip` case of `sampleInsertion.test.ts`. The `: text` known gap: `definitionIndent` in `tableEditActions.ts` takes any `:` or `~` line and looks for no term.
- Boxes: tests, `work/verifier/evidence/tests-base.log` (51 tests, 14 fail); requirements, the SwRS and marker diff, `work/coder/r3.md`, `requirements-lint passed` in `work/gates/check.log`; changelog, two lines in `CHANGELOG.md`; local gates and review, the notes of `log CR-764` at 330db09 and `work/gates/security.log` (225 pass); specification, `verdict result=VERIFIED head=330db09` in the log.
- CI green unchecked: `gh pr checks 937` still shows visual, equality, viewer-graph and static-windows-unit pending; none failed.
- Gaps: no UNVERIFIED claim, capture or accepted failure in `verify.md`. No `STALE` mark. No `issue:` line in `01-intent.md`. No internal reference.
- Images: none.

## Wording

Wording: Known gaps: "" -> "The Code block button, with nothing selected inside a backtick directive such as `{note}`, still closes the directive, as before this change."
Wording: Test plan: "New or changed tests (they fail on the previous code)" -> "New or changed tests (14 fail on the previous code; the one for a table indented in a definition guards behaviour that already worked)"

The first: `work/verifier/evidence/probe-head.txt` line 88, `directive broken by: codeFence`. The second: `tests-base.log` shows that new test passing on the base.
