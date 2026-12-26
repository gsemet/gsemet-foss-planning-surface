## Summary

A CR Driver should read only text that applies to its project. Most Drivers read `help ci`, much of which explained a setting that projects rarely use. The Driver card listed topics already named elsewhere. Drivers in projects with their own PR template also read the shipped one.

## Deliverables

- `help ci` holds what every project needs: the host's wait page, the rule for a pipeline job named as the long gate, and "No CI". The "beside the long gate" and "no check" pages stay topics of their own.
- The Driver card's "Rare cases" list names five topics.
- For a CR that opens a PR, `take`, `round`, `handoff` and a Driver's brief print one `template:` line: the project's own PR or MR template, or the shipped one.
- The shipped template is its own page (`help pr-template-body`), and "A customised version" is a Chief of Staff page (`help own-pr-template`).

Bytes before (`f3b8c68`) and after (`1299304`):

| What | Before | After |
| --- | --- | --- |
| `help ci`, Claude Code | 5,004 | 2,686 |
| `help ci`, Copilot | 5,004 | 2,686 |
| `help ci`, T3 Code | 6,044 | 3,317 |
| `help pr-template` | 5,281 | 2,559 |
| CR Driver brief | 8,297 | 7,617 |
| Chief of Staff brief | 12,553 | 12,515 |
| Pruning Driver brief | 11,191 | 11,245 |

The gain in real sessions is not measured by this PR.

## Blast radius

The change is in the cards, the help pages and one read-only lookup of template files. A plain `git revert` restores the previous behaviour.

Grade: 1

## Autonomous decisions

- The card list drops `remote-driver` too (added to the list after the specification was written). So that a Driver on another machine still finds its page, its facts gain an `elsewhere:` line naming `help remote-driver`, only when the CR has an environment.
- The template lookup is a new module, `pr_template.py`.

## Known gaps

- A project whose PR rules are only a guideline reads `template: shipped`; its Driver may still read a template it will not use.
- The local Windows `scenario` run was not made: in a stack only the CR on top owes it. `just scenario` passed on Ubuntu in CI at `1299304`.
- **UNVERIFIED:** the new tests were not run on the previous code to see them fail there.
- The `elsewhere:` line depends only on the CR having an environment, so a `handoff` from the main machine still shows it after that Driver's lease has ended.

<details>
<summary>Details</summary>

## Changes

- `topics.json`, `topics/ci*.md`: the `ci` topic's readings, the moved pipeline-job rule, the new pages.
- `commands/facts.py`, `pr_template.py`: the `template:` and `elsewhere:` lines.
- `playbook/lines.py`: the `ci:` line names `help ci-beside-gate`.
- `CONSTITUTION.md`, `CONTRIBUTING.md`, `evals/SCORECARD.md`: what `take` reads, and where the template now is.

## Human decisions

The user asked for the advisors' recommendations on the open points; these are the ones applied:

- The "no check" text is shortened inside `ci`, not split off.
- The card list keeps `retake`, `restart`, `trouble-git`, `trouble-remote` and `pr-extras`.
- `take` names the project's own PR template, or the shipped one.
- One stack page per move, and the description check served apart, are not included.

## Impacts

- A CR Driver reads shorter `ci` and `pr-template` pages and learns from `take` which template to use.

## Test plan

- [ ] New or changed tests (they fail on the previous code)
- [x] Local gates at `1299304`: None: the PR's CI is the pre-push gate
- [x] Evidence: before at `f3b8c68`, after at `1299304`
- [x] Review: approved at `1299304`
- [x] Verified at `1299304`
- [x] CI green at `1299304`

</details>

## Internal references

- CR-692, batch-37 (stack), on the branch of CR-690.
