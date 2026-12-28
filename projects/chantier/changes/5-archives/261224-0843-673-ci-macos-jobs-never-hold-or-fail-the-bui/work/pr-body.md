## Summary

GitHub is short of macOS runners, probably until February 2027. A queued macOS job kept a pull request's checks pending even though its failure was ignored. The macOS jobs now run in their own workflow, so they hold and fail no pull request.

## Deliverables

- `ci.yml` runs Linux and Windows only.
- A new `macOS` workflow runs the same two shards, with the same job names, runner and steps, on a push to `main` and on demand.
- `justfile`, `CONTRIBUTING.md` and `AGENTS.md` say so.

```text
before:  pull_request / push main ──> CI: ubuntu, macOS 1/2 + 2/2, Windows 1/2 + 2/2, scenario, eval-dry-run
after:   pull_request / push main ──> CI: ubuntu, Windows 1/2 + 2/2, scenario, eval-dry-run
         push main / on demand    ──> macOS: macOS 1/2 + 2/2
```

## Blast radius

The change is to CI: a macOS-only bug is now seen after the merge, not on the pull request. A plain `git revert` restores the previous behaviour.

Grade: 3

## Autonomous decisions

- macOS runs after a merge to `main` and on demand, not on pull requests: a queued job there would still keep the pull request pending.
- The new jobs are not marked `continue-on-error`: nothing depends on that workflow, so a real macOS failure shows red.

## Known gaps

- **UNVERIFIED:** the `macOS` workflow has not run. It first runs on the push to `main`, and GitHub offers `workflow_dispatch` only once the file is on the default branch.
- Moving the jobs back into `ci.yml` when the runner shortage ends is left to a later change.

<details>
<summary>Details</summary>

## Changes

- `.github/workflows/ci.yml`: the two macOS matrix entries and the `continue-on-error` line are removed, and the comment is corrected.
- `.github/workflows/macos.yml`: new.
- `justfile`, `CONTRIBUTING.md`, `AGENTS.md`: text only.

## Human decisions

- The owner ordered that macOS jobs never hold or fail the build while the runners are short, and that this change goes to the bottom of the stack of open pull requests.

## Impacts

A pull request lists no macOS check. macOS stays supported.

## Test plan

- [x] No behaviour change
- [x] Local gates at `226aac3`: none before the push beyond `just check-changed origin/main` (pass, at the same content before the commit): the PR's CI is the pre-push gate
- [x] Evidence at `226aac3`: the steps each macOS shard runs are the same as before the change, and both workflow files parse as YAML
- [x] Review: approved at `226aac3`
- [x] Verified at `226aac3`
- [x] CI green at `226aac3`

</details>

## Internal references

- CR-673, batch-37.
