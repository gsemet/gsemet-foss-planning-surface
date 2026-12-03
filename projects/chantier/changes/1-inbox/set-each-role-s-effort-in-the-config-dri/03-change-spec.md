# Set each role's effort in the config; Drivers at medium

Short name: `effort`

## Goal

The user, 2026-12-03: the effort must be settable in the configuration, and Drivers can run at
`medium` (effort-Q1). In the `real-foreman` runs every Sonnet agent ran at effort `high` on T3 Code
(the host's default for `claude-sonnet-5-5`, as `orchestrator_capabilities` lists it) and `medium`
on Claude Desktop; no agent file sets one. What an agent writes and re-reads is 39 to 45 % of a
run's cost; the share effort `high` takes in it is suspected, not proved (15 to 25 % of a batch).
The program's direction (2026-12-03): lower the cost without losing precision; a longer run is
acceptable.

After this change a role's effort is a configuration key beside its model, per host; the four
Driver roles ship at `medium` and every other role keeps its host's default, its workers included;
each host applies the effort at the agent's start by its own means, and a host that cannot says
so in one line.

Place in the stack: after `never-start-a-worker-as-a-full-thread`, which rewrites the same
`start-driver` row of `t3code.json` (a Driver through `delegate_task`, a worker through the native
`Agent` tool). This CR adds the effort to both of those ways.

## What changes

### 1. The configuration key (`effort`, per role and per host; effort-Q3)

- `skills/chantier/scripts/cli/src/chantier/playbook/config.py`: `ROLE_KEYS` gains `effort`. A new
  `_role_effort` (beside `_role_model`) checks it: one of `low`, `medium`, `high`, `xhigh`, `max`;
  anything else is refused with one line naming the role, the value and the five accepted. A
  reset (`default`, `~`, `null`) takes it back to the host's own default (no effort passed), as for
  `model`.
- The five values are unproved as a common list. Where each comes from: Claude Code, the `Agent`
  tool's `effort` parameter as its schema lists it in a session (`low`, `medium`, `high`, `xhigh`,
  `max`); T3 Code, the `effort` option `orchestrator_capabilities` lists for the Claude provider,
  read in the `real-foreman` runs of 2026-12-03 (its default `high` for `claude-sonnet-5-5`). The
  closing eval (below) confirms both lists; a value one host lacks is then refused on that host
  by the same one line.
- `hosts.<host>.roles.<role>.effort` is merged by the existing layers (`playbook/layers.py`):
  shipped defaults, then the surface's, the surface project's and the repository's
  `chantier.yaml`, each value labelled with its layer as `model` is. No new layer, no new file.
- A host with no means to apply an effort at an agent's start refuses the key in the check, in
  one line, like `start_refusal` does for a model (effort-Q4: never silent): `playbook/models.py`
  gains `EFFORT_AT_START = {"claude": True, "copilot": False, "t3code": True}`, and the refusal
  reads `role "<role>": <Host> cannot start an agent with an effort
  (references/hosts/<file>.json, row "effort-at-start"): remove "effort" for <role> under
  hosts.<host>.roles`.
- The effort is the role's: escalation changes the model only, and an escalated or fallback model
  keeps the role's effort (effort-Q5, effort-Q9). No other model or agent is ever used to obtain
  an effort (effort-Q4).
- Only an option named `effort` is passed. A provider that names its effort otherwise (on T3 Code,
  a provider whose `orchestrator_capabilities` lists no `effort` option) gets none, said in one
  line (section 4); no mapping onto another option (effort-Q8).
- A running batch keeps the effort it opened with: it is part of the role's record that
  `commands/opening.py` (`_freeze_rules`) already freezes with the playbook; `playbook --batch`
  shows it.

### 2. The shipped defaults (effort-Q2, effort-Q11)

- `config/chantier.defaults.yml`: `effort: medium` under `cr-driver`, `stack-driver`, `qa-driver`
  and `release-driver`, on `claude` and `t3code`. No other role gets an effort: each keeps its
  host's default (verifiers and inspectors are not lowered). No effort under `copilot` (the host
  refuses the key, above). The file's head comment gains one sentence saying what `effort` is and
  that only a host with the `effort-at-start` row may carry it.
- No agent file carries an effort (effort-Q11): `agents/` and `com.github.copilot/agents/` do not
  change. On Claude Code the Drivers' `medium` comes only from the configuration, passed through
  the `Agent` tool's `effort` parameter, so a reset in a project's `chantier.yaml` really resets.
  Whether Claude Code reads a subagent's effort from its agent file's front matter is unproved
  (no chantier agent file has ever set one); this CR relies on it nowhere.

### 3. What the CLI prints

- `playbook/lines.py`, `_fields`: a role with an effort prints `effort=<value>` after its model,
  with its layer label when a user layer set it (`[surface project]`, ...) and `[reset in
  <layer>]` when a layer took it back, exactly as `model` does. `playbook`, `playbook --batch` and
  the `team:` lines of `take`, `round`, `handoff` and `brief` (all built by `playbook_lines` and
  `team_lines`) carry it with no other change.
- No new command and no new output line.

### 4. Each host applies it at the start (effort-Q4)

The parent passes the effort exactly as `$CHANTIER` printed it, like the model; none printed,
none passed (but for the inheritance case, section 5).

- `skills/chantier/references/concepts.md`, "Starting an agent": "never an effort" becomes "the
  effort as printed, by the host's means (`$CHANTIER host effort-at-start`); none printed: none".
  One clause replaces another: the card grows by no more than that.
- `skills/chantier/references/hosts/claude-code.json`: a new row `effort-at-start`: when
  `$CHANTIER` printed an effort, the `Agent` tool's `effort` parameter, set to it; none printed,
  none passed. The rows `start-driver`, `start-spec-writer`, `start-spec-critic` and
  `start-retro-critic` drop "no effort" and name the new row. The `start-foreman` row keeps its
  `effort: "medium"`. Mark: `untested` until the closing eval proves it.
- `skills/chantier/references/hosts/t3code.json`: a new row `effort-at-start` names both ways:
  - a Driver, started by the steering session through `delegate_task`: `target.options:
    {"effort": "<value>"}`; with the model `inherit`, `target` carries the provider and the
    options alone. When `orchestrator_capabilities` lists no `effort` option for the provider the
    child runs on, the parent starts the Driver without it and says so in one line naming the
    role, the effort and the provider;
  - a worker, started by a Driver through the native `Agent` tool (as
    `never-start-a-worker-as-a-full-thread` sets it): the `Agent` tool's `effort` parameter.
  The rows `start-driver`, `start-spec-writer`, `start-spec-critic` and `start-retro-critic` name
  the new row. Mark: `untested`.
- `skills/chantier/references/hosts/copilot.json`: a new row `effort-at-start`: none; the check
  refuses the key (section 1); the start rows keep "no effort". Copilot stays refused: no trial
  of a means in this CR or before the release (effort-Q7). Mark: `untested`.

### 5. A Driver's effort must not lower its workers (effort-Q6, effort-Q10)

- Before the change ships, a real run establishes whether a native subagent started by a Driver
  at `medium` inherits that effort when none is passed: one Driver at `medium` on Claude Code and
  one on T3 Code each start one worker with no effort, and the worker's effort is read from its
  transcript. The result is written in the PR's Deliverables, with the transcript and the line.
- If a worker does not inherit: nothing more; section 4 stands.
- If it inherits, on a host: that host's `effort-at-start` row says that a Driver passes each
  worker its role's effort explicitly, the host's default included, and the Driver card's worker
  start (`concepts.md`, "Starting an agent") says so in the same clause. The host's default is the
  value the host lists for the worker's model (on T3 Code, `orchestrator_capabilities`); see the
  question below for a host that lists none.

### 6. `/chantier:configure` (effort-Q3)

- `skills/chantier/references/configure.md`, step 1 "Models": for each role the user names, the
  effort is asked after the model, with the value `playbook` prints as the recommendation (or "the
  host's default" when none), on a host whose `effort-at-start` row allows it; the key written is
  `hosts.<host>.roles.<role>.effort`, `default` to take it back. The restatement names it like
  any other key. The skill's description and `SKILL.md` stay as they are.

### 7. The web board stays as it is (effort-Q3)

- The board's Configuration page neither shows nor edits `effort`: `playbook/edit.py`'s `KEYS`
  stay `("agent", "model", "escalation")` and `board/config_api.py` is unchanged. A board save of
  another key in a file that holds an `effort` keeps that line as it was.

### 8. Documentation

- `docs/agents-and-models.md`: one paragraph: the `effort` key, its values, the shipped `medium`
  for the four Drivers, the hosts that apply it, and that Copilot refuses it.

## Out of scope

- The web board's Configuration page and its `config@1` journal lines (effort-Q3).
- Any other role's effort: verifiers, inspectors, coders and the specification roles keep their
  host's default (effort-Q2).
- The Foreman's and the Chief of Staff's own sessions (not roles of the defaults); the Claude
  Code `start-foreman` row keeps its `effort: "medium"`.
- Copilot: refused, no trial in this CR or before the release (effort-Q7).
- Mapping `effort` onto another provider's option (effort-Q8).
- Any change to escalation, fallback or the model table (effort-Q5).
- How a worker is started (native or thread): `never-start-a-worker-as-a-full-thread`.

## Evidence

Tests (in `skills/chantier/scripts/cli/tests/`, few and parametrized, each reading the shipped
files at the head under test):

1. `test_playbook_layers.py`: the shipped-defaults test accepts `effort` in a role's keys, and
   checks that `effort: medium` is held by exactly the four Driver roles on `claude` and `t3code`
   and by none on `copilot`; no file of `agents/` or `com.github.copilot/agents/` carries an
   `effort` in its front matter (effort-Q11).
2. A parametrized check test: `effort: medium` accepted on `claude` and `t3code`; `effort: huge`
   refused with the one line naming the five values; any `effort` under `copilot` refused with the
   `effort-at-start` line; `effort: default` resets.
3. `playbook` on the shipped defaults prints `effort=medium` on the four Driver lines only; a
   project `chantier.yaml` setting `coder`'s effort to `low` prints `effort=low [surface project]`
   on `coder`'s line and in the `team:` lines. `playbook --batch` of a batch opened before the
   change prints no effort; one opened under a configuration with an `effort` keeps it after that
   configuration changes.
4. A board save of a role's model in a file holding an `effort` line leaves that line unchanged
   (`test_board_config.py`).
5. `just test` stays within its time budget; `just check` passes.

Before the change ships: the inheritance run of section 5, its result in the PR's Deliverables.

The closing proof (done when), read in the batch's closing cost eval, each from a transcript the
eval report names with its line:

- a Driver runs at `medium` (on T3 Code: the child thread's recorded options or its Claude
  transcript's effort; on Claude Code: the subagent's transcript);
- one verifier and one inspector run at their host's default, not at `medium` (effort-Q10);
- the five values: each host's list as the session saw it (the `Agent` tool's schema,
  `orchestrator_capabilities`'s options), equal to the five the check accepts.

Until then the `effort-at-start` rows stay `untested`.

## Questions for the Chief of Staff

1. Section 5, if a native worker inherits its Driver's effort on Claude Code: Claude Code lists
   no default effort per model (no tool like `orchestrator_capabilities`). Where does the Driver
   take "the host's default" it must pass explicitly: a value the `effort-at-start` row of
   `claude-code.json` records from the inheritance run, or a value shipped per model in
   `config/chantier.defaults.yml` (which would give every worker role an effort on Claude Code)?
