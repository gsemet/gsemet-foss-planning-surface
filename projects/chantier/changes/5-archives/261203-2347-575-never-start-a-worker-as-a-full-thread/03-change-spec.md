# Never start a worker as a full thread

## Goal
On T3 Code a Driver's workers run as native subagents, not as full T3 threads: a thread costs about twice as much (cost study, 2026-12-03: run 8, 4 threads, $2.05; run 6, 13, $4.85).

## Cause
`skills/chantier/references/hosts/t3code.json`, row `start-driver` ("Start a Driver or a worker"), gives one means for both: `delegate_task`. A Driver that follows the row starts its worker as a thread. T3 Code's own instruction sends a child to its native tool when it uses the parent's provider and a model that tool offers. Before writing, confirm this from the transcripts of runs 6 and 8 (what each thread-started worker's Driver had read); say what they show.

## What changes
1. The `start-driver` row (no new capability) says two things apart:
   - a Driver, started by the steering session: `delegate_task`, as today;
   - a worker (coder, inspector, verifier, investigator, debugger, conflict resolver, demo explorer), started by a Driver: the host's native subagent tool (`Agent`, `subagent_type: "chantier:<role>"` or the agent `playbook` names, `run_in_background: false`, the brief's prompt passed unchanged), with its `model` parameter when `playbook` names a model that tool offers. `delegate_task` for a worker only when `playbook` names another provider's model, said in the Driver's note.
2. The other rows of that file that send a worker to `delegate_task` (`start-generic-agent`, `model-at-start`, `fallback-start`, resume or hand-back rows) say the same, where they apply to workers.
3. A card that tells how a worker is started on every host stays host-neutral; change one only where it would still send a T3 Code Driver to a thread.
4. The row's `mark` is `proved` only for what was tried for real; otherwise say what was not.
5. The eval's audit reads a native worker as before; no audit rule changes here.

## Decisions (`02-answers.md`)
Workers are native wherever the host has a native subagent; where a setting has no native means, the card says which wins, never silently; how Drivers are started is not this CR.

## Out of scope
How Drivers and the Foreman start; effort and models (their own CR); other hosts' rows.

## Evidence
- `just check`, with the host rows' tests updated.
- One real native worker start on T3 Code with a chantier agent type, its transcript showing the role's brief read.
- The batch's closing cost eval counts no worker started as a thread.
