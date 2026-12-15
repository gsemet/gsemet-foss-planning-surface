# Test guideline: canaries that the security scans accept

From the batch-14 retro (2026-12-13): the project has no test guideline for canaries that the security scans (detect-secrets, semgrep, gitleaks) accept.

Proposed change: add a section to the project's test guideline that says how a test writes a fake secret or a canary string so that the committed files pass the security scan without an allow-list entry, with one example.
