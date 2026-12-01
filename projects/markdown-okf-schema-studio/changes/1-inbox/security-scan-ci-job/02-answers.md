# Answers

Short name: `sec-scan-ci`

Source: issue https://github.com/gsemet/markdown-okf-schema-studio/issues/556; scan read in [intake/hol-scan.md](intake/hol-scan.md).

## Series 1 (2026-12-01)

1. sec-scan-ci-Q1, scope: "A. Corriger + job CI". Fix the scan's findings (SECURITY.md, Dependabot, .codexignore, plugin.json interface fields, the two false positives renamed so the scanner no longer flags them) and add the CI job.
2. sec-scan-ci-Q2, tools: "A. Outils génériques". gitleaks, semgrep, a manifest validation script, Dependabot; HOL's own scanner added only if it runs as an offline CLI (checked first).
3. sec-scan-ci-Q3, blocking: "A. Bloque sur high/critical". The job fails on high or critical, reports the rest (same rule as `just audit`).
4. sec-scan-ci-Q4, agentic review: "A. Demande chantier". A separate request in chantier (the Verifier runs a security skill); out of this CR.

Destination: running batch batch-11.
