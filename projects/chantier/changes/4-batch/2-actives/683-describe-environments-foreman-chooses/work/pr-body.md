## Summary

A machine that can run Drivers had no description: a Driver went elsewhere on the user's word, with no limit per machine. The user now describes each machine (name, free tags, slots, a sentence) under `environments`. The Foreman reads what the work needs and what the machines offer, and chooses; a machine's slots are a hard limit. With nothing described, chantier works as before.

## Deliverables

- `environments` key in the surface root's `chantier.yaml` (the repository's root file for a project that plans in its own repository), refused with file and line when malformed.
- `take` and `order qa` need a free slot of the batch, of the surface and of the machine, checked and written under one lock.
- `chantier environments` (read-only), the same lines at the end of `next --epoch`, and the CR's `machine:` line beside it.
- `take --why` for a CR started elsewhere, and `take --later` to record that a CR waits for a machine; `next` and `status` show the wait.
- Cards, `CONSTITUTION.md` and docs.

## Blast radius

`take`, the due list and the surface's slot reservation are shared by every batch. Nothing described means no change; a plain `git revert` restores the previous behaviour once the key is removed from the file.

Grade: 2

## Autonomous decisions

- `--why` is required only once environments are described, so an existing `take --environment` keeps working.
- A machine's slot is checked against the target of the `take`; a restart on the same machine passes.
- When no described machine has a free slot, no `take` is due, the idle alarm stays quiet and the project gets no reservation of a freed surface slot.
- `--later` is refused when nothing is described; the main machine's name means the main machine.

## Known gaps

- **Defect, not fixed yet:** once any environment is described, `chantier models`, `models set` and the board's Configuration page fail (`models set` writes the file before failing). Do not describe environments with this build.
- A real second machine, or one switched off, was not exercised: the Foreman reads that by the host's means.
- Two surfaces that share one machine each count their own Drivers only.
- A restarted watcher times a freed machine slot again from its first look, so the idle alarm for CRs that only wait can come late.
- A process on an older build refuses the new key: restart it before writing the key.

<details>
<summary>Details</summary>

## Changes

- `playbook/environments_check.py` (the key), `core/environment_slots.py` (count, check, lock, wait), `commands/environment_lines.py` and `declare/environments.py` (the command).
- `commands/take_stack.py` moved out of `commands/driver.py`.
- The wait is its own record field and event kind, kept in the batch's record and never published.
- New `tests/test_environments.py`; the scenario's `remote-driver` unit runs the full path with a one-slot machine.

## Human decisions

- The Foreman always decides; nothing is chosen automatically.
- Each machine has a name, free tags and a number of slots; chantier ships, hardcodes and guesses no tag.
- Slots are a hard limit; the surface's limit counts too.
- When the only fitting machine is off or full, the CR waits, the user is told why, and the others go on.
- A free sentence per machine is optional; a reason is given only when a Driver goes elsewhere.
- The need is written in the CR in plain words; the CLI compares nothing.

## Impacts

Users may describe their machines by hand in `chantier.yaml`. The Configuration page does not edit the key yet.

## Test plan

- [ ] New or changed tests (they fail on the previous code)
- [x] Local gates at `42f232a`: `just scenario` passed on Windows (two units over their time budget, a warning only); `just check-changed` passed on the same content before the commit
- [ ] Evidence: before at `<sha7>`, after at `<sha7>`
- [x] Review: approved at `42f232a`
- [ ] Verified at `42f232a`: not passed, see Known gaps; the other points of the specification's evidence were verified
- [x] CI green at `42f232a`

</details>

## Internal references

CR-683 (describe-environments-foreman-chooses), stacked on CR-681.
