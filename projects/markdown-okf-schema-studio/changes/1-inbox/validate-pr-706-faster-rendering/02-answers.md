# Answers

Short name: `pr-706`

Settled by the owner on 2026-12-15:
- The CR goes to batch-15 (paused, no CR yet) once specified.
- It runs before CR-101 `restructure-requirements-pure-gfm-scope`, which renumbers about 1,260 files and needs a main that already holds it.

Grill of 2026-12-15 (owner's answers, all the recommended option):
- pr-706-Q1: validate and harden the pull request as it is, one PR, no split into lots.
- pr-706-Q2: keep the P1 item `make-every-edit-cost-follow-the-changed-` in the backlog; decide what of it remains after #706's gains are measured in the heavy CI.
- pr-706-Q3: security proof for the incremental sanitizer: a test that compares incremental and full sanitization byte for byte over a corpus (known XSS cases and mid-document edits), and `just security-scan` green.
- pr-706-Q4: performance bar: the CI `perf` job passes with its current maximums and no regression; the before and after figures of the 500k-mix and 2m-mix benchmarks are taken for the release notes, no -90 % threshold imposed.

Destination: running batch batch-15.

Grilled enough: yes (owner, 2026-12-15).
Spec critic: yes, the CR touches security code (HTML sanitization) and several areas, and an error would cost most.
