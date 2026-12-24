## Summary

With an external planning surface, `chantier models set` could only write one project's `chantier.yaml`, so a model list meant for every project was copied into each. A new `--surface` flag writes the list once, in the surface root's file, and every project that does not override it follows it.

## Deliverables

- `chantier models set <role> <model>... --host <host> --surface`, also with `--escalation` and `--reset`. It writes the surface root's `chantier.yaml` (`chantier.yml` when that is the one present), creating it when absent, with the same checks and comment-keeping as the project's file.
- The output names the root file and the list in effect for the current project, and says which stronger file overrides it when one does.
- `--surface` is refused on a read, and for a project that plans in its own repository.
- `/chantier:configure` asks, with an external planning surface, whether the changes are for this project (recommended) or for all of them.

No screenshot: the change is in plain-text command output.

## Blast radius

The write path is shared with the Chantier Board's Configuration page, whose behaviour is meant to stay the same. No data format changes; a `git revert` removes the flag, and a root file it wrote stays readable.

Grade: 2

## Autonomous decisions

These defaults were not discussed with the owner and are to be reviewed here:

- The command is added although four of the six per-project copies now repeat the shipped defaults (the other two differ in a few entries), so that the next shared list is not copied again. The flag is `--surface`; without it nothing changes.
- With an external planning surface, `/chantier:configure` asks once whether the changes are for this project (the recommendation) or for all the surface's projects.
- The Configuration page is unchanged: it still writes role lists in the project's file only.
- Existing per-project copies are left as they are; removing them is a later step for the owner.
- No root `chantier.yaml` is created on any surface by this change.

## Known gaps

- Two `--surface` writes started at the same moment from two projects are not serialised: the lock is the project's.
- The Configuration page cannot edit role lists at the surface root.
- The new question in `/chantier:configure` was checked against the card's text only: no live session was run.

<details>
<summary>Details</summary>

## Changes

- `declare/models.py`, `commands/models.py`: the flag, its refusals and the output.
- `playbook/edit_write.py`, `playbook/edit.py`: the write takes its target file and reports the file written.
- The configuration cards, `AGENTS.md`, `CONSTITUTION.md`, `CONTRIBUTING.md`, `README.md`, `docs/agents-and-models.md` and `docs/protective-rules.md` name the new write.
- The card additions raise the size ceilings in `test_help_topics.py`.

## Impacts

A role's model or escalation list meant for all projects of a surface can be written once, in one file. A project that already holds the same key keeps its own value until it drops it with `models set ... --reset`.

## Test plan

- [x] New or changed tests in `test_models_command.py`
- [x] Local gates at `57d35d0`: `just check-changed` against CR-674's branch, passed after the restack; the PR's CI is the pre-push gate
- [x] Evidence: after at `57d35d0`, by running the command on a temporary surface before the restack and carried (the CR's code is unchanged); no before run, the flag is new
- [x] Review: approved at `57d35d0`
- [x] Verified at `57d35d0`
- [x] CI green at `57d35d0`

</details>

## Internal references

CR-675.
