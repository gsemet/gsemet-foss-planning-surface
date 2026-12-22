# Prove or fix the escaping of MyST comments in the fast HTML writer

Owner's words (2026-12-19): note the two secondary points of the PR #706 analysis in P1 for the next batch.

Source: read-only analysis of the closed PR #706 (report: the Chief of Staff's pr706-analysis, 2026-12-19). Unverified suspicion, found by reading: the fast MyST to HTML writer on main (`src/core/render/fastMystToHtml.ts`, lines about 214-215) writes a MyST comment as `<!--` + value + `-->` without escaping the value. A comment value containing `-->` followed by HTML could let markup out of the comment. Whether the sanitizer (`src/core/security/html-sanitizer.ts`) stops it is not known.

Wanted: first an attack test (a comment whose value closes the comment and opens a script, an event handler, an iframe...) run through the full pipeline (the fast writer, the sanitizer, the webview's CSP). If the test shows no output escapes, keep the test as a regression test and say so. If something gets through, fix the writer so the comment value cannot close the comment, and report it as a security fix. Every behaviour change touches an SwRS (likely TRUST-104; check LIFE-069); the security scan stays.
