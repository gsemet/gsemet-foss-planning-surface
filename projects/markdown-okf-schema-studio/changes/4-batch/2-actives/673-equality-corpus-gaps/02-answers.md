# Answers

Short name: `equality-gaps`

- 2026-12-23, the owner: add the inbox items to the batch, except the one that depends on okf-schema.
- 2026-12-23, the owner, on a change request that touches only a corpus document: "Lancer leur job seul (Recommended)": with the job of its own that CR-669 (normal-cr-in-40-minutes-to-green-ci) gives the equality tests, only those tests run in addition; not the whole visual stage.
- Gap 1 (a corpus document with no editable paragraph passes): as written in the intake, it fails the test instead.

This change builds on CR-669 and waits for it.

Destination: running batch batch-16.
Spec critic: no (tests and CI scope only).
- 2026-12-23, Chief of Staff's own decision on the specification's two questions (test design): 1 = A (widen what counts as an editable paragraph); 2 = as recommended (hand the change back with the failing case; the product fix is its own change request).
