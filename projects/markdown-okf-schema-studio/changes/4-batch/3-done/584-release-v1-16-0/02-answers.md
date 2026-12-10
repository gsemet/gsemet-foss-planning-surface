# Interview answers

Short name: `release-1.16.0`

1. release-Q1 (owner, 2026-12-09): **Version** 1.16.0.
2. release-Q2 (owner, 2026-12-09): **Scope**: the whole batch-13; when CR-579 or CR-581 is late, the release waits for it.
3. release-Q3 (owner, 2026-12-09): **Visuals**: screenshots only, from the pull requests' screenshots and the tests; no clip, no window opened on the owner's machine.
4. release-Q4 (owner, 2026-12-09): a **stack topped by the release pull request** by the morning of 2026-12-10, with the long (heavy) CI green.
Destination: running batch batch-13.
Spec critic: no (a release CR; the project's procedure holds the steps).
5. release-Q5 (owner, 2026-12-10): **Release gate**: "Lever le garde-fou (grant)" so that the 2 screenshots upload to PR 667 (`releases=1`, `budget=10`, the figure being the Chief of Staff's). The owner merges PR 667; that merge publishes 1.16.0. The steering session does not merge, tag or publish.
