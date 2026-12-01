# HOL scan, read 2026-12-01

Source: https://hol.org/registry/plugins/gsemet%2Fmarkdown-okf-schema-studio#trust

- HOL Trust Score 35/100; Plugin Security 69/100, "Caution"; codex-plugin-scanner 3.24.2 grade D.
- `cisco-skill-scanner` failed; `cisco-mcp-scanner` skipped.
- "Continuous scanner CI not detected": -10 % on the trust score.
- Published advisories: none (checked 2026-11-03).

| Severity | ID | Named | Check in the repo (main 011f0f5e) |
|---|---|---|---|
| high | HARDCODED_SECRET (x2) | `.agents/skills/markdown-studio-exploratory-qa/scripts/vscode-ui.test.mjs` | Line 55: `const ownerToken = "owner-token";`, a test fixture, not a credential |
| high | DANGEROUS_DYNAMIC_EXECUTION (x2) | `.agents/skills/markdown-studio-exploratory-qa-claude/scripts/qa.mjs` | Line 191: Playwright `page.$$eval(...)`, not `eval()` |
| low | SECURITY_MD_MISSING | — | No `SECURITY.md` |
| low | DEPENDABOT_MISSING | `.github/dependabot.yml` | Missing |
| info | PLUGIN_JSON_INTERFACE_* (10) | `plugin.json` interface: shortDescription, longDescription, category, capabilities, asset URLs | To check |
| info | CODEXIGNORE_MISSING | `.codexignore` | Missing |

Category scores: Security (Claude) 6/16, Security (Codex) 6/16, Operational Security 3/6 (x2), Code Quality 5/10 (x2), Manifest Validation 25/31, Best Practices 9/12; Claude Plugin, Marketplace, Skill Security full.

Already in CI: `just audit` (npm audit, production, high and above) and `just security` (security tests) in the `static` job.
