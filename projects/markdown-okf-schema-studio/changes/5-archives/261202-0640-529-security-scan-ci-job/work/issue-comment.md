Accepted. The plan:

- Fix what the HOL scan reports: add `SECURITY.md`, Dependabot updates and `.codexignore`, and add a Codex plugin manifest with its interface fields complete.
- `SECURITY.md` asks for reports through GitHub's private vulnerability reporting and has a short Privacy section: the extension and the skill collect and send no data. The manifest's privacy link points to that section, its terms link to `LICENSE`.
- The two high findings are false positives (a test fixture string and Playwright's `$$eval`); they are reworded so a static scanner no longer flags them, with the tests unchanged in effect.
- A CI scan with offline tools, pinned from PyPI by the lock file: detect-secrets for secrets, semgrep for dynamic execution, a manifest check, also runnable locally through `just`. HOL's own scanner (plugin-scanner) runs offline too; its findings are checked against a committed allowance list (file, rule and reason) for the few deliberate cases, such as tests that use `eval` on purpose.
- The job scans the files, not the git history, which GitHub secret scanning covers.
- The scan fails the build on a high or critical finding and reports the rest, like the existing `npm audit` check.

Left out: an agentic security review at the end of the development loop; it is tracked in the development tooling, not in this repository.

No date yet; the pull request will be linked here.
