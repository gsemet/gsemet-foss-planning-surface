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

- The tests are split by `pytest-split` (`just test --splits 2 --group <1|2> --splitting-algorithm least_duration`). No durations file is committed: every test weighs the same, so nothing has to be kept up to date. The note the tool prints about missing durations is expected.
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
- The comment saying the macOS job name had to stay because `main` requires it is removed: `main` has no required status check.

## Known gaps

- **UNVERIFIED:** the five jobs, their names, the macOS steps and the Windows steps on the runner, until the first CI run of this pull request.
- **UNVERIFIED:** the time gained. The estimate, never tried, is that the longest job of a green run goes from 14.0 to about 8.2 minutes; uneven shards would make the gain smaller.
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

No visual change. Pull requests list five `just check` jobs instead of three, and one more macOS runner and one more Windows runner are used per push.

## Test plan

- [x] No behaviour change
- [x] Local gates at `51e4d8e`: `just check` passes on Windows (3850 passed, 39 skipped)
- [ ] Evidence
- [x] Review: approved at `51e4d8e`
- [ ] Verified
- [ ] CI green

## Internal references

CR-585 ci-shards

🤖 Generated with [Claude Code](https://claude.com/claude-code)

</details>
