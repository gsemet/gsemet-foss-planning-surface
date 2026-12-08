# Verification CR-548

Head: d8bfc4250a90693856686814485012d6c29ddb24

Base: origin/main = merge-base = 36f5a11c870107eb5c8e2da230668005e7d49cdb (git merge-base HEAD origin/main).

1. ci.yml block (judged at d8bfc42). `git diff origin/main -- .github/workflows/ci.yml` is only +7 lines: the comment and
   `concurrency: group: ci-${{ github.event_name == 'pull_request' && format('pr-{0}', github.event.pull_request.number) || format('run-{0}', github.run_id) }}` /
   `cancel-in-progress: ${{ github.event_name == 'pull_request' }}`, between `permissions:` and `jobs:`: exactly spec section 1.
   Base's visual-3/visual-4 jobs untouched (diff has no other hunk; grep shows visual-2 comment "side by side with visual, visual-3 and visual-4").
   `grep -n concurrency .github/workflows/*.yml`: only ci.yml:63 and release.yml:25. `git diff origin/main` on pages.yml and release.yml: empty (0 lines); release.yml keeps `release-${{...}}`, `cancel-in-progress: false`. No job-level concurrency (the test below also asserts it).
2. Tests (d8bfc42): `uv run --no-sync --group release pytest test/build/test_ci_concurrency.py test/build/test_workflows.py` -> `132 passed in 8.85s`.
   Event table by hand (python one-liner): pull_request 42 -> ci-pr-42 cancel True; PR 43 -> ci-pr-43 True; push run 100 -> ci-run-100 False; push run 101 -> ci-run-101 False; workflow_dispatch run 200 -> ci-run-200 False; re-run of run 100 keeps run id -> ci-run-100: matches S13 table.
   Fail against base: scratch copy outside the worktree (base ci.yml from `git show origin/main:.github/workflows/ci.yml`, 1048 lines, no concurrency; pages/release/test copied): `8 failed, 2 passed` (group asserts `None` vs ci-pr-42 etc.). Worktree untouched (git status clean).
3. CORE-076 (d8bfc42): diff shows S13 in scenarios list, the table (7 rows incl. known-limit row), the normative sentence appended, the known-limit note under the table, test_ci_concurrency.py in tested_in_files, a Method sentence for S13. Main's content intact: normative text still names `visual`, `visual-2`, `visual-3`, `visual-4`; S12 table rows with visual-4; S12 Method sentence ("four jobs") kept.
   `okfreq validate --check-links`: exit 0, no E lines, 41 W lines, none mentions CORE-076 (existing warnings on other files, e.g. PALETTE-264).
   log.md: main's entry (visual-four-parts, 2026-12-06 block with Code/Tests lines) intact above ours; ours is a dated-block entry "A new push to a pull request cancels its older CI run", Reason/Added/Verified, consistent with S13 and the test file name. `git diff origin/main | grep '^+' | grep -iE 'CR-[0-9]+|batch'` -> nothing: no internal id.
4. Guideline: ci.guidelines.md +4 lines inside rule 13's first paragraph (cancel rule, group per run, known limit). how-we-test.md: one sentence appended to the "Every pull request" bullet, table/diagram unchanged. justfile: test_ci_concurrency.py added to release-tests (1 line).
5. UNVERIFIED: the real cancellation on GitHub (no push occurred while a run was in progress); not faked. CI at this head: run 47684900769 green per the brief (not re-fetched by me).
6. PR description: work/pr-body.md not posted yet; not judged here beyond the brief's note.

VERIFIED
