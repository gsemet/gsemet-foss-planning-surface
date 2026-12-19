# Verify CR-627
Result: VERIFIED
Head: 5b76e275f6fdb518610e17e1a823926ea44ae4fc
open: none

Claims (all judged at 5b76e275):
1. Section "Rules of a pruning campaign" at CONTRIBUTING.md:634, after "Mutation testing of src/core", before "Preview performance probe"; holds Q1 (CONTRIBUTING + AGENTS line), Q2 (both rows), Q3 prudent rule (redundant never; merge keeps every assertion), intent rows (regression/boundary, @tests_req, commands). Proof: `git diff origin/main...HEAD`.
2. Report titles quoted ("Tests that kill nothing", "Redundant tests", "Tests not judged", "Score per sub-folder of src/core", column "score") match scripts/mutation/report-render.mjs; `just --list` shows mutation-core, check-markers, requirements-update, check.
3. AGENTS.md entry follows the fake-secrets entry; anchor #rules-of-a-pruning-campaign matches heading.
4. `uv run --no-sync pytest test/build/test_guideline_isolation.py -q`: 9 passed.
5. `git diff --stat origin/main...HEAD`: AGENTS.md (+2), CONTRIBUTING.md (+51) only.
6. PR body on the forge equals work/pr-body.md (diff: trailing newline only); matches diff and answers (Q3 rule); internal refs only in "Internal references"; Review box unchecked. PR is draft. CI green per notes (not rerun).
