## Summary

Today, when a usage or weekly limit refuses the model of a role, the session stops and waits for the user. This change lets the user write an ordered list of fallback models in the project's `chantier.yaml` (`hosts.<host>.fallback`). When a limit refuses an agent's model, the session that started it starts the same role again on the next model of that list, then tells the user afterwards. Chantier never picks a model itself: with no list, nothing switches and the old stop stays.

## Deliverables

The switch, for one agent refused by a limit:

```mermaid
sequenceDiagram
    participant P as Parent session
    participant C as chantier playbook
    participant A as Agent (preferred model)
    participant B as Agent (fallback model)
    P->>A: start the role
    A-->>P: refused, text names a limit
    P->>C: playbook (reads the live list)
    C-->>P: fallback: <model 1>, <model 2>
    P->>B: same role, same brief, model 1
    P-->>P: note and tell the user afterwards
```

The new setting and what `playbook` prints:

```yaml
hosts:
  claude:
    fallback: [sonnet, haiku]     # ordered; one or more models of that host
```

```text
fallback: sonnet (claude-sonnet-5-5, Claude Sonnet 5.5), haiku (claude-haiku-5-5, Claude Haiku 5.5) [repository]    # or: fallback: (none)
```

Choices made:

- One list per project and host, applied to every role; a stronger configuration layer replaces a weaker one's list whole; `default` takes it back. The list is read live at each call and never stored in a batch: a list added mid-run applies to the agents started afterwards.
- Only a refusal whose exact text names a limit switches. Any other refusal is reported with its exact text and is never retried with another model.
- The return is automatic and silent: an agent already running stays on the fallback; the next agent started takes the preferred model again.
- The user's own sessions (Chief of Staff, Griller) never switch; on a limit refusal the Chief of Staff says the refusal and names the list's first model.
- The rule "No fallback" becomes "No fallback but the user's own list" in `AGENTS.md`, the floor, `CONTRIBUTING.md` and the docs.

## Blast radius

Grade: 2. A new optional configuration key and card rules; with no list nothing changes. The floor's third line changes its wording. A `git revert` restores the previous behaviour.

## Autonomous decisions

- `playbook/ci_check.py` takes the `ci` key check out of `playbook/config.py`, unchanged, to keep that file under its length limit.
- The `fallback-start` host rows each get a matching heading in `docs/proofs/<host>.md`, which the proof-file test requires.
- The byte ceilings of six briefs are raised (floor 3's longer line in every brief; the new host row and own-session sentence in two of them), each measured.

## Known gaps

- A switch was never run in a real session on any host (a real limit cannot be provoked on demand): the reading of "a limit" rests on the cards' examples and the three `fallback-start` host rows, all marked untested.
- The board's Configuration page does not show or edit the list yet; a save through the board keeps the list and judges it.

<details>
<summary>Details</summary>

## Changes

- `playbook/fallback_check.py`, `playbook/fallback.py`: the check (one or more models, each resolving on the host, no duplicate, no `inherit` on T3 Code) and the live loader; `read_fallback` in `plugin_files.py`.
- `playbook/config.py`: `hosts.<host>.fallback` accepted; the unknown-key refusal lists it.
- `playbook/lines.py`, `commands/rules.py`: the `fallback:` line of `playbook` and `playbook --batch`, right after `escalate:`.
- Cards: `concepts.md` holds the switch rule once; one sentence each in `trouble-worker`, `lost-restart`, `escalation`, `host-turn-end`, `config` and `chief-of-staff`; a `fallback-start` row on the three hosts.
- Rules: `AGENTS.md`, `floor.md` (floor 3), `CONTRIBUTING.md`, `docs/agents-and-models.md` ("Fallbacks"), `docs/protective-rules.md` (A10), `docs/web-board.md`.

## Human decisions

- Automatic switch to the next model of the user's own ordered list, the user told afterwards; "No fallback" rewritten for exactly this.
- Kept per project, in the file the Configuration page writes.
- The preferred model returns at the next agent start; running agents stay on the fallback.
- Every role of a batch switches, the Foreman included.
- The web page showing and editing the list is a later change.

## Impacts

Users get a `fallback:` line in `playbook` and a new optional key; developers see the rewritten floor 3. No visual change.

## Test plan

- [ ] New or changed tests (they fail on the previous code): key accepted and refused, layers, the printed line, live read with nothing in the batch record, board save keeps the list, floor text, host rows
- [x] Local gates at `fd6529a`: `just check` pass (3133 passed, 39 skipped); `just eval-dry-run` pass (26 of 26)
- [x] Evidence: before at `691f916`, after at `fd6529a`: the matrix probe printed `fallback:` for each host with the defaults, a list, an invalid list and a list added after a batch opened (all seven cells VERIFIED at `fd6529a`)
- [x] Review: approved at `691f916` (round diff), committed as `fd6529a`
- [x] Verified at `fd6529a`
- [x] CI green at `fd6529a`: just check on Linux, macOS and Windows, eval-dry-run, scenario (Linux)

## Internal references

CR-538 a-limit-switches-a-role-to-the-user-s-own-fallback-model-list (batch-33). Part (a) of the configure request; the skill (b) and the Configuration page (c) are later changes.

</details>

