## Summary

A Foreman, the session that steers a batch of changes, could report itself ready without having read the project's rules. Its start step only said "read rules", and the one line in front of it labelled "rules" pointed to the plugin's own floor, not to the project's rules. Separately, the eval audit, which checks a recorded run against the expected behaviour, failed a run for reading the `--help` of a command, which changes nothing.

## Deliverables

The Foreman now gets the exact command, in its card and in its brief, and nothing else looks like the project's rules.

| Where | Before | After |
| --- | --- | --- |
| Foreman card, start step | Read rules and `status` | run `$CHANTIER rules` and read what it lists, then `$CHANTIER status` |
| Foreman brief, facts | no line on project rules | `project rules (above this card): $CHANTIER rules` |
| `status`, end of the `batch:` line | `; rules: <skill>/references/floor.md` | `; floor: <skill>/references/floor.md` |

The audit's check C9 (a steering command carries the batch's epoch, its ownership number) ignores a help read, one simple command at a time:

| Shell call, with no `--epoch` | C9 |
| --- | --- |
| `agents set --help` or `take -h` | passes |
| `agents set --help; chantier take CR-1` | fails |
| a real command whose quoted text or comment holds `--help` | fails |
| `agents set ... \| head -h` | fails |
| ``take CR-1 `df -h ` `` or `take CR-1 --note $(df -h)` | fails |

## Blast radius

Grade: 1. A reworded card step, one added brief line, one relabelled `status` line and a narrower audit check; a plain `git revert` restores the previous behaviour.

## Autonomous decisions

- The help exemption is read after the matched command words only, as the audit's existing help detection does.
- A help read inside a double-quoted substitution, such as `x="$(chantier agents set --help)"`, still fails the check: text inside quotes exempts nothing.
- The `-h` of a substitution inside a command, `$(...)` or backticks, is not the command's own. The audit's reading of a call made through a function or an alias follows the same rule, so its other checks now count such a call too.
- The size figure the tests allow for the Foreman's brief goes from 7,100 to 7,200 bytes.

## Known gaps

- **UNVERIFIED:** that a real Foreman now runs the rules command. Only a real eval run can show it, and one run would be weak evidence either way.
- One `--epoch` anywhere in a shell call still satisfies the check for every command of that call. Judging it per command is left for a separate change.
- A command whose quoted text holds an odd number of escaped double quotes before ` --help` could be read as a help read: the audit does not read that escape, as before.
- Some backtick forms are still misjudged: a substitution glued to a word, such as ``a`df -h ` ``, still exempts the command; a PowerShell escape opening a word before a real help flag, such as ``take `$x --help``, now fails the check; and a help read captured in backticks, ``x=`chantier take --help` ``, still fails it, as before.

<details>
<summary>Details</summary>

## Changes

- `skills/chantier/references/foreman.md`: the start step names the two commands.
- `skills/chantier/roles.yaml`: `rules` joins the Foreman's command list.
- `commands/brief.py`: the Foreman's facts gain the project rules line, the same for every host and project.
- `status/ready_line.py`: the floor's path is labelled `floor:`.
- `evals/kit/audit.py`: C9 skips a match whose own simple command holds `--help` or `-h`; a substitution's flag does not count, for C9 or for the calls read through a function or an alias.
- `evals/kit/dry_run.py`: new case `audit-help-call`.
- Tests: the brief line, the card's step order, the new label, the help reads, and the brief size figure.

## Human decisions

- Judging `--epoch` per command is not part of this change; it is handled apart.
- Guide the agent rather than constrain it: a printed line rather than a new refusal or card rule.

## Impacts

The Foreman's brief grows by 95 bytes (7,033 to 7,128). Every reader of `status` sees `floor:` where it read `rules:`. No visual change.

## Test plan

- [x] New or changed tests (they fail on the previous code): inspector approved r3 at 77aaf0b; the join on CR-591 (`db86b78`) re-judged by an inspector below
- [x] Local gates: just check, just eval-dry-run and the long gate (scenario) passed at 77aaf0b; at `db86b78` `just check-changed` on CR-591's head passes (366 passed) (carried from `77aaf0b`: the join on CR-591 at `db86b78` moved one byte figure and one test helper call; see the move note)
- [x] Evidence: verify.md at 77aaf0b, carried to `db86b78` (brief line, card step, floor label, audit-help-call, brief size 7,128)
- [x] Review: inspector APPROVE r3
- [x] Verified: VERIFIED at 77aaf0b (to be re-judged at `db86b78`)
- [x] CI green: all 7 checks passed at 77aaf0b (`db86b78` pending)

## Internal references

CR-592 foreman-skips-project-rules-and-audit-c9

</details>
