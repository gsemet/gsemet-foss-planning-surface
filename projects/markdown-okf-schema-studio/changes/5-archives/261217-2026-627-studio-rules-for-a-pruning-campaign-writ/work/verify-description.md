# Verify description CR-627
Result: VERIFIED
Head: 5b76e275f6fdb518610e17e1a823926ea44ae4fc
open: none

Judged on the body read with `gh pr view 737 --json body` at head 5b76e275 (`gh pr view` headRefOid = 5b76e275f6fdb518610e17e1a823926ea44ae4fc).

1. Deliverables and Changes match `git diff origin/main` at 5b76e275: CONTRIBUTING.md new section "Rules of a pruning campaign" (three tables: candidate, figures, commands), AGENTS.md one entry linking `#rules-of-a-pruning-campaign`. Every row of the body table (Candidate, Whole run, Stays, Merge, Figures, Commands) is in the diff; nothing delivered is unmentioned.
2. Decisions vs 02-answers.md: Q1 (CONTRIBUTING + one AGENTS line), Q2 (under 80 %: no fall; else at most 1 point, never under 80 % without agreement), Q3 (prudent rule, no redundant test removed) all present in Human decisions; the one Autonomous decision (sub-folder run counts as whole run) is in the diff text.
3. Known gaps (coverage not measurable, cross-folder mutants, `@tests_req` same SwRS not scenario) are stated in the section or are honest limits; no UNVERIFIED claim in verify.md.
4. Checked boxes cite a recorded SHA: `$CHANTIER log CR-627` has "before first push at 5b76e275: just check ...", "CI: gh pr checks 737 at 5b76e27 ...", verdict VERIFIED at 5b76e275, "r1 approved at 3cc4a4c8, committed as 54e94cba". Review box says approved at 54e94cb carried to 5b76e27 over a clean rebase: `git show 54e94cba | git patch-id --stable` and `git show 5b76e275 | git patch-id --stable` give the same id 37978796077e579ad48bec577ec77b60e9f2981b.
5. Internal references only in the last section, outside the fold; no `issue:` line in the CR files (grep of `*.md`: none); Blast radius has one grade, explained; no count of commits/files/lines; no image; no STALE mark.

Wording: none
