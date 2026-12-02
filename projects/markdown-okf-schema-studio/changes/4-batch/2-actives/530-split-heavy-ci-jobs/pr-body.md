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

<!-- the table of durations of the heavy run on this branch goes here once it has run -->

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

CI workflow and the `ci-*` targets change, and the release gate (`tag-release`) reads the two jobs through their results. The result of a matrix job is `failure` when one leg fails, which is the documented GitHub behaviour (to be cited from the documentation or shown by a forced-red dispatch). A `git revert` restores the previous jobs.

## Test plan

- [x] New or changed tests (they fail on the previous code)
- [x] Requirements: `SwRS-MDOKFSTUDIO-CORE-076` updated, markers in code and tests, `just requirements-update`
- [x] Changelog: No user-facing change
- [x] Local gates: `just preflight` at ca02290 (its static stage on Windows, `just check` included), exit 0; the real-window stages run in CI
- [x] Review: inspector approved at ca02290 (carried from 86dc457)
- [ ] CI green

## Known gaps

- The durations, the per-artifact download layout, the matrix job names and the two-runner start are proved only by a heavy dispatch on this branch (below, once it has run).
- The two-part merge of real artifacts is not run locally: Windows has no real-window stages.

## Internal references

- CR-530, batch-11, stacked on CR-529.
