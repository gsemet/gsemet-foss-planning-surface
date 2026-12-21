# Answers (Chief of Staff, 2026-12-21)

The owner asked to run this CR tonight. Its questions are routine, so the Chief of Staff answered them.

- Q1 Static CI jobs: skip `check-secrets` there with `STUDIO_STEPS_SKIP`. The `security` job already runs detect-secrets on every PR, and CI stays as it is.
- Q2 Files: also scan untracked files that git does not ignore (`git ls-files --others --exclude-standard`). A new test file must be caught before its first commit.
- Q3 Existing allowances: in this CR, rewrite the 10 digest entries of the five test files to the run-time form, and remove them and the stale `commentStyles.test.ts` entry from `.secrets.baseline`.
- Q4 Path strings: "Fake secrets in tests" covers the Base64 path-string case of CR-642 (`test/site/siteLayout.browser.test.ts`) too, with the same run-time building.
