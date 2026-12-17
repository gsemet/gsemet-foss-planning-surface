# Fix the edit-mode toggle that can take 14 to 32 s

Priority: P1. Split out of `edit-mode-and-diagrams-near-viewport` (part C of `make-every-edit-cost-follow-the-changed-`) by the Chief of Staff on 2026-12-15. **It runs after part C and after the profile** that part C takes.

Intent: on a large document, a writer who turns edit mode off after several commits should not wait 14 to 32 s. Part C finds the cause and writes a test that fails on the current code. This change fixes that cause, and only that one.

If part C shows that the delay no longer happens, there is nothing to fix and this change request is closed with the figures.

formerly CR-636 of batch-15
