# Before and after, CR-747

Before: base `27cd6f626c59abdf3e01f7a5a0ffd6a9869b0dc5` (`27cd6f6`). After: head `802e38f3948b157cc5ce66ea6d2553a01c853d85` (`802e38f`).
The change is command output only: no screenshot.

No detached worktree was made: the base runner and its reporters are read with `git show origin/main:scripts/...` into a scratch folder.

| Pair | Shows | File | Reproduce |
| --- | --- | --- | --- |
| Runner on 16 pattern cases, head, base and plain `node --test` | the base passes an empty glob (`tests 0`, exit 0); the head refuses it | `runner-head-base-node.txt` | `node work/verifier/probe.mjs <worktree> work/scratch/verifier` |
| New test on the base runner and on the head runner | 3 of 4 fail on the base, 4 of 4 pass on the head | `new-test-base.txt`, `new-test-head.txt` | `node --test out/test/build/testSuitePatterns.test.js`, and its copy in the scratch base |
| CI JUnit reports, base push run 52498585349 and PR run 52522323852 | unit +4, security, clip-kit and Sphinx unchanged, contract report gone | `ci-junit-base-head.txt` | `gh run download <run> -n <artifact>`, then `node work/verifier/junit.mjs <folder>` |
