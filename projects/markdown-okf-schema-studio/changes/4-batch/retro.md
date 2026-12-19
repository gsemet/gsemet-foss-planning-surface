
## 2026-12-19: CR-612 … CR-650 (batch-15)

- [project] Pinned hex digests in tests turn the security job (detect-secrets) red after the PR is pushed (CR-614, CR-638, CR-629, CR-642), and `just check` runs no detect-secrets step: add the step to `just check` and name digests next to the canaries in "Fake secrets in tests" of CONTRIBUTING.md, so a Driver never proposes the forbidden baseline allowance.
(critic: kept 1, dropped 10)
