## Summary

Setting up chantier for your harness meant editing `chantier.yaml` by hand: which model each role runs, and which model takes over when a limit refuses the preferred one. A new skill, `/chantier:configure`, does it by questions in the chat. It reads what the host offers, asks which roles' models to change and which one or two fallback models to keep, recommends, restates every change, and writes the project's `chantier.yaml` only after your yes. It adds no CLI command: the session edits the file itself, then shows `playbook`.

## Deliverables

The skill is thin and loads one card; the card tells the session what to read, what to ask, and what to write:

```mermaid
flowchart TD
    A["/chantier:configure<br/>skills/configure/SKILL.md"] --> B["references/configure.md"]
    B --> C["playbook<br/>(host, roles, fallback line)"]
    B --> D["host models<br/>(what the host offers)"]
    B --> E["host ask-questions<br/>(how to ask)"]
    C --> F["questions: models, fallbacks"]
    D --> F
    E --> F
    F --> G["restatement + the user's yes"]
    G --> H["edit chantier.yaml<br/>hosts.&lt;host&gt;.roles.&lt;role&gt;.model<br/>hosts.&lt;host&gt;.fallback"]
    H --> I["playbook again + when it applies"]
```

What a user sees in the chat, in order: which roles change (recommended: none), the model of each role named, the fallback list (recommended: two models, the first from another model or provider than the preferred ones), one restatement of every change with the file it goes to, then, after the yes, the changed `playbook` lines and when each change applies: a model from the next batch, the fallback list for every agent started from now on.

The host rows now give the session real data to recommend from, with no new command:

| Host | `models` row before | `models` row after |
|---|---|---|
| Claude Code | the roles' defaults only | also the accepted identifiers `claude-opus-5-5`, `claude-sonnet-5-5`, `claude-haiku-5-5` |
| Copilot | the catalogue's rule and `just copilot-models` | the shipped catalogue `playbook/copilot-models.json` (id, name, status, plans) |
| T3 Code | names `orchestrator_capabilities` | unchanged |

The skills are now five (`chantier`, `chief-of-staff`, `configure`, `griller`, `status`) everywhere they are listed or counted: the Copilot manifest, the T3 Code install script, the version stamp, the three hosts' `skills` rows, the README, the tutorial, the host and contributor docs.

## Blast radius

Grade: **1**. A new skill and card, host-row text, doc counts and tests; no CLI code, hook or type changes. A plain `git revert` restores the four skills.

## Autonomous decisions

- The T3 Code `skills` row goes from `proved` to `untested`: it was proved for four skills, and no T3 Code thread has listed the fifth. (The default taken for the specification's open question.)
- Host-row data, not a CLI listing: `host models` prints no list, so the Claude Code and Copilot rows gain one data line each, and no command is added.
- The Copilot `models` row had no room for a line, so the catalogue line replaced the `just copilot-models` mention (a user of the plugin may not have that recipe) and the model-policy and defaults lines were merged into one.
- The stamp and card tests live in `test_card_homes.py` rather than `test_plugin_files.py`, which would pass its 400-line cap.

## Known gaps

- No real run: the interview was never run in a session on any host, since no automated way answers a host's question tool. The first real run on Claude Code, Copilot and T3 Code is the proof.
- The new `skills` row of T3 Code is `untested` until a T3 Code thread lists the fifth skill.
- The card's context-size step is dormant: the project's configuration carries no context setting today, so the card says there is nothing to set and moves on; only its wording is checked.
- The specification named `topics/host-configuration-t3code.md` for the T3 Code install step; no such card exists at this head, so nothing was edited there (the install step is in `hosts/t3code.json` and `docs/hosts.md`, both updated).
- The card does not say that a T3 Code session calls `orchestrator_capabilities` once per thread: a card names no host tool, so that stays in the T3 Code `models` row, read through `host models`.
- No screenshot: the CR board pane is not touched.
- **UNVERIFIED:** the card's behaviour in a live chat; the tests read the shipped files, not a session.

<details>
<summary>Details</summary>

## Changes

- New `skills/configure/SKILL.md` (thin: version stamp, launch paragraph, loads the card) and `skills/chantier/references/configure.md` (read first, ask, restate, write, show, when it applies).
- `skills/chantier/references/hosts/{claude-code,copilot,t3code}.json`: `models` rows (Claude Code, Copilot) and `skills` rows (all three).
- `.github/plugin/plugin.json`, `scripts/install_t3code_skills.py`, `justfile` comment, `scripts/version.py`: the fifth skill.
- `skills/chantier/SKILL.md`: the description names `/chantier:configure`.
- `README.md`, `docs/tutorial-claude-code.md`, `docs/hosts.md`, `docs/agents-and-models.md`, `CONTRIBUTING.md`: counts and one sentence each.
- `AGENTS.md`: the paragraph of what chantier writes names a configure session's own edit of the project's `chantier.yaml`, after the user's yes.
- Tests: `test_plugin_files.py`, `test_launch_modes.py`, `test_cli_stop.py`, `test_host_rows.py`, `test_card_homes.py`.

## Human decisions

- The command sets models, fallbacks and, when the configuration carries it, the context size, by questions in the chat with recommendations from what the host offers; not the batch limits.
- Recommend two fallback models, accept one or more.
- The switch to a fallback is automatic and the user is told afterwards.
- Preferences are kept per project, in the project's configuration file, the one the board's Configuration page writes.

## Impacts

Users get a chat way to set models and fallbacks; the plugin lists five skills. No visual change.

## Test plan

- [x] New or changed tests (they fail on the previous code): five skills listed, stamp of the new skill, card words, host rows, rules and docs counts; carried from `55f9b45`: conflict-resolved restack, patch unchanged except the `test_brief_bytes.py` edits, dropped as the base already carries its figures; the verifier's run at `a58ca18` over the CR's five test files, `test_brief_bytes.py` and `test_t3code_host.py` passes (149 passed)
- [ ] Local gates: `just check` pass at `6324ed0` (3283 passed, 39 skipped, the conflict-resolver's run on the first restack head, not the pushed head `a58ca18`); no `just check` recorded at `a58ca18`; carried from `55f9b45` (3138 passed, 39 skipped): the long gate is waived for this stack change
- [x] Evidence: after at `a58ca18` (the verifier re-judged the claims at the head: the move's patch, the skill and card, the card against `playbook` per host, the host rows and the five-skill ripple; the checked claims are in the verification record); no before: new skill
- [x] Review: the inspector approved the move `55f9b45..a58ca18` (per the verification record); carried from `fd6529a`: the round's approval, committed as `55f9b45`
- [ ] Verified: re-verification pending at `a58ca18` (the pass at `a58ca18` found this description inconsistent; refreshed here)
- [ ] CI green at `a58ca18`: `gh pr checks 516` read with `just check` on Ubuntu and Windows, `just eval-dry-run` and `just scenario` pass, `just check` on macOS pending

## Internal references

CR-540 a-chantier-configure-command-sets-models, part (b) of `chantier-configure`, after CR-538.

</details>
