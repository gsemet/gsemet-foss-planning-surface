## Summary

A reviewer of a change had to read the whole default PR template only to get its short audit list. The list now has its own file, so each reader loads only what it needs, and both files can be asked for by name with `chantier help`.

## Deliverables

- `chantier help pr-template` prints the default PR description: rules, template, customisation.
- `chantier help pr-audit` prints the audit list on its own, its nine items and "Blocking:" paragraph unchanged.

| file (bytes, LF) | before | after |
|---|---:|---:|
| `references/pr-template.md` | 5,996 | 5,005 |
| `references/pr-audit.md` | none | 1,155 |

## Blast radius

Text of the shipped role cards, two new help topics and their size figures; no CLI code. A plain `git revert` restores the previous behaviour.

Grade: 1

## Autonomous decisions

- The reviewer's pointer now says "the list's \"Blocking:\" line" where it named `pr-template.md`: the line moved.
- The audit list stays in its own file, served by `chantier help pr-audit`; no `pr-body` alias (the specification's recommended option).

## Known gaps

- `pr-template.md` is about 5.0 KB, not the 4.5 KB aimed for: only the audit section left it, and no rule was cut.
- **UNVERIFIED:** that reviewers stop reading `pr-template.md`; a later cost eval measures it.

<details>
<summary>Details</summary>

## Changes

- `references/pr-template.md`: "The audit" section removed; the opening line and "A customised version" name the new file.
- New `references/pr-audit.md`.
- `references/topics.json`: topics `pr-template` and `pr-audit`.
- The pointers in the reviewer's and the CR Driver's pages and `CONTRIBUTING.md`.
- Tests: the audit list is compared line by line with its earlier text; byte figures updated.

## Human decisions

- Do the cleanup now.

## Impacts

A project's own PR guideline now starts from the two files and ranks above both.

## Test plan

- [x] New or changed tests (they fail on the previous code)
- [x] Local gates at `14b78cd` (carried from `c981152`): `just check-changed` against the base branch, passed (284 tests)
- [x] Evidence: before at `4dbf79f`, after at `14b78cd` (carried from `c981152`) (the sizes above)
- [x] Review: approved at `14b78cd` (carried from `c981152`)
- [x] Verified at `14b78cd` (carried from `c981152`)
- [x] CI green at `14b78cd` (Linux and Windows; the macOS jobs were still queued, and they never fail the run)

</details>

## Internal references

CR-615 "Split the PR template between the Driver and the Inspector" (batch-35).
