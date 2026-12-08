## Summary

The Foreman, the session that runs a batch of change requests, had no configured model: a loosely worded sentence could start it on a far costlier one. It now has a configured model (Sonnet 5.5, effort medium), shown by `chantier playbook`, and the agents' cards forbid starting anything on another model without an explicit yes from the user.

## Issues References

Closes #582

## Deliverables

`foreman` is now a configured role that is a session, not an agent: only `model` and `effort`, no agent file.

| Host | Foreman before | `foreman:` line now, shipped default |
| --- | --- | --- |
| Claude Code | written in the host's start instruction | `model=sonnet (claude-sonnet-5-5, Claude Sonnet 5.5) effort=medium` |
| T3 Code | optional, no rule | `model=claude-sonnet-5-5 (claude-sonnet-5-5, claude-sonnet-5-5) effort=medium` |
| Copilot | Claude Opus 5.5 | `model=claude-sonnet-5.5 (claude-sonnet-5.5, Claude Sonnet 5.5)` |

```yaml
hosts:
  t3code:
    roles:
      foreman:
        model: claudeAgent/claude-opus-5-5  # agent, escalation, skills, tools are refused
        effort: low
```

The web board's Models tab shows a `foreman` row whose model is editable, with no agent and no escalation field.

## Blast radius

- **1**: local and isolated; a plain `git revert` restores the previous behaviour.
- **2**: several features or shared code; revert is possible but needs checks or follow-ups.
- **3**: wide impact (data, formats, CI, release, public API); rollback is complex or partial.

Grade: 2. It touches the configuration readers, the board's configuration view and the shipped cards. A `chantier.yaml` that sets `hosts.<host>.roles.foreman` is refused by an older version, so a revert needs that key removed.

## Autonomous decisions

- On T3 Code a bare model id means the Claude provider, so the shipped default has one reading.
- The T3 Code start instruction is marked `untested` again: no real start with the new parameters was seen.
- A stopped Foreman session that ran another model is not reused; a new one is started.
- The unknown-role refusal now says "roles" rather than "agents", since its list holds `foreman`.
- `docs/hosts.md`, the host proof notes and the Claude Code tutorial are updated too, as their sentences were no longer true.
- The quiz of the evaluation kit reads the Foreman as a role with a shipped model.

## Known gaps

- **UNVERIFIED:** that a real Foreman start takes the model and effort passed, on any host; the Claude Code short name `sonnet` at a session start is not proved either.
- **UNVERIFIED:** that the Chief of Staff (the session that talks with the user and starts the Foreman) follows the card rule; by decision the CLI checks nothing.
- A batch opened before this change recorded no Foreman effort: `chantier playbook --batch` prints the model only, so a restart there passes no effort instead of medium.
- The instructions for the specification review (an unchanged card) still let "a user's word" pick another model for one run, which is looser than the new ask-first rule; aligning that sentence would close it.
- No screenshot of the new Models tab row is in this description; it was captured locally only.
- On a T3 Code with no Claude provider, the Foreman does not start until the user sets `hosts.t3code.roles.foreman.model`.
- On T3 Code, with `model: inherit`, whether a configured effort can be passed at the start is not stated or tried.

<details>
<summary>Details</summary>

## Changes

- `config/chantier.defaults.yml`: a `foreman` entry for each host.
- `skills/chantier/roles.yaml` marks which roles are sessions with a configurable model; the configuration readers add them, the agent lists do not.
- `chantier playbook`, with or without `--batch`, prints the `foreman:` line; the team lines given to a Driver (the agent that delivers one change request) are unchanged.
- Board: the `foreman` row of the Models tab; a save writes the key and its journal line.
- Cards and host instructions: the Foreman's start takes the printed line, and the rule "no other model without your yes".
- Documentation and the evaluation kit follow.

## Human decisions

- The Foreman's default model is Sonnet 5.5 at effort medium, configurable like the other roles, on every host, Copilot included.
- Any agent or session on a model other than the configured one needs an explicit yes to a question naming the role, the model and the effect on cost. What the user wrote (configuration, escalation, fallback list) already counts.
- No CLI check: a strict rule in the Chief of Staff's card.
- The shipped escalation models stay automatic.
- Nothing changes for the Foreman's context size.

## Impacts

On Copilot the Foreman moves from Opus 5.5 to Sonnet 5.5. On T3 Code the Foreman no longer inherits a model. No screenshot is attached to this description; the Models tab was captured locally and matches the view's data.

## Test plan

- [x] New or changed tests (they fail on the previous code)
- [x] Local gates at `82429e9`: `just check`, `just eval-dry-run` and `just scenario` pass (Windows)
- [x] Evidence: after at `82429e9`, the `foreman:` line per host, shipped default and configured; no before capture, the previous version printed no such line
- [x] Review: approved at `82429e9`
- [x] Verified at `82429e9`: the host and configuration cases, the refused keys, the Models tab as drawn; not a real Foreman start (see Known gaps)
- [x] CI green at `82429e9`: `just check` (Linux, macOS, Windows), `just eval-dry-run` and `just scenario` (Linux)

## Internal references

CR-581 foreman-model-without-asking

Not uploaded, kept with the work files: `evidence/models-tab-foreman-row.png` (the Models tab) and `evidence/playbook-foreman-lines.log`.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

</details>
