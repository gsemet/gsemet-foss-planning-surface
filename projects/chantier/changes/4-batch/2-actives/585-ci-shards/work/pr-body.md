## Summary

A pull request's CI result waits for the slowest check job, until now `just check` on Windows or macOS. Those two checks now run as two parallel jobs each, with the same tests on the same systems, to bring the result sooner. The time gained is not established yet: job times vary widely between runs.

## Deliverables

The `check` job goes from three jobs to five. Each system still runs lint, the release notes check and every test once.

| Job name | Runner | What it runs |
| --- | --- | --- |
| `just check (ubuntu-latest)` | `ubuntu-latest` | `just check` |
| `just check (macos-latest, 1/2)` | `macos-15-intel` | lint, release notes, test group 1 |
| `just check (macos-latest, 2/2)` | `macos-15-intel` | test group 2 |
| `just check (windows-latest, 1/2)` | `windows-latest` | lint, release notes, test group 1 |
| `just check (windows-latest, 2/2)` | `windows-latest` | test group 2 |

Two CI runs of the final code, beside the two last runs of the unsharded jobs on `main` (at `076a3dce`, 15 tests fewer, and at `99d463e`, the same tests):

| Job | Passed + skipped, first run | First run | Second run | `main` `076a3dce` | `main` `99d463e` |
| --- | --- | --- | --- | --- | --- |
| ubuntu | 3833 + 71 = 3904 | 9 min 55 s | 11 min 32 s | 10 min 56 s | 7 min 19 s |
| Windows 1/2 | 1930 + 22 = 1952 | 8 min 51 s | 8 min 46 s | 15 min 30 s | 27 min 05 s |
| Windows 2/2 | 1935 + 17 = 1952 | 16 min 12 s | 16 min 17 s | same job | same job |
| macOS 1/2 | 1903 + 49 = 1952 | 13 min 00 s | 9 min 41 s | 31 min 04 s | 18 min 36 s |
| macOS 2/2 | 1930 + 22 = 1952 | 16 min 17 s | 25 min 42 s | same job | same job |

The first run is at `c68ea05` (carried from `c14ec69`), the second at `c68ea05` itself.

Choices made:

- The tests are split by `pytest-split` (`just test --splits 2 --group <1|2> --splitting-algorithm duration_based_chunks`). No durations file is committed: every test weighs the same, so the groups are the two halves of the collection order and nothing has to be kept up to date. The note the tool prints about missing durations is expected.
- Each job name keeps its system's label.
- Both macOS jobs still never fail the run.
- `just check` run locally is unchanged.

## Blast radius

- **1**: local and isolated; a plain `git revert` restores the previous behaviour.
- **2**: several features or shared code; revert is possible but needs checks or follow-ups.
- **3**: wide impact (data, formats, CI, release, public API); rollback is complex or partial.

Grade: 3. It changes the CI jobs of every pull request and their names. No product code changes, and a plain `git revert` restores the three jobs.

## Autonomous decisions

- The matrix lists its five jobs one by one, each with its system, label, runner and shard, so a job's name and runner are read directly in the file.
- The planned algorithm, `least_duration`, was replaced by `duration_based_chunks`: the first one separated a test from the tests of the same file whose results it checks, which failed one test every time. Contiguous halves keep the tests of every file but the one at the boundary together, without changing any test.
- The comment saying the macOS job name had to stay because `main` requires it is removed: `main` has no required status check.

## Known gaps

- The time gained is not established, because job times vary widely between runs. The slower Windows shard took 16 min 12 s and 16 min 17 s, where the unsharded job on `main` took 15 min 30 s and 27 min 05 s. The slower macOS shard took 16 min 17 s and 25 min 42 s, against 31 min 04 s and 18 min 36 s. The planned figure of about 8 minutes for the longest job is not reached, and more runs would be needed to measure the gain.
- The macOS shard 2 runner stopped responding once, after 45 minutes, with no log and an unknown cause. This was on the first version of this pull request, and the job passed on the three runs since.
- A port test failed once on Windows shard 2 and passed on a re-run. It is `test_a_default_port_held_walks_to_the_first_free_port_above_it`, which found its port taken, and whether the split makes this more frequent is not known.
- The boundary between the two halves moves as tests are added. A file whose tests depend on each other that lands on it would fail in a shard, visibly, and today the file on the boundary has independent tests.
- The local Windows scenario run was not made. It is owed by whichever change ends on top of the stack.
- A recipe added to `check` later has to be added to the sharded jobs too. Only a comment in the `justfile` says so.

<details>
<summary>Details</summary>

## Changes

- `.github/workflows/ci.yml`: the `check` job's matrix and work steps. The `scenario` and `eval-dry-run` jobs are unchanged.
- `pyproject.toml` and `uv.lock`: `pytest-split` in the development dependencies.
- `justfile`: a comment on `check`.
- `CONTRIBUTING.md`: the line on the protected `main` names the two shards.

## Human decisions

- The study of the development speed and its program of changes are accepted; this is one of them.

## Impacts

No visual change. Pull requests list five `just check` jobs instead of three, and one more macOS runner and one more Windows runner are used per push.

## Test plan

- [x] No behaviour change
- [x] Local gates at `c68ea05` (carried from `c14ec69`): `just check` passes on Windows (3865 passed, 39 skipped)
- [x] Evidence at `c68ea05` (carried from `c14ec69`): the two groups hold 1952 test ids each, none shared, together the 3904 of an unsplit run
- [x] Evidence at `c68ea05` (carried from `1e7d520`): each Windows job's steps run locally with an empty uv cache pass (shard 1: 1923 passed, 22 skipped in 120 s; shard 2: 1927 passed, 17 skipped in 162 s)
- [x] Review: approved at `c68ea05` (carried from `1e7d520`)
- [x] Verified at `c68ea05` (carried from `c14ec69`)
- [x] CI green at `c68ea05`: the five `just check` jobs, `just scenario` and `just eval-dry-run`

## Internal references

CR-585 ci-shards

🤖 Generated with [Claude Code](https://claude.com/claude-code)

</details>
