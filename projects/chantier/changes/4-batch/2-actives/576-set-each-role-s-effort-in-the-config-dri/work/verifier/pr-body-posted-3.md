## Summary

The reasoning effort an agent runs at could not be set: it was whatever the host defaults to (`high` for the default Sonnet model on T3 Code). What an agent writes and re-reads is a large share of a run's cost. A role's effort is now a configuration key beside its model, per host, and the four Driver roles (the agents that take one change from specification to pull request) ship at `medium`.

## Deliverables

A new key, per role and per host:

```yaml
hosts:
  claude:
    roles:
      cr-driver:
        effort: default   # no effort passed: the host's own default
      coder:
        effort: low       # low | medium | high | xhigh | max
```

```text
cr-driver: agent=chantier:cr-driver model=(its file's) effort=medium
coder: agent=chantier:coder model=(its file's) effort=low [surface project] ...
```

```mermaid
flowchart LR
  D[chantier.defaults.yml] --> E[playbook/effort.py]
  U[user chantier.yaml layers] --> E
  E --> L[playbook and team lines]
  E --> R[batch record, frozen at opening]
  E --> G[board Griller: claude -p --effort]
  L --> H[host row effort-at-start: how the parent applies it]
```

| Host | A role's effort | A Driver's worker with no effort of its own |
| --- | --- | --- |
| Claude Code | the `Agent` tool's `effort` | passed `medium` |
| T3 Code | `delegate_task` `target.options`, or `Agent`'s `effort` | passed `high` |
| Copilot | refused by the configuration check, in one line | none |

Each worker's effort is printed in what a Driver reads before starting it, the host's default included:

```text
Team: coder effort=high escalation=…; …; other workers effort=high
Team: the plugin's agents, effort=high
```

This was added because in evaluation run 9 ([#578](https://github.com/gsemet/chantier/pull/578), finding 1) 4 of 6 change Drivers never read the host's instruction for it and passed no effort: 28 of 36 workers ran at `medium` instead of `high`. A role with its own effort keeps it; Copilot, and a batch opened before the key, print none. The evaluation's cost scorecard gains a `worker-effort` target that compares each worker's effort with the host's value; like the Driver target, it fails no run.

The same run showed reviewers asking `help pr-template`, which is not a help topic (6 refusals): the three links with that text now read as the file `pr-template.md`.

A worker inherits its Driver's effort on Claude Code and on T3 Code (seen in real runs before the change, below), so lowering the Drivers would silently have lowered their reviewers. That is why a Driver now passes each worker an effort explicitly.

| Real run, no effort passed to the worker | Parent | Worker |
| --- | --- | --- |
| Claude Code, session at `high`, subagent at `medium` | `medium` | `medium` |
| Claude Code, session at `high`, subagent at `low` | `low` | `low` |
| Claude Code, no effort anywhere | `medium` | `medium` |
| T3 Code, delegated task at `medium` (model default `high`) | `medium` | `medium` |

Transcripts read (`<session>` is `~/.claude/projects/<project>/<session id>`), each line holding the `"effort"` field:

- `e4bc3800-…`: `subagents/agent-aa8eb946f97252856.jsonl:14` (parent), `subagents/agent-afaeafdb4d8757a7d.jsonl:14` (worker).
- `e69a87b3-…`: `subagents/agent-a658e34284c839d56.jsonl:14` (parent), `subagents/agent-ad457d5db8400a4c0.jsonl:14` (worker).
- `3e7f04f5-…`: the session's `.jsonl:22`, `subagents/agent-a60ac306d5eb0951f.jsonl:14`.
- `922b86e2-…` (T3 Code): `subagents/agent-ac38050106a2e997f.jsonl:14` (worker, `medium`).

## Blast radius

Grade: 2

Every Driver start changes, and so does the effort its workers are given. Rolling back is a plain revert; a user can also set `effort: default` per role. A batch already open keeps no effort.

## Autonomous decisions

- Only the four Driver roles ship an effort; reviewers and every other role keep the host's default.
- The key is per role and per host, overridable by the project's file, set by the configuration chat; the web board is out of scope.
- It is applied on every host that has a means, and said in one line where it has none, never by switching model or agent. Copilot stays refused.
- Escalation and fallback keep their meaning; an escalated model keeps the role's effort.
- A Driver must not silently lower its workers.
- `effort: default` on a role gives no effort, even over the shipped `medium`; resetting a whole role or all roles brings the shipped value back, as for the escalation model.
- A batch opened before this change gets no effort: there is no fallback to the shipped values.
- The `Team:` line does not name each unconfigured worker: one `other workers effort=…` clause covers them, to keep what agents read small.
- The web board's Griller run receives a set effort (`claude -p --effort`), so the key is never silently ignored.
- A child started by T3 Code's `delegate_task`, of any role, gets the effort in `target.options`, not only a Driver.

## Known gaps

- **UNVERIFIED:** that, with the effort now printed, Drivers pass it to every worker and reviewers keep the default; no evaluation run since the change. The new host rows stay marked untested until a run reads the transcripts.
- **UNVERIFIED:** that the new link text stops the `help pr-template` requests.
- A project's own review step is not a role: no effort is printed for it.
- **UNVERIFIED:** the five accepted values against each host. T3 Code also lists `ultrathink`, which the check refuses.
- On T3 Code a Driver passes `high` to a worker with no effort of its own, also for a model whose listed default is `medium` (an escalated Claude Opus 5.5): one value per host is recorded.
- The time budget of the test suite is not established: the tests of the final code ran in 188 s on the machine used, and the previous code was not timed.
- The long scenario was not run on Windows at `302a676` (it passed there at `71600ca`); the pipeline's Ubuntu scenario job covers it.
- The web board's Configuration page neither shows nor edits `effort`, and does not show Copilot's refusal.
- On Copilot, the test's check of `handoff` is weaker than its check of the brief: it would not catch an effort printed in another form.
- Some help topics for starting the demo explorer, the specification agents and the retro critic still say "agent and model" and no effort: an effort set on those roles may not be passed.

<details>
<summary>Details</summary>

## Changes

- `playbook/effort.py` (new) and `plugin_effort.py` (new): the five values, the refusal on a host that cannot apply one, the effective map (shipped defaults, then the user's files).
- `playbook/config.py`, `models.py`, `layers.py`, `lines.py`; `commands/opening.py` and `core/records.py` freeze the effort with the batch; `commands/brief.py`, `driver.py`, `facts.py`, `rules.py` print it.
- `board/griller_host.py`: `--effort` on the Griller's run; `AGENTS.md` says so.
- `config/chantier.defaults.yml`: `effort: medium` on the four Drivers, Claude Code and T3 Code.
- Host rows: a new `effort-at-start` row for each host, the start rows reworded, proof-file headings. `concepts.md`, `configure.md`, `topics/config.md`, `docs/agents-and-models.md`.
- The cards that start agents (`foreman.md`, `stack-driver.md`, `chief-of-staff.md`, `topics/cr-workers.md`) say how the effort is passed; `roles.yaml` lists the new row in the briefs that need it.
- Tests: shipped defaults, accepted and refused values, printed lines and the frozen record, a board save keeping an `effort` line, the Griller's `--effort`.
- `playbook/lines.py`, `driver_prompt.py`: the worker effort on the `Team:` and `team:` lines; `evals/kit`: the `worker-effort` target.
- Tests of the `Team:` line through `take`, `brief` and `handoff` on the three hosts, and the `worker-effort` target's values checked against the code's.
- The size budgets of the Stack Driver's and Chief of Staff's start briefs rise by 100 bytes each (the new host row's name and the effort wording).

## Human decisions

- Effort is settable in the configuration and Drivers run at `medium`.

## Impacts

Users see `effort=` in the playbook and can set it per role. Drivers write less per step; a run may take longer. No visual change.

## Test plan

- [x] New and changed tests of the key, its refusals, the printed lines, the frozen record and the Griller's flag
- [x] Local gates at `302a676`: `just check` (3803 passed, 39 skipped), `just eval-dry-run` (35 of 35 cases)
- [x] Evidence: `playbook` output, before at `1e2d475`, after at `71600ca` (the `playbook` command is untouched since): no effort before; after, `effort=medium` on the four Driver lines only; a set, reset and refused value as described
- [x] Review: approved at `302a676`
- [x] Verified at `302a676`: the `Team:` line per host with and without a configured team, a batch without effort, the three links; what is not proven is under Known gaps
- [x] CI green at `302a676`: `just check` (Linux, macOS, Windows), `just eval-dry-run`, `just scenario` (Ubuntu)

## Internal references

- CR-576 effort. Evidence: `evidence/effort-inheritance.md`, `evidence/playbook-before-after.txt`.
</details>

