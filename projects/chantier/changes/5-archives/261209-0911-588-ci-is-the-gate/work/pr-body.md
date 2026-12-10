## Summary

Before opening a pull request, the agent that drives a change (the "Driver") ran the project's whole checks on its own machine, then CI ran them again, so the pull request opened later than it needed to. A project can now say that the pull request's CI is that gate, this repository says so, and CI gains a Windows job for the eval dry run (`just eval-dry-run`, the offline check of the evaluation kit) so that it still runs on Windows.

## Deliverables

CI has one more job, `just eval-dry-run (windows-latest)`, with the same steps as the ubuntu one and able to fail the run.

The shipped instructions keep the pre-push run by default. A project drops it by saying in its `AGENTS.md` that the pull request's CI is its pre-push gate:

| Project rules | Before the first push | The proof of the result cites | "Local gates" box of the PR |
| --- | --- | --- | --- |
| say nothing (shipped default) | the fast gate and the named pre-push checks | the pre-push note and the forge's check list | the runs and their results |
| say the PR's CI is the pre-push gate | only a check they still ask before the push | the check list; a note only for a run that exists | what ran locally, else "None: the PR's CI is the pre-push gate" |

In this repository's rules, the Driver runs neither `just check` nor `just eval-dry-run` before the first push. It still rebases first, a red CI job caused by the change costs one more round, and work handed back with no pull request is still checked by a local `just check`. One run stays: when a change edits the steps of an `eval-dry-run` job, the Driver still runs them once with an empty package cache before the push, to prove those steps.

## Blast radius

The CI workflow, this repository's rules, and instructions shipped to every project that uses the plugin; no CLI code. A plain `git revert` restores the previous behaviour.

Grade: 2

## Autonomous decisions

- "Check before you hand back", for work with no pull request, stays a local `just check`. Settled by the coordinating agent and reported to the user.
- Some sentences of the instruction files of the Driver and of the Verifier (the agent that proves the result) are tightened so that their size limits are not raised. The size limits of two help texts are raised to fit the exception.

## Known gaps

- A failure may now be found by CI after the pull request exists instead of before; it then costs one more round and one more CI run.
- The time gained is not measured by this change; it is measured on later batches of work.
- The end-to-end `scenario` run was not run on Windows for this change; CI runs it on Linux.

<details>
<summary>Details</summary>

## Changes

- `.github/workflows/ci.yml`: the Windows eval dry run job.
- `AGENTS.md`: CI is this project's pre-push gate; the Driver does not run `just check` for a change with a pull request.
- `skills/chantier/references/`: the exception in `cr-driver.md`, `topics/cr-ship.md` and `topics/init-checks.md`; what the Verifier cites in `verifier.md`; what the "Local gates" box holds in `pr-template.md`.
- `docs/gates.md` and `CONTRIBUTING.md`: the same, for readers.
- `skills/chantier/scripts/cli/tests/test_help_topics.py`: the two help text size limits.

## Human decisions

- The change belongs to a validated program to shorten the time a change takes to be ready.
- CI is the pre-push gate: a failure may be found after the pull request exists instead of before.
- Each project chooses: the shipped instructions keep the pre-push run by default, and a project drops it by saying so in its `AGENTS.md`.

## Impacts

A pull request of this repository opens sooner and its CI runs one more job. Other projects see no change unless their rules say CI is their pre-push gate. No visual change.

## Test plan

- [x] No behaviour change in code; no new test
- [x] Local gates at `a47bae1`: `just check` passes on Windows (3865 passed, 39 skipped). The Windows job's steps, run on this Windows machine with a new empty package cache (the git identity step not repeated), pass:

  ```
  uv lock --refresh --dry-run --directory evals/kit/sandbox
  Resolved 7 packages in 298ms
  No lockfile changes detected
  just eval-dry-run
  dry run: 35 of 35 cases as expected   (took 387 s)
  ```
- [x] Evidence: before at `7fc12a6`, after at `a47bae1`: the diff of the two read file by file; the two dry-run jobs have identical steps; the Driver's and Verifier's instruction texts built from the new files carry the exception; the two size tests pass
- [x] Review: approved at `a47bae1`
- [x] Verified at `a47bae1`
- [x] CI green at `a47bae1`: all eight jobs pass: `just check` on ubuntu, macOS (two shards) and Windows (two shards), `just scenario (ubuntu-latest)`, `just eval-dry-run (ubuntu-latest)` (2m36s) and the new `just eval-dry-run (windows-latest)` (9m23s)

## Internal references

CR-588 ci-is-the-gate

🤖 Generated with [Claude Code](https://claude.com/claude-code)

</details>
