## Summary

On T3 Code, the host instructions gave one way to start both a Driver (the agent that takes one change to a pull request) and its workers (coder, inspector, verifier and others): `delegate_task`, which opens a full T3 thread. Every Driver seen starting workers as threads had read this line (others read it and still started them natively), and a worker thread costs about twice as much as a native subagent. The instructions now tell the two apart: Drivers stay threads, workers are native `Agent` subagents.

## Deliverables

```mermaid
flowchart LR
  S[steering session] -- delegate_task --> D["Driver (T3 thread)"]
  D -- "Agent, subagent_type chantier:&lt;role&gt;" --> W["worker (native subagent)"]
  D -- "delegate_task, only when Agent cannot run the model" --> T["worker (T3 thread)"]
```

| worker's configured model | before | after |
| --- | --- | --- |
| none, or `inherit` | thread on the parent's model | native, on the agent file's model |
| an alias `Agent` lists, or an id the tool's or the session's model list names for one | thread | native, `model` passed |
| another provider's, or an id no listed alias names | thread | thread, with that model, said in the Driver's note |

## Blast radius

Instruction data for one host, its docs and one test; no CLI code. A plain `git revert` restores the previous behaviour.

Grade: 1

## Autonomous decisions

- With no configured model or `inherit`, a worker now runs its agent file's model, not the parent's: the native tool has no "inherit the parent" for a plugin agent, and the instructions say so.
- A model of the same provider that no native alias names exactly starts the worker as a thread with that model, rather than running another version of it.
- A Driver on a provider with no `chantier:<role>` agent type uses that provider's own subagent tool with the same prompt, else a thread, and says which.
- Where an alias's exact version is not shown by a model list, no alias is passed: the instructions fix no alias-to-version table.
- Workers are native subagents wherever the host has one.
- Where a needed setting (a model, an effort) has no native means, the instructions say which wins, never silently.
- How Drivers themselves are started is not part of this change.
- The native way is marked proved only for the two starts that were made; the other paths are marked or described as not tried.

## Known gaps

- The scenario suite was not run on Windows for this change: it runs once, on the top of the stack of changes it belongs to.
- The agents-and-models page names Drivers and workers on T3 Code but no longer says that the specification writer, specification critic and retrospective critic still start as threads, as their own instructions say.
- Not tried for real on this host: a generic worker (its `general-purpose` type included), a Driver on a provider other than Claude, the model-list rule for aliases, another provider's model, an id no alias names, the `sonnet`, `haiku` and `fable` aliases, an explicit `inherit`, a worker's fallback model, an agent the user named (passed as printed), and a `<provider>/<model>` setting of the parent's own provider.
- That `opus` names `claude-opus-5-5` rests on one start's transcript, not on a read of the alias table.
- **UNVERIFIED:** that a Driver reading the new instructions picks the native start. The native starts recorded were made before the new instructions were written; the cost evaluation that ends this series of changes is what will show it.

<details>
<summary>Details</summary>

## Changes

- `skills/chantier/references/hosts/t3code.json`: the `start-driver` row splits Driver and worker, with an `Agent` way and a `delegate_task` way; `model-at-start`, `start-generic-agent`, `fallback-start`, `agent-ids`, `models` and `end-turn-background` follow; `models` now also says how a worker's `<provider>/<model>` on the parent's own provider is passed.
- `skills/chantier/references/topics/host-sessions-t3code.md`, `docs/hosts.md`, `docs/agents-and-models.md`: the same split.
- `docs/proofs/t3code.md`: the two native starts, and what was not tried.
- `skills/chantier/scripts/cli/tests/test_host_rows.py`: one test of the T3 Code start rows.

## Human decisions

- Stop starting workers as full threads, one of the cost-study changes chosen to lower cost.

## Impacts

Workers on T3 Code run as native subagents and, unless a model is configured, on their agent file's model. No visual change.

## Test plan

- [x] New or changed tests (they fail on the previous code): one test of the T3 Code start rows, at `4c771a7`
- [x] Local gates at `4c771a7`: `just check` pass (3773 passed, 39 skipped), Windows
- [x] Evidence: before, at `181d203`, one delivery had read the single `delegate_task` instruction before each of its worker threads; after, the host's proof notes at `4c771a7` record two native worker starts made on 2026-12-03, before the new instructions were written: they show only that the native start works. Those notes also record an earlier start (2026-12-01, before this change) showing which model a worker runs when none is named
- [x] Review: approved at `4c771a7` (carried from `e5cc027`)
- [x] Verified at `4c771a7` (carried from `27e32e2`)
- [x] CI green at `4c771a7`

## Internal references

CR-575 never-start-a-worker-as-a-full-thread

</details>
