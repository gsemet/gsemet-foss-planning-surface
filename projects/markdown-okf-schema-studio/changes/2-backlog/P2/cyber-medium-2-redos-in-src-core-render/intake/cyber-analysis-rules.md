# Cybersecurity analysis: the HIGH finding

Source: the owner's request (01-request.md) and the scanner report (report.md, 53 findings: 1 HIGH, 25 MEDIUM, 27 LOW). Fix what is fixable without compromising performance, maintenance or complexity, transparently for the user, with no new vulnerability and no behaviour change; a fix that needs a choice goes to its own CR with the reason.
This CR covers the HIGH finding only (`c7a4533f`, CSP bypass and stored XSS by an attribute `>` breakout in `injectContentSecurityPolicy`, `src/core/security/html-sanitizer.ts`). The MEDIUM and LOW findings are filed as separate CRs (see answers).

## Linked CRs (filed 2026-12-09, from the owner's grill)

The user's decision: this CR goes to P2 and links the other CRs opened from the report.
- `cyber-medium-1-file-access-and-url-bypas` (P2): file-access and URL bypasses (PlantUML, schema `$ref`, `javascript:` export, `replace` dollar pattern).
- `cyber-medium-2-redos-in-src-core-render` (P2): ReDoS in `src/core/render`.
- `cyber-medium-3-redos-and-quadratic-scans` (P2): ReDoS and quadratic scans in comments, charts and the core.
- `cyber-medium-4-recursion-and-data-expans` (P2): recursion and data expansion.
- `cyber-low-redos-in-src-page` (P3): the 27 LOW findings.

- `cyber-high-csp-bypass-and-stored-xss-in-` (P1): the HIGH finding c7a4533f (filed 2026-12-09; the report has no critical finding).

- 2026-12-09: the owner agreed to treat the MEDIUM findings of groups 1 and 4 as P1 CRs (`cyber-medium-1`, `cyber-medium-4`); ReDoS (`cyber-medium-2`, `cyber-medium-3`) only finding by finding. Leftover risk noted: the policy `script-src` allows the webview source (see `cyber-medium-1`).
