# Answers

Short name: `sec-scan-ci`

Source: issue https://github.com/gsemet/markdown-okf-schema-studio/issues/556; scan read in [intake/hol-scan.md](intake/hol-scan.md).

## Series 1 (2026-12-01)

1. sec-scan-ci-Q1, scope: "A. Corriger + job CI". Fix the scan's findings (SECURITY.md, Dependabot, .codexignore, plugin.json interface fields, the two false positives renamed so the scanner no longer flags them) and add the CI job.
2. sec-scan-ci-Q2, tools: "A. Outils génériques". gitleaks, semgrep, a manifest validation script, Dependabot; HOL's own scanner added only if it runs as an offline CLI (checked first).
3. sec-scan-ci-Q3, blocking: "A. Bloque sur high/critical". The job fails on high or critical, reports the rest (same rule as `just audit`).
4. sec-scan-ci-Q4, agentic review: "A. Demande chantier". A separate request in chantier (the Verifier runs a security skill); out of this CR.

Destination: running batch batch-11.

## Series 2 (2026-12-01)

5. sec-scan-ci-Q5, reporting: "A. GitHub private report". SECURITY.md points to GitHub private vulnerability reporting; the owner turns it on in the repository settings (owner action in the PR body).
6. sec-scan-ci-Q6, manifest URLs: "A. LICENSE + SECURITY.md". terms → LICENSE on GitHub; privacy → a "Privacy" section of SECURITY.md saying the extension and the skill collect and send no data.
7. sec-scan-ci-Q7, secret scanner: "B. detect-secrets (PyPI)". detect-secrets from PyPI, pinned by uv.lock, replaces gitleaks (constitution section 5 holds; departs from Q2's named tool by the owner's choice).

## Series 3 (2026-12-01)

8. sec-scan-ci-Q8, plugin-scanner: "A. Allowance list". plugin-scanner 3.61.0 runs in the job; the summary script judges its findings against a committed allowance list (file, rule, reason). The vegaPreview comment and the two PRIVATE-KEY-MATERIAL constants are reworded; the deliberate files (esbuild.mjs `new Function`, the test lines using `eval`) are allowed. A high or critical finding not on the list fails the build.

Issue comment on #556: approved by the owner (2026-12-01), with the plugin-scanner line adjusted to Q8.
