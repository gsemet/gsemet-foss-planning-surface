# CR-676 description check, PR 799

Result: NOT VERIFIED (one dropped decision; 2 wording notes).
Head: 11fe5be6a81bcaedbd7ea126f61e9a3a1c5dc7ae
Failed: D1 "Autonomous decisions": the accepted limit, a decision taken without the owner, is not listed.

## D1 NOT VERIFIED (11fe5be): a decision is dropped

- `02-answers.md`: "Writer questions (2026-12-24, Chief of Staff) 1. The limit (bars out of view after a short scroll) is accepted." `03-change-spec.md`, "Open questions": "Both answered by the Chief of Staff".
- Posted body, "Autonomous decisions": one bullet, on the changelog line and the commit type. "Known gaps" states the limit, not that it was accepted without the owner.
- Rule: `.agents/guidelines/pull-request.guidelines.md`, "A decision an agent took without the user is listed in the PR body under "Autonomous decisions"."
- Fix, add to "Autonomous decisions": "- The limit given first under Known gaps (bars out of view after a scroll of less than one viewport with edit mode on) is accepted and not fixed here."

## Checked and in order (11fe5be)

- Posted text: `gh pr view 799 --json title,body,headRefOid,baseRefName,isDraft` gives head 11fe5be, base main; `cmp` with `work/pr-body.md` differs only by the final newline.
- Rendering (read from the Markdown source): template sections present, one closed `ts` block, no image, no fold.
- Diff (`git diff origin/main...HEAD`): `editMode.ts`, the two test files, the two requirements and their log, all named under "Changes"; the code sketch matches the two added lines.
- Figures: the four pairs equal the medians of `evidence/c6-toggle-time.txt`; 8514 passed and 2 failed in `work/gates/check-11fe5be6.log`, 1 release test failed there; the three pass alone (`rerun-check-review-skill.log`, `rerun-check-unit.log`, `rerun-check-unit2.log`).
- Checked boxes: tests (verify.md C1, C3), requirements (diff, `work/gates/requirements-update.log`), Review (note "r1 approved at 2ad9205, committed as 11fe5be6"), Evidence (`verifier/evidence/before-after.md`), Verified (verdict at 11fe5be), CI (`gh pr checks 799`: every run check passes).
- No `UNVERIFIED` claim, no uncaptured pair, no `STALE` mark, no `issue:` line; no internal reference.

## Wording

Wording: Known gaps: "Some edit equality and rendering tests sometimes show a code span coloured differently from a fresh page. It happens on the base too, its cause is not established, and this change does not fix it." -> "Some edit equality tests sometimes show a code span coloured differently from a fresh page. It happens on the base too. Under load, one code block rendering test also got a code block without its colour. The cause is not established, and this change does not fix it."
Wording: Test plan: "`just ci-equality 4` and `just requirements-lint` passed before the commit." -> "`just ci-equality 4` and `just requirements-lint` passed on `2ad9205` with this change not yet committed."
