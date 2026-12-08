## Summary

A pull request's CI result waits for the slowest check job, today `just check` on Windows, then on macOS. Those two checks now run as two parallel jobs each, with the same tests on the same systems, so the result should arrive sooner.

## Deliverables

The `check` job goes from three jobs to five. Each system still runs lint, the release notes check and every test once.

| Job name | Runner | What it runs |
| --- | --- | --- |
| `just check (ubuntu-latest)` | `ubuntu-latest` | `just check` |
| `just check (macos-latest, 1/2)` | `macos-15-intel` | lint, release notes, test group 1 |
| `just check (macos-latest, 2/2)` | `macos-15-intel` | test group 2 |
| `just check (windows-latest, 1/2)` | `windows-latest` | lint, release notes, test group 1 |
| `just check (windows-latest, 2/2)` | `windows-latest` | test group 2 |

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

- **UNVERIFIED:** the five jobs, their names, the macOS steps and the Windows steps on the runner, until a CI run at the current head.
- **UNVERIFIED:** the time gained. The estimate, never tried, is that the longest job of a green run goes from 14.0 to about 8.2 minutes; uneven shards would make the gain smaller.
- The boundary between the two halves moves as tests are added. A file whose tests depend on each other that lands on it would fail in a shard, visibly; today the file on the boundary has independent tests.
- **UNVERIFIED:** that the macOS shard 2 job finishes. On the first run its runner stopped responding after 45 minutes, with no log, and the cause is unknown.
- A recipe added to `check` later has to be added to the sharded jobs too; only a comment in the `justfile` says so.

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

This branch sits on top of the branches of #588 and #587: until they merge, this pull request also shows their commits, and it merges after them.

No visual change. Pull requests list five `just check` jobs instead of three, and one more macOS runner and one more Windows runner are used per push.

## Test plan

- [x] No behaviour change
- [x] Local gates at `c14ec69` (carried from `1e7d520`): `just check` passes on Windows (3850 passed, 39 skipped, before the rebase added the tests of the branch below)
- [x] Evidence at `c14ec69` (carried from `1e7d520`), local Windows: the two groups held 1945 and 1944 test ids, none shared, together the 3889 of an unsplit run; each Windows job's steps run with an empty uv cache passed (shard 1: 1923 passed, 22 skipped in 120 s; shard 2: 1927 passed, 17 skipped in 162 s)
- [x] Review: approved at `c14ec69` (carried from `1e7d520`)
- [ ] Verified
- [ ] CI green

## Internal references

CR-585 ci-shards

🤖 Generated with [Claude Code](https://claude.com/claude-code)

</details>
