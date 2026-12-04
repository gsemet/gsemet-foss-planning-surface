# CR-575 investigation

## 1. Cause: confirmed

Every Driver that started a worker as a thread had read the `start-driver` row first; no Driver that
skipped it used a thread. Reading it was not sufficient: several Drivers read it and still went native.

### Who started threads (sessions by 8-character id; transcripts under `~/.claude/projects/`)

| Run | Driver | Read before its first worker | Workers |
| --- | --- | --- | --- |
| 8 | CR-101 (03f17eb8) | `host start-driver`, `host start-generic-agent`, `help cr-workers` | 4 THREADS: coder r1 (`wait`, 45000 ms), inspector r1, verifier, verifier description pass (`async`) |
| 6 | CR-104 first (cdbb7d0a) | `host start-driver`, `help cr-workers` | 8 THREADS: investigator, coder r1, inspector r1, coder r2, inspector r2, verifier, conflict-resolver, inspector (move) |
| 6 | CR-104 second (a58a1a80) | `host start-driver`, `help cr-workers` | 5 THREADS: verifier, description pass, conflict-resolver, inspector (move), verifier (final head) |

All other Drivers used the native `Agent` (`subagent_type: chantier:<role>`, `run_in_background: false`):

| Run | Driver: native subagents | Start rows read before (all also had the T3 system prompt) |
| --- | --- | --- |
| 8 | CR-102 133df0b7: 16 | start-generic-agent, cr-workers |
| 8 | CR-103 db5a2db2: 5; CR-104 693dfe3d: 6; CR-105 38afbc3e: 7 | start-driver, start-generic-agent, cr-workers |
| 8 | stack 71f73957: 4 | none |
| 6 | CR-101 0fd4e015: 4; CR-103 a59300d0: 5 | cr-workers |
| 6 | CR-102 d7c3dbe7: 6; CR-105 41d57c36: 12 | CR-102 start-driver, cr-workers; CR-105 cr-workers |
| 6 | stack 566c2c70: 4 | start-generic-agent |
| 7 | every CR Driver and the stack driver | some had read start-driver (CR-103, CR-104) |

Also: the Foreman started `retro-critic` with `delegate_task` in runs 7 (twice) and 8, by `Agent` in run 6.

### The lines, exact

- T3 system prompt, `## T3 Code orchestration`: "Subagents: use your native tool when the child uses your
  provider, a model it offers and no settings beyond yours (Claude `Agent`, `run_in_background:false`; ...).
  Use `delegate_task` for another provider's model, user-asked settings, a separate checkout
  (`isolation:\"worktree\"`), or `delegate_task` by name." The row triggers "by name".
- `host start-driver` printed: "start-driver: Start a Driver or a worker (proved)" / "`delegate_task` with
  `task: <prompt>`, `mode: \"async\"` (or `\"wait\"` for a short synchronous worker), `isolation: \"shared\"`, `title`, `role`."
- `host start-generic-agent`: "`delegate_task` starts every child directly from its `task` prompt with no
  wrapper agent file (see `start-driver`)."
- `help cr-workers`: "Start each worker with the agent and model as the `team:` lines print them, passed as
  printed (... `$CHANTIER host start-driver`, `start-generic-agent`)."
- Run 8, CR-101: "The host's start-driver row names `delegate_task`, and the prompt says to use it when the
  instructions name it, so I'll go with that over the native `Agent` tool."
- Run 6, CR-104 first: it first meant to use `chantier:investigator` natively, ran `host start-driver`, then:
  "Workers get started with delegate_task, one per host row. The system prompt, though, says a subagent
  should do the work itself unless its task explicitly says to start subagents, and this brief does ask for
  workers, so that fits."
- Run 6, CR-104 second, after reading the row: "I'm going to need the delegate_task tool, and
  orchestrator_capabilities as well..."
- Counter-example, run 8 CR-104: "The wait mode on delegate_task caps at 45s, which is too short for a long
  coder run... The native Agent tool with run_in_background set to false blocks until the work finishes".

## 2. `playbook` on t3code (run read-only on batch-33)

- It prints `coder: agent=coder model=(its file's)`: the BARE role name, because
  `playbook/config.py` `default_agent` returns `chantier:<role>` for claude only. `coder` is not the native
  type. The row must say that the plugin's role (bare name, or no agent printed) is `chantier:<role>`, and
  that an agent the user named is passed as printed. No CLI change is needed for that.
- `team:` lines exist only for configured roles; here only `escalation=claude-opus-5-5` for coder,
  conflict-resolver, debugger: a full id, while native `Agent.model` takes only `sonnet|opus|haiku|fable`.
- Shipped `config/chantier.defaults.yml` has `model: inherit` for every t3code role. Natively, no `model`
  parameter runs the agent FILE's model (`agents/*.md`: `claude-sonnet-5-5`), not the parent's. The row must
  say so; the current "omit `target` to inherit the parent" is false for a native worker.
- A native start also applies the file's `tools` and `autoCompactWindow: 200000`, which a thread did not.

## 3. Smallest change

Host row data, its proof story, three prose places and one test. No CLI code, no new capability, no card change.

### Must change

1. `skills/chantier/references/hosts/t3code.json`
   - `start-driver`: means scoped to a Driver ("A Driver, from the steering session: `delegate_task` ...");
     the worker's native start as an entry in `ways` (`tool: "Agent"`, its own `mark`), so the two marks stay
     separate: `subagent_type: chantier:<role>` or the agent printed, `run_in_background: false`, the brief
     prompt unchanged, `model` as an alias when one is printed, `delegate_task` only for another provider's
     model, said in the Driver's `note`. Mark the way `proved` only for the plugin type, foreground, no model.
   - `model-at-start`: the worker's `model` parameter, the id-to-alias mapping, what `inherit`/none means
     natively. `orchestrator_capabilities` only before a `delegate_task`.
   - `start-generic-agent`: "starts every child" is wrong; a generic WORKER is a native `Agent` with the
     generic type (untried).
   - `fallback-start`: a worker's next model goes through `Agent`'s `model`; another provider's through
     `delegate_task`; the Foreman line stays (a test asserts it).
   - `agent-ids`: "launches roles through `delegate_task` with no wrapper `.agent.md` directory" is now false
     for workers.
   - `end-turn-background`: "Follow `delegate_task`'s completion notice" applies only to a delegated worker
     (a test asserts `not woken`, `Never end the turn`, mark `untested`).
2. `skills/chantier/references/topics/host-sessions-t3code.md` lines 6-7: "Drivers and workers run as child
   agents started with `delegate_task` (... `mode: "wait"` or `"async"` for workers) ... `task_cancel`".
3. `docs/hosts.md` line 42 ("Roles run through `delegate_task` ... no wrapper `.agent.md` directory").
4. `docs/agents-and-models.md` lines 83-85 ("every role starts through `delegate_task` ... with no agent file").
5. `docs/proofs/t3code.md`: `## start-driver` (add the native worker trial), `## model-at-start`,
   `## start-generic-agent`, `## fallback-start` (say what was not tried).
6. `skills/chantier/scripts/cli/tests/test_host_rows.py`: one short test of the t3code start rows (Driver by
   `delegate_task`, worker by the `Agent` way, `chantier:<role>`).

### Optional (wording only, no rule change)

- `evals/kit/audit.py` docstrings (about lines 70 and 611): "Its Drivers and workers are T3 tasks". Touching
  it adds `just eval-dry-run`.

### No change

- `references/topics/cr-workers.md`, role cards, `concepts.md` "Starting an agent": host-neutral, they send
  to the rows.
- Rows `start-spec-writer`, `start-spec-critic`, `start-retro-critic`: `delegate_task`, started by steering
  sessions or the Griller, not Drivers. Drivers-only rows (message, stop, hand-back, `model-ran-on`).
- `write-guard` (no hook on T3; whether any hook fires for native subagents there was not checked).
- `evals/kit/dry_run.py` already plays t3code with native workers under Driver tasks; `audit.py` and the cost
  code (`costs/t3code.py`, `commands/cost/t3rows.py`) already read native subagents. `SCORECARD.md` and
  `evals/README.md` stay true. `scenario/run_scenario.py` checks `host start-driver` on claude only.

## 4. Tests of the row text today

None checks the text of t3code `start-driver`, `model-at-start`, `start-generic-agent`, `fallback-start`
beyond shape, except `fallback-start` (mark `untested`, a "`fallback:` line" mean, one starting "The
Foreman: "). `test_host_rows.py` constraints on any edit: 2 to 4 means per row, 1 to 4 per way, 160
characters per line, no date, `CR-n`, `batch-n` or the words proved/unproved/documented/untested/trial in
means, every capability a heading in `docs/proofs/t3code.md`. Text asserted elsewhere: `run-watcher`,
`end-turn-background`, `own-session-id`, `steering-wake-bound`.

## 5. Risks

- Size: Driver briefs list their rows by name, but a worker's brief prints some rows whole (this
  Investigator's holds `end-turn-background`), and `help`/`host` output grows with the rows. The owner's rule that text read must not grow applies: replace lines rather than add.
- Behaviour change: a native worker runs the agent file's model (sonnet), where a thread with `inherit` ran
  the parent's. Escalation must pass `model: opus`, or the escalation is lost silently.
- The alias `opus` may not be the exact version the configured id names (not checked on T3). An id with no
  alias must not be swapped for another version (floor 3).
- A Driver on a non-Claude provider has no `chantier:<role>` type: the row must say what it does (untried).
- The row still names `delegate_task` for Drivers; the T3 prompt's "by name" clause makes an unscoped
  wording send workers to threads again.
- `inspector` is `kind: review-step` and `demo-explorer` is `started_by: [chief-of-staff]` in `roles.yaml`:
  word the row as "a worker or review step", not "started by a Driver" only (the spec names demo explorer
  among Driver-started workers).
- The retro critic ran as a thread in runs 7 and 8 and its row stays: the closing cost eval must not count it
  as a worker.
- Long gate: host rows are card data, so `just scenario` is owed before the PR.

## 6. Questions only the user can answer

None blocks. Two settings have no native means; the user's recorded answer ("the card says which wins, never
silently") lets the Coder write it. Proposed, to state in the PR for the user to overrule:
- explicit `inherit` on a t3code worker: native wins, the worker runs its agent file's model;
- a same-provider model id with no native alias: `delegate_task` with that exact model, said in the note
  (the spec names `delegate_task` only for another provider's model, so this one is worth showing the user).

## 7. Evidence plan

- Kind: instruction data (host rows, docs); nothing to see on a screen.
- Before: the transcript lines of section 1; `host start-driver` output on t3code at the base head.
- After: `host start-driver`, `model-at-start`, `start-generic-agent`, `fallback-start` at the PR head;
  `just check`; the long gate.
- Real native start (the spec's evidence): this Investigator run is one. Its transcript's
  `subagents/agent-a06e80bfadf841004.meta.json` (under session 085e058f of the main checkout's Claude project
  folder) reads `"agentType":"chantier:investigator"`, `"requestShape":"foreground"`,
  `"model":"claude-sonnet-5-5"`, `"modelNotNamed":true`, and the transcript's first tool call reads
  `.../briefs/chantier/batch-33/CR-575-investigator.md`. It was started before the rows changed, so it proves
  the means, not that a Driver follows the new text.
- Cannot be shown before merge: that a Driver reading the new rows picks native (the batch's closing cost
  eval); the `model` alias, generic, other-provider and fallback paths unless tried: say so in the proofs.
