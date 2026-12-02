## Summary

A heavy run (every push to `main`, or a manual dispatch with `heavy=true`) takes about 20 minutes because two jobs open real VS Code windows one after the other: `integration` (17.9 to 19.0 min) and `stress` (14.4 to 16.3 min). Each of them now runs as two legs side by side, each about 10 minutes or less. The same tests run the same number of times, the same gates hold, and `just ci-integration`, `just ci-stress` and `just preflight` still run everything on one machine.

## Deliverables

Both jobs keep their names and become a two-leg matrix with `fail-fast: false`, like `acceptance`, so the jobs that read `needs.integration.result` and `needs.stress.result` (`report`, `gallery`, `tag-release`, `pages`) keep their expressions unchanged.

```mermaid
flowchart LR
  subgraph integration
    I1["integration (1)<br/>scroll-sync, untrusted, trusted 1/2,<br/>standalone, reverse-migration, reload"]
    I2["integration (2)<br/>trusted 2/2"]
  end
  subgraph stress
    S1["stress (1)<br/>trusted scenarios 0, 2, 4, ..."]
    S2["stress (2)<br/>trusted scenarios 1, 3, 5, ...<br/>+ untrusted-read-only"]
  end
  I1 --> M["report: merge-integration-parts.mjs"]
  I2 --> M
  M --> G[gallery]
```

| Job | Before | After |
| --- | --- | --- |
| `integration` | one job, about 18 min | `integration (1)` and `integration (2)`, `just ci-integration [1\|2]` |
| `stress` | one job, about 15 min | `stress (1)` and `stress (2)`, `just ci-stress [REPEAT] [SHARD]` |

### Durations of a heavy run

| Run | Event, head | Whole run | `integration` | `stress` | Longest other jobs |
| --- | --- | --- | --- | --- | --- |
| 45893802335, 45838037906 | before the split | about 20 min | 18.2 to 18.8 min | 16.1 to 16.3 min | |
| 46690321245 | push, `main` 860e9424 | 19.8 min | 17.9 min | 16.1 min | `visual-2` 8.7, `visual` 8.1, `static-windows` 6.6 |
| 46719912413 | push, `main` 0e7bcf5f | 20.5 min | 19.0 min | 14.4 min | `visual-2` 7.7, `visual` 8.2, `static-windows` 8.8 |
| [46800303172](https://github.com/gsemet/markdown-okf-schema-studio/actions/runs/46800303172) | this branch, ca02290 | 17.2 min | `integration (1)` 10.1 min, `integration (2)` 9.0 min | `stress (1)` 6.9 min, `stress (2)` 8.9 min | `static-windows` 12.0, `visual-2` 8.5, `visual` 8.0 |

The four legs now finish within about 10 minutes, on separate runners that overlap. The whole run is 2.6 to 3.3 minutes shorter, not the 6 to 7 minutes the legs alone would give: `static-windows` took 12 minutes on this branch's runs (6.6 to 8.8 before), and `report` plus `gallery` add 4.2 minutes after the slowest leg.

### What the run shows

- `integration (1)` plus `integration (2)` run the same 61 steps as the `integration` job before the split (`TRUSTED LAUNCH: trusted-suite.js part 1/2` in the first leg, `part 2/2` in the second).
- The `PASS stress` lines of `stress (1)` and `stress (2)` give 242 lines together (21 trusted scenarios plus `untrusted-read-only`, 11 rounds each), as before, with no scenario in both legs.
- Only the integration manifest, the campaign and the hang-dump `ps.txt` are written by both parts. The merged manifest is `passed`, scope `all`, with no `part`; `report` accepts it and `gallery` runs.
- A leg forced to fail (a temporary step, dropped from this branch afterwards; run 46803743397): `integration (2)` red, `integration (1)` green, `report` red with "integration part 2 is missing", `gallery` skipped. GitHub's documentation has no sentence saying that a failed matrix leg makes `needs.<job>.result` `failure`, so this dispatch is the proof; `report` failing at the same time means it does not isolate `needs.integration.result` alone.

## Changes

- Launcher: `--part <1|2>` (integration mode only), with the launch list of a run coming from one pure function, so a unit test shows that parts 1 and 2 together are exactly the full run. Without `--part` nothing changes.
- Stress: `STUDIO_STRESS_SHARD` shares the scenarios between the shards (never the rounds): every scenario keeps all its rounds in one window.
- New `scripts/merge-integration-parts.mjs`, run by `just ci-report`: keeps the newest attempt of each part, merges the two manifests and aligns the campaign, so re-running the failed part alone is enough.
- `scripts/select_e2e_run.py` accepts the leg jobs and part artifacts, and still accepts a heavy run made before the split.
- `ci.yml`, `justfile`, the CI guidelines, `AGENTS.md`, `CONTRIBUTING.md`, `docs/how-we-test.md`, the release procedure's `gh run view` commands and the requirement `SwRS-MDOKFSTUDIO-CORE-076` describe the legs.

## Impacts

No product or user-visible change. A heavy run shows `integration (1)`, `integration (2)`, `stress (1)` and `stress (2)` in the check list; the commands that read a heavy run by job name list the four legs.

## Blast radius

Grade: 3

CI workflow and the `ci-*` targets change, and the release gate (`tag-release`) reads the two jobs through their results. A failed leg must make the matrix job's result `failure`; GitHub's documentation does not say it, so a dispatch with a forced-red leg shows it (see Deliverables). A `git revert` restores the previous jobs.

## Test plan

- [x] New or changed tests (they fail on the previous code)
- [x] Requirements: `SwRS-MDOKFSTUDIO-CORE-076` updated, markers in code and tests, `just requirements-update`
- [x] Changelog: No user-facing change
- [x] Local gates: `just preflight` at ebf0acf (its static stage on Windows, `just check` included), exit 0; the real-window stages run in CI
- [x] Review: inspector approved at ebf0acf (the branch was moved onto the pull request below it; the patch is unchanged apart from the context of one requirements log entry)
- [x] CI green: pull request checks pass at ebf0acf. The heavy run 46800303172 (green) ran at ca02290, before that move, and is the one the table above reports

## Known gaps

- Whether a failed leg turns `needs.integration.result` to `failure` is shown by the forced-red dispatch only together with the red `report`; GitHub's documentation does not state it.
- The whole run is 17.2 min, not the 13 to 14 min expected from the legs: `static-windows` was slow (12 min) and is out of this change.
- The two-part merge of real artifacts is not run locally: Windows has no real-window stages.

## Internal references

- CR-530, batch-11, stacked on CR-529.
