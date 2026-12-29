# CR-746 description check (PR 901, posted body)

Result: NOT VERIFIED
Head: 112aa57ab34f50ba6ab80053124a9bb243a9e91c

Failed: D1 Impacts has neither screenshots nor "No visual change" (see "D1")
Failed: D2 a recorded decision is dropped and one Changes bullet differs from the diff (see "D2")

Read-only: no test run. Wording: 5, at the end.

## Judged

- Posted body and title: `gh pr view 901 --repo gsemet/markdown-okf-schema-studio --json title,body,headRefOid,...`; copy in `verifier/posted-body.md`, same text as `pr-body.md` (`diff` with CR removed: SAME). `headRefOid` is 112aa57ab34f50ba6ab80053124a9bb243a9e91c, the worktree's HEAD; base `main`; draft; MERGEABLE.
- Diff: `git diff fa2bc1ad..112aa57a` (commits 0d8a873df, 112aa57ab).

## Failed

### D1: Impacts

Rule: `.agents/guidelines/pull-request.guidelines.md`, "PR body for an external reader": "Impacts holds the evidence of the change: the before/after the Verifier produced (screenshots...), or one line "No visual change" with the reason. [...] the Verifier fails a body whose Impacts has neither." `.github/PULL_REQUEST_TEMPLATE.md` says the same under `## Impacts`.

As posted, Impacts is two sentences ("A click just above a rule now opens the rule, whatever block is above it. Users no longer get a split paragraph from a sample button."). The change is visible and the four screenshots are under Deliverables only.

Fix: put the before/after pairs (light and dark) under `## Impacts`.

### D2: a dropped decision

`02-answers.md`: "Q1 to Q4 and Q6: the recommended answer (...; caret before the first character keeps inserting above)", decided by the Chief of Staff. "Autonomous decisions" lists Q1 to Q4, not Q6, and no other section says it.

The diff keeps that behaviour: `editActionHelpers.ts`, `sampleOffset` ends with `return at <= scan.lines[first]!.start + indent ? at : scan.lines[last]!.end;`; EDIT-094: "before its first character, on a blank line, [...] it goes at the caret"; `sampleInsertion.test.ts:128`. So the Changes bullet "with no selection, Collapsible, [...] insert after the paragraph" is false for a caret before the first character: the sample goes above the paragraph.

Fix, under "Autonomous decisions": "With the caret before the first character of a paragraph, the sample still goes above the paragraph, as before." In Changes, "Insertion: with no selection" -> "Insertion: with no selection and the caret past the first character of a paragraph".

## Holds

- Renders: GitHub markdown rendering of the posted body gives headings, images and the code block; no empty section, no STALE mark.
- Images: the four `user-attachments` URLs answer 200 `image/png` without sign-in; `sha256sum` equals `verifier/evidence/c10-{before-fa2bc1a,after-112aa57}-rule-bar-{light,dark}.png`. Captions match. Look, each opened: page content and floating toolbar only, no login name, home folder or path.
- Summary, Deliverables, sketch: `verify.md` C1, C2, C3, C5 (base posts delete or move; `one t|wo` before and after in `verifier/before-after.md`).
- Changes: the list of actions matches the callers of `insertBlockAt` and `insertBlockAfterSelection`; `insertRule` unchanged, `insertToc` on the caret's line; dead branch removed; `docs/user/charts.md` and requirements in the diff.
- Test plan: base failures in `verify.md` C1 and C5; `just requirements-update` in `coder/r1.md`; two CHANGELOG lines in the diff; `out/reports/check/unit.log`: pass 9582, fail 0, skipped 99, and the note "before first push at 112aa57: just check: pass"; Driver's note "move 5bf0c57..112aa57 (conflict) inspector approved at 112aa57"; every CI job that ran is SUCCESS at 112aa57, the real VS Code jobs SKIPPED.
- Known gaps: the `<br>` shape is the minor finding of `inspector-r3.json` and `inspector-r4.json`. No `UNVERIFIED` claim, no pair left uncaptured, no accepted failed claim.
- No `issue:` line, so no ticket. Human decisions match `02-answers.md`. Review box has its note.

## Wording

Wording: Known gaps: "Inside a list item, a quote, a code block, a definition list or a pipe table" -> "Inside a list item, a quote, a code block, a math block, an HTML block, a definition list or a pipe table" (EDIT-094; `sampleInsertion.test.ts:196`)
Wording: Summary: "A toolbar button that inserts a sample block" -> "A toolbar button or slash menu command that inserts a sample block"
Wording: Changes: "Toolbar: the bar in front of a rule" -> "Insert bar: the bar in front of a rule"
Wording: Changes: "Five existing test assertions expected the split paragraph and now expect the block after it, one of them with a selected word" -> "Five existing test assertions expected the split paragraph: four now expect the block after it, one with a selected word, and one now starts from a paragraph followed by a list"
Wording: Test plan: "New or changed tests (they fail on the previous code, checked before the review fixes)" -> "New or changed tests (the tests of the new behaviour fail on the previous code)"
