# CR-689 description pass, short (PR 821, posted text)

Result: VERIFIED
Head: a37865b3ed453504ada30493f2d858da84d51c4d
Failed: none. D3, failed by the last pass, is verified; the four Wording lines are applied.
open: none
Wording: none.

---

`<work>` is the CR's `work/` folder. Only the failed item and the change since `<work>/scratch/pr-body.checked-1.md` were judged, at a37865b. No test or check was run. No image in the body, none captured. No background task started.

## D1 Renders: VERIFIED

`gh api repos/gsemet/markdown-okf-schema-studio/pulls/821 -H "Accept: application/vnd.github.html+json" --jq .body_html`: eight `h2` sections (one retitled), the 4-row table, lists, 7 checked task items, no image, no broken markup. `gh pr view 821 --json body` against `<work>/pr-body.md`: the only difference is a trailing blank line. `gh pr view`: head a37865b3, draft, `CLEAN`.

## D2 Matches the diff: VERIFIED

carried from a37865b: same head, so the diff is the one the last pass judged.

## D3 Stated facts and checked boxes: VERIFIED

- "After the rebase to `a37865b`, only `just requirements-update` ran locally (no change)": `chantier log CR-689`, Driver's note of 08:21:40Z: `after the rebase, at a37865b: just requirements-update: pass (0 indexes updated, 0 requirement OKF projections updated; worktree clean)`. The sentence is unchanged. `verify.md` records no local `just check` at a37865b.
- CI green at a37865b: `gh pr checks 821`: checks, embed, security, static, static-unit, static-windows, static-windows-unit, viewer-graph, visual-scope `pass`, the others `skipping`.
- The other facts and boxes: carried from a37865b: same head, text unchanged apart from the lines below.

## D4 Gaps, decisions, issue, Review box: VERIFIED

carried from a37865b: same gaps, decision text and Review box; only the decision section's title changed.

## Changed lines

`git diff --no-index <work>/scratch/pr-body.checked-1.md <work>/pr-body.md`: four changed lines, each the replacement asked and each in the rendered body; the D3 sentence is unchanged.

- Impacts, "anything other than an edit, a reply or the end of the review": matches the table of Deliverables, judged against `SKILL.md` by the last pass.
- Changes, "New tests read the shipped files and check the rule": `test/build/test_review_skill.py` and `writingSkill.test.ts`, as judged by the last pass.
- Title "A guideline conflict, settled by the maintainer": the one entry under it is that choice.
- Test plan, "the tests of the rule fail on the previous code; the two link-check tests pass on it too": `<work>/verifier/evidence/c1-python-base.log`: `test_skill_is_self_contained` and `test_the_link_check_refuses_a_link_that_leaves_the_folder` PASSED, the three rule tests FAILED (`3 failed, 2 passed`); `c1-ts-base.log`: `fail 1`.
