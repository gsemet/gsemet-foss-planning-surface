# Interview answers

Short name: `cyber-high`

Decisions taken from the owner's grill of `cyber-analysis` (cyber-fix-Q1 to Q4, in that folder): this CR is the HIGH finding only; the MEDIUM and LOW findings are separate CRs; a fix that needs a compromise goes to its own CR with the reason. The user (2026-12-09) asked for this CR to go into the running batch at once ("on va la mettre tout de suite"); no further behaviour question is open: the expected behaviour is "no behaviour change, no bypass".
1. cyber-high-Q1: **Destination.** The running batch batch-13, at once, on the user's word.
Destination: running batch batch-13.
Spec critic: yes (a security fix of a shared sanitizer; the user may flip it).

2. cyber-high-Q2: **The tree-path fix costs +135% and the vectors are unreachable (owner, 2026-12-09, ask A-6).** A: reduce the CR to a free guard rail: no change to `injectContentSecurityPolicy`, no tree path. Keep the end-to-end test (each vector replayed through the shipped pipeline, proving it cannot reach the page) and scenario S6 of SwRS-MDOKFSTUDIO-TRUST-012, the CHANGELOG line (a test-only change: say so), the log entry. Discard the uncommitted round 1 code that changes the sanitizer. If the end-to-end test shows a vector that does reach the page, stop and report.
