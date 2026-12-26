# CR-690: before and after

Before: base `23e0aba` (a `git archive` copy, removed after use). After: head `6af9f9f`.
No screenshot: a release workflow, its publish tools and documents; nothing to see.

| Pair | Before (23e0aba) | After (6af9f9f) | Reproduce |
| --- | --- | --- | --- |
| Release tests | the base's three release test files: 142 passed (`c2-base-control.log`); the head's four on the base tree: 34 failed, 126 passed (`c2-new-tests-on-base.log`) | `just release-tests`: 1016 passed (`c2-release-tests-head.log`) | `git archive 23e0aba0` into an empty folder, `git archive 6af9f9f8 test/build` over it, pytest on the four files |
| actionlint 1.7.12 on `release.yml` | nothing, exit 0 | nothing, exit 0 (`c3-actionlint.log`) | `git show <sha>:.github/workflows/release.yml \| actionlint -` |
| Root lock | 906 entries | 853 entries: 53 removed, 0 added, 0 version changed | compare `packages` of `package-lock.json` at both SHAs |
