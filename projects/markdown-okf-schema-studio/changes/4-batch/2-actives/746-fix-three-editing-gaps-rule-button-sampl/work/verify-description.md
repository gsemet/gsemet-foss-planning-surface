# CR-746 description check, second pass (PR 901, posted body)

Result: VERIFIED
Head: 112aa57ab34f50ba6ab80053124a9bb243a9e91c

open: none

Read-only: no test run. Judged: D1, D2 and the five wordings of the first description check at this head.

## Posted text

- `gh pr view 901 --repo gsemet/markdown-okf-schema-studio --json ...`: `headRefOid` 112aa57ab34f50ba6ab80053124a9bb243a9e91c, equal to `git rev-parse HEAD` in the worktree; base `fa2bc1ad`; open, draft, MERGEABLE.
- The posted body (copy: `verifier/posted-body-2.md`) is the same text as `pr-body.md` and `scratch/pr-body.checked-2.md` (`diff`, CR and final blank lines ignored: SAME).
- `git diff --no-index scratch/pr-body.checked-1.md pr-body.md`: the only changes are those below (image move and hosted URLs, five wordings, the D2 line and bullet).

## D1: fixed

The four before/after screenshots (light, dark) with their captions are now under `## Impacts`, after its two sentences, and no longer under Deliverables. The four URLs are those of the first check; each answers `200 image/png`, and its `sha256sum` equals `verifier/evidence/c10-{before-fa2bc1a,after-112aa57}-rule-bar-{light,dark}.png`. No new or changed image, so the look of the first check stands.

## D2: fixed

- "Autonomous decisions" now says: "With the caret before the first character of a paragraph, the sample still goes above the paragraph, as before." (Q6 of `02-answers.md`).
- The "Insertion" bullet now says "with no selection and the caret past the first character of a paragraph", which matches `src/page/modules/editActionHelpers.ts:237`: `return at <= scan.lines[first]!.start + indent ? at : scan.lines[last]!.end;`.

## Wordings: all five applied

- Known gaps: "a math block, an HTML block" added.
- Summary: "A toolbar button or slash menu command".
- Changes: "Insert bar:".
- Changes: "four now expect the block after it, one with a selected word (...), and one now starts from a paragraph followed by a list".
- Test plan: "the tests of the new behaviour fail on the previous code".
