## Summary

A session no longer works out by itself how to run chantier. Each skill carried a paragraph of about 2.3 KB that explained the dev and plugin modes, and the agent applied it by reading. The launcher `skills/chantier/scripts/chantier.py`, shipped since v0.19.0, already decides the mode in code. The skills now call it at the session's start and use the line it prints.

The gain is first that the mode comes from code, then less text at each skill load, in every project.

## Deliverables

- The six skills (`chantier`, `chief-of-staff`, `configure`, `griller`, `researcher`, `status`) hold one identical, shorter paragraph: run the launcher with `--print` and carry the printed line as `$CHANTIER`; the steering session (the one that runs a batch) runs `--sync` once before it. Each `SKILL.md` is 1214 or 1215 bytes smaller.
- The launcher takes `--print` and `--sync` before or after `--project`, so a session that writes the two in the other order is not stopped by a usage error.
- `sync-checkout.md` replaces its four manual steps with one `--sync` call and a next step for each result.
- One new allow rule for the launcher, in Bash and PowerShell forms. It is written to the user's settings only on their yes. The launcher runs any chantier subcommand, so the rule lets through what the `$CHANTIER` rule already does, plus the dev mode's sync.
- The permissions check (P10) names that rule, says `uv run --script * *` is replaced by it, and names a stale launcher rule.

Size of each `SKILL.md` in bytes, line endings counted as LF:

| Skill | Before | After |
| --- | --- | --- |
| `chantier` | 4003 | 2788 |
| `chief-of-staff` | 4640 | 3425 |
| `configure` | 3203 | 1988 |
| `griller` | 3186 | 1972 |
| `researcher` | 3361 | 2147 |
| `status` | 3611 | 2396 |

The rules of `sync-checkout.md` that stay, with their line before and after:

| Rule | Before | After |
| --- | --- | --- |
| Sync moments; at an eval's launch a pending or failed sync means the operator does not start | 3 | 3 |
| Never stop or kill a process and ask no one to; go on unsynced and say the sync is pending | 11 | 12 |
| A held sync that fails with os error 32 is pending, not a failure | 11 | 12 |
| A holder is waited on by a retry at each next turn but a reload | 11 | 12 |
| Holder line format | 11 | 12 |
| The 3-minute line | 13 | 15 |
| The web board's stop command is run by the user only | 13 | 15 |
| The offer to stop the session's own board and watcher, with its conditions and cost | 13 | 15 |
| No offer with another holder or a gate; no third line; after a no, not asked again | 15 | 17 |
| Stop by the host's stop, never by PID; restart the board and watcher after it | 15 | 17 |
| What an ordinary failure means at each moment | 17 | 19 |
| The host row `name-env-holders`, now read for the offer only | 7 | 15 |

## Blast radius

How every skill starts the CLI changes, so a fault would stop sessions at their start. A plain `git revert` restores the previous text; a user who accepted the new rule keeps it until they remove it.

Grade: 2

## Autonomous decisions

- Only the steering session runs `--sync`; the others run `--print` only, which keeps the existing rule.
- The `AGENTS.md` text named by the specification had moved to `CONSTITUTION.md`, so it is edited there.

## Known gaps

- **UNVERIFIED:** how Claude Code, auto mode included, matches the new quoted rule.
- Sessions whose project sat inside another project's planning folder, a test-setup placement, sometimes passed that enclosing project with `--project`.
- Copilot and T3 Code sessions were not run; they get the same skill text.
- The two `uv sync` allow rules stay. No skill makes an agent type either command any more; the `--check` one is still typed before an eval's launch and audit, the other covers a sync typed by hand.

<details>
<summary>Details</summary>

## Changes

- `skills/*/SKILL.md`, `references/sync-checkout.md`, `references/topics/reload.md` (a reload runs no `--sync`).
- `commands/allow_samples.py` and `commands/permissions.py`: the launcher rule rows and the stale-rule check.
- `references/hosts/claude-code.md`, `references/topics/host-allow-broad.md`, `docs/proofs/claude-code.md`.
- `CONSTITUTION.md` and `CONTRIBUTING.md`; `docs/protective-rules.md` (quotes only).
- `scenario/run_scenario.py` and the tests. `launcher.py` finds its own flag among the root options that precede a command; a command's own flag or an option's value is passed on unchanged.

## Human decisions

- One new allow rule for the launcher is accepted, written only on the user's yes.
- The launcher accepts `--project` before or after its flag, a change added to the planned scope.

## Impacts

- A steering session's first start after the update meets two permission prompts, any other session one, until the rule is accepted. A missing rule does not stop the session.
- A session that lost the printed line runs `--print` again; it writes nothing.

## Commands a new session runs

At `05ae198`, up to the first `$CHANTIER` command, with `<L>` = `uv run --script "<plugin root>/skills/chantier/scripts/chantier.py"`. Most sessions in a planning surface wrote `--project` before the flag, which the launcher now accepts.

- Chief of Staff, planning surface: `<L> --project "<folder>" --sync`, `<L> --project "<folder>" --print`, `$CHANTIER brief chief-of-staff`.
- Griller, planning surface: `<L> --project "<folder>" --print`, `$CHANTIER brief griller`.
- No planning surface: `<L> --sync` (Chief of Staff only), `<L> --print`, `$CHANTIER brief <role>`.

## Test plan

- [x] New or changed tests (they fail on the previous code)
- [x] Local gates: None: the PR's CI is the pre-push gate
- [x] Evidence: before at `e24a548` (`--project` first gave a usage error), after at `05ae198`
- [x] Review: approved at `05ae198` (carried from `677a1b7`)
- [x] Verified at `05ae198`
- [x] CI green at `05ae198`

</details>

## Internal references

- CR-688 "The skills run the CLI through the launcher".
