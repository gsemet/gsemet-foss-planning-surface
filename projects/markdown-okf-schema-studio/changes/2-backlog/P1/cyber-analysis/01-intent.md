# Cybersecurity analysis: the HIGH finding

Source: the owner's request (01-request.md) and the scanner report (report.md, 53 findings: 1 HIGH, 25 MEDIUM, 27 LOW). Fix what is fixable without compromising performance, maintenance or complexity, transparently for the user, with no new vulnerability and no behaviour change; a fix that needs a choice goes to its own CR with the reason.
This CR covers the HIGH finding only (`c7a4533f`, CSP bypass and stored XSS by an attribute `>` breakout in `injectContentSecurityPolicy`, `src/core/security/html-sanitizer.ts`). The MEDIUM and LOW findings are filed as separate CRs (see answers).
