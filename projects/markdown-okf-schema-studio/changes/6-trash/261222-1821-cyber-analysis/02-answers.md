# Interview answers

Short name: `cyber-fix`

1. cyber-fix-Q1: **Scope by severity.** C, the HIGH finding only for now. The MEDIUM findings follow in their own CRs later; the LOW findings after them.
2. cyber-fix-Q2: **Split into CRs.** A, four CRs by risk: (1) the HIGH finding and the file-access and URL bypasses (XSS, CSP, schema `$ref`, PlantUML, `javascript:`, `replace` dollar pattern); (2) the ReDoS of `src/core/render`; (3) the ReDoS and quadratic scans of `src/core/comments`, `chart*` and the rest of the core; (4) recursion and data expansion (nested SVG, billion laughs, cyclic YAML aliases). Read with Q1: this CR is the HIGH finding of (1); the other findings of (1) are the first of the filed MEDIUM CRs; (2), (3), (4) are filed as three more MEDIUM CRs; the 27 LOW findings are filed as one P3 item.
3. cyber-fix-Q3: **A fix that needs a compromise.** A, the spec-writer classes it "not without compromise" with the reason (performance cost, complexity, behaviour change) and the Chief of Staff files an individual CR in the inbox for the user to grill one by one.
Spec critic: yes (a security fix, a shared sanitizer; the user may flip it).
4. cyber-fix-Q4: **Priority and destination.** The user: "Met en P2 et note les liens vers les CR ouvertes". This CR goes to P2, not specified yet; the links to the opened CRs are in 01-intent.md. Destination: back to the backlog (P2).
