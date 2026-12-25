## Summary

A session no longer works out by itself how to run chantier. Each skill carried a paragraph of about 2.3 KB that explained the dev and plugin modes, and the agent applied it by reading. The launcher `skills/chantier/scripts/chantier.py`, shipped since v0.19.0, already decides the mode in code. The skills now call it at the session's start and use the line it prints.

The gain is first that the mode comes from code, then less text at each skill load, in every project.

## Deliverables

- The six skills (`chantier`, `chief-of-staff`, `configure`, `griller`, `researcher`, `status`) hold one identical, shorter paragraph: run the launcher with `--print` and carry the printed line as `$CHANTIER`; the steering session runs `--sync` once before it. Each `SKILL.md` is 1353 or 1354 bytes smaller.
- `sync-checkout.md` replaces its four manual steps with one `--sync` call and a next step for each result.
- One new allow rule for the launcher, in Bash and PowerShell forms. It is written to the user's settings only on their yes. The launcher runs any chantier subcommand, so the rule lets through what the `$CHANTIER` rule already does, plus the dev mode's sync.
- The permissions check (P10) names that rule, says `uv run --script * *` is replaced by it, and names a stale launcher rule.

## Blast radius

How every skill starts the CLI changes, so a fault would stop sessions at their start. A plain `git revert` restores the previous text; a user who accepted the new rule keeps it until they remove it.

Grade: 2

## Autonomous decisions

- Only the steering session runs `--sync`; the others run `--print` only, which keeps the existing rule.
- The `AGENTS.md` text named by the specification had moved to `CONSTITUTION.md`, so it is edited there.

## Known gaps

- **UNVERIFIED:** no new Claude Code session was started on this head, so the new skill text has not been run by a session from its start.
- **UNVERIFIED:** how Claude Code, auto mode included, matches the new quoted rule.
- Copilot and T3 Code sessions were not run; they get the same skill text.
- The two `uv sync` allow rules stay, although no skill makes an agent type that command any more.

<details>
<summary>Details</summary>

## Changes

- `skills/*/SKILL.md`, `references/sync-checkout.md`, `references/topics/reload.md` (a reload runs no `--sync`).
- `commands/allow_samples.py` and `commands/permissions.py`: the launcher rule rows and the stale-rule check.
- `references/hosts/claude-code.md`, `references/topics/host-allow-broad.md`, `docs/proofs/claude-code.md`.
- `CONSTITUTION.md`, `CONTRIBUTING.md`, `docs/protective-rules.md` (quotes only).
- `scenario/run_scenario.py` and the tests. `launcher.py` changes in docstrings only.

## Human decisions

- One new allow rule for the launcher is accepted, written only on the user's yes.

## Impacts

- A steering session's first start after the update meets two permission prompts, any other session one, until the rule is accepted. A missing rule does not stop the session.
- A session that lost the printed line runs `--print` again; it writes nothing.

## Test plan

- [ ] New or changed tests (they fail on the previous code)
- [ ] Local gates
- [ ] Evidence
- [ ] Review
- [ ] Verified
- [ ] CI green

</details>

## Internal references

- CR-688 "The skills run the CLI through the launcher".
