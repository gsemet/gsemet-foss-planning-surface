# Fix the edit-mode toggle that can take 14 to 32 s

Split out of edit-mode-and-diagrams-near-viewport (part C of make-every-edit-cost-follow-the-changed-) by the Chief of Staff on 2026-12-15, after its spec critic (correction 4).

Part C explains why turning edit mode off can take 14 to 32 s after several commits: it delivers the profile and a test that fails on the current code. This change request delivers the fix. It runs after part C and after the profile.