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

Decided by the Chief of Staff (routine gaps, 2026-12-15), answers to section 8 of the first Change Specification:
- Q1: figures of the 500k-mix and 2m-mix documents come from `just perf-campaign --document 500k,2m`, on the owner's Windows machine at a time the owner accepts (unlocked, idle screen). Before and after are both taken.
- Q2: "no regression" is the median of the `perf` job compared with the `perf` job of `main` run 49086722846; the Driver proposes the tolerance.
- Q3: the figures of Q1 settle what remains of the P1 item.
- Q4: yes. Also prove the output equal to `main`'s: the new writer against the stock `myst-to-html` writer in a permanent test over the same corpus; the full sanitizer against `main` once, output kept as evidence.
- Q5: the changelog carries the measured figures of Q1, or no figure if they are not taken before the merge. No "over 90%".
- Q6: when a corpus case differs, the Driver chooses (correct the incremental path, or send that construct to the full path) and lists the affected constructs in the PR.
- Q7: the four related inbox items stay in place and are decided with the P1 item, after the measures.
- Add to the spec: compare chunked against full render for text such as `data-line="5"` when a chunk moves; the PR's new source and test files get requirement markers, and `SwRS-MDOKFSTUDIO-LIFE-069` S1 is re-read against the code; the four requirements the PR names are `proposed` and move only through the project's requirements flow.
