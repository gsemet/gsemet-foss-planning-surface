# Change Specification: fix the edit-mode toggle of 14 to 32 s

Priority P1. In the backlog. **Runs after part C** (`edit-mode-and-diagrams-near-viewport`) **and after its profile**, on a `main` that holds part C.

This specification holds what is known on 2026-12-15. The cause is not known yet: the files to change are added from part C's profile before this change request enters a batch.

## 1. Goal

On a large document, a writer who turns edit mode off after several commits gets the page back in one second or less.

## 2. Decisions

| Source | Decision |
| --- | --- |
| Owner, 2026-12-12 | P1. Each step is checkable by a command, with no judgment left to the coder. |
| Owner, 2026-12-15 (mee-Q2) | The usual models. |
| Chief of Staff, 2026-12-15 | Part C delivers the diagnosis and the failing test. The fix is this change request, after part C and after the profile. |
| Chief of Staff, 2026-12-15 | Machine time is the owner's to give: the Driver asks through the Chief of Staff. |

## 3. What is known

- The study CR-592 (`docs/performance/2026-12-11-performance-analysis.md`, finding 8) measured the toggle that leaves edit mode after three commits, on the 2 MB mix: 522, 13938 and 32247 ms in three launches. One commit also took 35 s.
- The cause was not profiled: the profile run of the study makes one commit, and its toggle took 754 ms.
- These figures were taken before CR-600, which removed a page reload after a commit. The delay may be gone.

Part C (step 7.1) gives one of three results:

| Result of part C | This change request |
| --- | --- |
| Cause named by the profile, with a test that fails | Runs, with that cause |
| Not reproduced: no toggle over 1000 ms in eight launches | Nothing to fix: the Chief of Staff closes it with the figures |
| Seen, not explained: the profile does not show the delay | Does not run as it is: it goes back to the Chief of Staff with the figures |

## 4. What changes

1. The failing test that part C left in its `evidence/` is committed first, and is red on the `main` that holds part C. If it is green there, part C has already removed the cause: the Driver stops and reports it.
2. The function named by the profile is corrected so that the test is green. No other cost is worked on.

## 5. Evidence

| # | What | Proof |
| --- | --- | --- |
| 1 | The cause is fixed | Part C's test, red before the fix and green after |
| 2 | The delay is gone in real VS Code | `just perf-campaign --document 2m --journey type --launches 5`, before and after, on the owner's machine: no `editModeLeave` over 1000 ms after the fix. A launch whose `loadBefore` in `report.json` is 20 % or more does not count and is repeated |
| 3 | Same page as a full render | `test/page/editEqualityInChromium.test.ts` and `test/host-web/editEqualityInChromium.test.ts` (part A), green |
| 4 | Nothing else moved | `just check`, `just requirements-lint`, `just security-scan`, `just preflight` |

The requirements marked in the files that change are read against the new code and corrected where they differ, as `requirements/guidelines/project.guidelines.md` asks. The changelog gets one `perf:` line with the campaign's figures.

## 6. Out of scope

- The diagnosis, and the cost of the toggle and of the opening of a block near the viewport (part C).
- The cost of a commit (part A).
- The release and its notes.
