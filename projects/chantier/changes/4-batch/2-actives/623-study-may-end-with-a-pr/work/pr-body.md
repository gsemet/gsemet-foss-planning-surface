## Summary

A study's result is a report, and until now a study could never open a pull request: putting its report or the tools it wrote in the repository took a second change request. A study whose specification says `pr: yes` now ends with a pull request, checked like any other and merged only by the owner.

## Deliverables

- A `pr: yes` line under a study's title, next to `kind: study`, with a `## Delivered by the PR` section listing what the pull request may hold: the report's copy and the study's own new tools, with their tests and recipe. No change to existing behaviour.
- The study Driver works on its own branch, opens the pull request at the end, has it reviewed (Inspector and the project's own review steps) and verified, follows CI and the long gate, and rebases its own branch.
- The steering session sees it as any change ready to merge; its ask names the report and the delivered paths. The study report review still comes before the merge ask.
- A new help page, `help study-pr`, gives the study Driver its path.
- The board's timeline names a study's round "Study" instead of "Coder".

A study with no `pr: yes` behaves as before; only the refusal text changes, and now names the way to a pull request.

```text
plain study:     write the report ──> handback --no-pr ──> findings ready ──> done
study with a PR: round ──> report + files ──> review ──> push, PR, CI ──> verify ──> owner merges
```

## Blast radius

The change touches the CLI's lifecycle rules, the role data, the cards and the board's timeline. Plain studies and other change requests keep their path. A plain `git revert` restores the previous behaviour; a batch that recorded a study with a PR would need it finished or cancelled first.

Grade: 2

## Autonomous decisions

- The study Driver keeps no `writes:` rule in the role data, so the write guard does not refuse its own worktree; its `writes:` line comes from the Driver prompt of a study with a PR.
- A study with a PR handed back with none, after commits of its own, keeps its branch at the batch's end instead of losing it.
- A release that waits for a study with a PR is refused with "merge it first": such a study stands in no stack, so only its merge puts its work under the release.
- The ask to merge reads the delivered paths from the specification in the planning folder.
- The size limits of the cards and of some role briefs are raised by the measured growth.

## Known gaps

- No real run on a host of a study Driver starting an Inspector and a Verifier.
- In any batch mode, a change request that comes after a study with a PR can start before that pull request is merged. Only a release waits for the merge.
- The eval kit's audit does not count a worktree made by a study Driver; no frozen eval has a study today, and one that merged a study with a PR would fail that check.

<details>
<summary>Details</summary>

## Changes

- `core/no_pr.py`: the `pr: yes` marker and one predicate, `opens_pr`, which every "no branch, no PR" site now reads.
- The record keeps `study_pr`, set by `open` and `order add`; `validate` names a `pr: yes` with no `kind: study`.
- `round` on a study records the phase `study`; `next` and the Driver brief give the steps of a study with a PR.
- Role data: `study_pr` marks the workers a study with a PR starts; the study Driver gains the `round`, `gate`, `push` and `ship` commands and the means to start a worker, on both hosts' agent files.
- Cards: study Driver, concepts, Inspector, the grill and specification pages, the no-PR acceptance page.

## Human decisions

- Whether a study ends with a pull request is decided at its grill; its specification says what the pull request delivers.
- The pull request holds only the report's copy and the study's own new tools; a behaviour change is a new change request.
- It is checked as a normal one: CI, an Inspector, a Verifier, the project's review steps; only the owner merges it.
- The study report review comes before the merge ask.
- A study that finds nothing to deliver ends without a pull request, with a warning.

## Impacts

- Griller and Chief of Staff now ask, for a study, whether it ends with a pull request.
- The board and `status` show a study with a PR like any change with a pull request.

## Test plan

- [x] New or changed tests (they fail on the previous code)
- [x] Local gates at `8fb052a`: `just check-changed origin/main` and the long gate `scenario` (Windows) pass
- [ ] Evidence: before at `<sha7>`, after at `<sha7>`
- [x] Review: approved, committed as `8fb052a`
- [ ] Verified at `<sha7>`
- [ ] CI green at `<sha7>`

</details>

## Internal references

CR-623 "Let a study end with a pull request", batch-35.
