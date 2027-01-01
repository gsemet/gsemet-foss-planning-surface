# Practices: how each project is built by agents and kept in order

Read 2027-01-02. cookout at 276391cb, chantier at 81857c81 (0.21.0). Nothing was built or run. Figures come from git, `gh` (read only) and CI logs.

## Measures

| figure | cookout | chantier |
| --- | --- | --- |
| merged PRs, releases aside | 434 | 624 |
| PR open to merge, median (90th percentile) | 11 min (88) | 113 min (589) |
| same, PRs opened since 2026-12-16 | 4.6 min (39 PRs) | 392 min (75 PRs; a stack waits for the user) |
| main-branch CI pushes red, in the last 1000 runs | 5 of 320 | 6 of 192 |
| PR CI runs that failed, same window | 175 of 677 (99 more cancelled) | 96 of 808; 51 of 249 since 12-16 |
| main CI, median of green runs | 3.5 min, 3.8 since 12-20 | 5.8 (from 11-19), 12.3 (11-26), 17.1 (12-03), 23.6 (12-11), 26.5 (12-19), 30.9 (12-26) |
| PRs about test stability, found by title | about 20 of 434 | about 5 of 624 (437, 592, 707, 757, 770) |

The open-to-merge times do not compare quality: cookout's agents merge alone, chantier's user merges.

cookout, 32 PRs merged from 12-26 to 01-01 (Version Packages aside), classed by hand from titles and some bodies: 9 repair or reverse a change of the days before (1309 after 1305, 1325 after 1310, 1337 after 1330, 1348 after 1344, 1350, 1353 and 1355 after the runner work, 1362 after 1359, 1366 after 1319). 5 are test-stability repairs (1315, 1324, 1350, 1351, 1355), plus 1374 for screenshots. Two PRs are in both groups.
chantier: 238 of 984 commits and 80 of 646 merged PRs are `fix`. Repairs made before the merge are inside the PR. The two projects' figures do not compare.

## chantier's suite (CI logs, `just check (ubuntu-latest)`)

| date | passed | pytest time |
| --- | ---: | ---: |
| 2026-11-23 | 2285 | 76 s |
| 2026-12-17 06:21 | 4785 | 488 s |
| 2027-01-01 | 5587 | 1277 s |

- 17 % more tests and 2.6 times the time between the last two. Cause not found: no run prints durations. Runner noise is large (16.7 and 30.1 min on neighbouring commits of 12-27).
- AGENTS.md:62 says `just test` at most 48.5 s on the user's Windows machine. Not the same machine, so no direct comparison; local whole-suite records: 23 min (CR-658), 36 min at 100 % CPU (CR-700), 25 min (CR-703).
- History: CR-309 (61-63 s), CR-417 (58-68 s, then 63-107 s loaded), 2-backlog/P2/test-ceiling-decision (waiting since 11-21), CR-580 (CI 8-13 min; gates and CI two thirds of a CR's path), CR-585 to CR-588 built from it. Main's CI median has since gone from 17 to 31 min. No retro or inbox item found names this drift.
- The retro's list of problems (topics/retro.md) holds asks, blocks, red gates, rounds: a gate that gets slower is none of them.

## Selection

- cookout: `vitest related` follows imports; a short list of files runs everything (AGENTS.md, scripts/lib/test-selection.ts).
- chantier: scripts/changed_tests.py follows imports for src and, through `reached`, for helpers, but `whole_suite_cause` takes any non `test_*.py` file of the tests folder as a whole-suite change.
- Since 12-09, 175 commits touch the tests folder or the lock; 48 force the whole suite; 10 of those touch conftest.py, its plugins, pyproject.toml or uv.lock; 38 touch only another helper.
- 309 test files. Each of the 15 `.mjs` probes is named by one test file. Helpers reach: remote_world 6, t3_world 6, watch_fakes 24, cost_world 15, stack_world 69 (a conftest plugin), batch_helpers 170.
- It counts commits, not worker gates.

## Shards

- Windows halves, 26 main runs 12-17 to 12-28: the second is slower 16 times, the first 10. The gap is mostly the runner, so cookout's shards by recorded time would gain little.
- PR job waits in a sample of 12 runs: 115, 37, 23 (a second attempt), 6.5 and 5.5 min at worst; more jobs per PR make that queue longer.

## Decision records

- 141 decisions, 92 old ADRs. 93 of them got the same "Reviewed: approve" comment from one review on 12-27. No "Reviewed: revert".
- 49 newer: 48 two-way, 1 one-way. 22 decided by agents: all 22 still "nobody yet".
- #117 (an agent's, 12-28) was reversed by #121 on 12-29 after the owner saw the screen, not through the review.
- chantier already has: 02-answers.md, the PR template's Blast radius grade with rollback, Autonomous decisions and Human decisions.

## Lint rules with canaries

- cookout: own rules under lint/rules, a canary file per rule that must fail, opt-outs listed, a guard that refuses a loosening without the owner's message id.
- chantier: ruff, mypy strict, size targets, 417 `noqa`/`type: ignore`. No CR or retro found where a loosening let a bug through.

## Left without evidence

- Upgrade tests: cookout keeps old databases as fixtures. chantier has test_board_names_migration.py and a real closed batch's record (dashboard_batch29.json). No failure on old data found but CR-649 (old batches with no times), which is missing data, not a broken read.
- Red main: cookout's workflow opens an issue and reverts after 30 min. chantier's red of 12-31 was repaired in 3 h. An automatic revert is a push to main, the user's to decide.
- docs/urls.txt, glossary lint, changesets, cloud workers, screenshots: no chantier problem found.
- docs/verification.md: 253 kB, changed in 530 commits.
