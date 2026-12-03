# Set each role's effort in the config; Drivers at medium

Short name: `effort`

## Goal

The user, 2026-12-03: the effort must be settable in the configuration, and Drivers can run at
`medium` (effort-Q1). In the `real-foreman` runs every Sonnet agent ran at effort `high` on T3 Code
(the host's default for `claude-sonnet-5-5`, as `orchestrator_capabilities` lists it) and `medium`
on Claude Desktop; no agent file sets one. What an agent writes and re-reads is 39 to 45 % of a
run's cost; the share effort `high` takes in it is suspected, not proved (15 to 25 % of a batch).

After this change a role's effort is a configuration key beside its model, per host; the four
Driver roles ship at `medium`; each host applies it at the agent's start by its own means, and a
host that cannot says so in one line.

## What changes

### 1. The configuration key (`effort`, per role and per host; effort-Q3)

- `skills/chantier/scripts/cli/src/chantier/playbook/config.py`: `ROLE_KEYS` gains `effort`. A new
  `_role_effort` checks it: one of `low`, `medium`, `high`, `xhigh`, `max` (the values both the
  Claude Code `Agent` tool and T3 Code's Claude provider list); anything else is refused with one
  line naming the role, the value and the five accepted. A reset (`default`, `~`, `null`) takes it
  back to the host's own default (no effort passed), as for `model`.
- `hosts.<host>.roles.<role>.effort` is merged by the existing layers (`playbook/layers.py`):
  shipped defaults, then the surface's, the surface project's and the repository's
  `chantier.yaml`, each value labelled with its layer as `model` is. No new layer, no new file.
- A host with no means to apply an effort at an agent's start refuses the key in the check, in
  one line, like `start_refusal` does for a model (effort-Q4: never silent): `playbook/models.py`
  gains `EFFORT_AT_START = {"claude": True, "copilot": False, "t3code": True}`, and the refusal
  reads `role "<role>": <Host> cannot start an agent with an effort
  (references/hosts/<file>.json, row "effort-at-start"): remove "effort" for <role> under
  hosts.<host>.roles`.
- The effort is the role's: escalation changes the model only, and a fallback model keeps the
  role's effort (effort-Q5: escalation and fallback keep their meaning). No other model or agent is
  ever used to obtain an effort (effort-Q4).
- A running batch keeps the effort it opened with: it is part of the role's record that
  `commands/opening.py` (`_freeze_rules`) already freezes with the playbook; `playbook --batch`
  shows it.

### 2. The shipped defaults (effort-Q2)

- `config/chantier.defaults.yml`: `effort: medium` under `cr-driver`, `stack-driver`, `qa-driver`
  and `release-driver`, on `claude` and `t3code`. No other role gets an effort: each keeps its
  host's default (verifiers and inspectors are not lowered). No effort under `copilot` (the host
  refuses the key, above). The file's head comment gains one sentence saying what `effort` is and
  that only a host with the `effort-at-start` row may carry it.
- `agents/cr-driver.md`, `agents/stack-driver.md`, `agents/qa-driver.md`,
  `agents/release-driver.md`: the front matter gains `effort: medium` (Claude Code reads a
  subagent's effort from its definition). No other agent file changes; the Copilot agent files
  (`com.github.copilot/agents/`) do not change (their bodies stay identical to the Claude ones:
  only the front matter differs).

### 3. What the CLI prints

- `playbook/lines.py`, `_fields`: a role with an effort prints `effort=<value>` after its model,
  with its layer label when a user layer set it (`[surface project]`, ...) and `[reset in
  <layer>]` when a layer took it back, exactly as `model` does. `playbook`, `playbook --batch` and
  the `team:` lines of `take`, `round`, `handoff` and `brief` (all built by `playbook_lines` and
  `team_lines`) carry it with no other change.
- No new command and no new output line.

### 4. Each host applies it at the start (effort-Q4)

The parent passes the effort exactly as `$CHANTIER` printed it, like the model; none printed,
none passed.

- `skills/chantier/references/concepts.md`, "Starting an agent": "never an effort" becomes "the
  effort as printed, by the host's means (`$CHANTIER host effort-at-start`); none printed: none".
  One clause replaces another: the card does not grow by more than that sentence.
- `skills/chantier/references/hosts/claude-code.json`: a new row `effort-at-start`: the agent
  file's `effort` applies by itself; when `$CHANTIER` printed an effort, the `Agent` tool's
  `effort` parameter, set to it. The rows `start-driver`, `start-spec-writer`, `start-spec-critic`
  and `start-retro-critic` drop "no effort" and name the new row. Mark: `untested` until the
  closing eval (below) proves it.
- `skills/chantier/references/hosts/t3code.json`: a new row `effort-at-start`: `delegate_task`'s
  `target.options: {"effort": "<value>"}`; with the model `inherit`, `target` carries the options
  alone. When `orchestrator_capabilities` lists no `effort` option for the provider the child runs
  on, the parent starts the agent without it and says so in one line naming the role, the effort
  and the provider. The rows `start-driver`, `start-spec-writer`, `start-spec-critic` and
  `start-retro-critic` name the new row. Mark: `untested`.
- `skills/chantier/references/hosts/copilot.json`: a new row `effort-at-start`: none, the check
  refuses the key (above); the start rows keep "no effort". Mark: `untested`.

### 5. `/chantier:configure` (effort-Q3)

- `skills/chantier/references/configure.md`, step 1 "Models": for each role the user names, the
  effort is asked after the model, with the value `playbook` prints as the recommendation (or "the
  host's default" when none), on a host whose `effort-at-start` row allows it; the key written is
  `hosts.<host>.roles.<role>.effort`, `default` to take it back. The restatement names it like
  any other key. The skill's description and `SKILL.md` stay as they are.

### 6. The web board stays as it is (effort-Q3)

- The board's Configuration page neither shows nor edits `effort`: `playbook/edit.py`'s `KEYS`
  stay `("agent", "model", "escalation")` and `board/config_api.py` is unchanged. A board save of
  another key in a file that holds an `effort` keeps that line as it was.

### 7. Documentation

- `docs/agents-and-models.md`: one paragraph: the `effort` key, its values, the shipped `medium`
  for the four Drivers, and the hosts that apply it.

## Out of scope

- The web board's Configuration page and its `config@1` journal lines (effort-Q3).
- Any other role's effort: verifiers, inspectors, coders and the specification roles keep their
  host's default (effort-Q2).
- The Foreman's and the Chief of Staff's own sessions (not roles of the defaults); the Claude
  Code `start-foreman` row keeps its `effort: "medium"`.
- An effort on Copilot until a trial shows a means (question 1).
- Any change to escalation, fallback or the model table (effort-Q5).

## Evidence

Tests (in `skills/chantier/scripts/cli/tests/`, few and parametrized, each reading the shipped
files at the head under test):

1. `test_playbook_layers.py`: the shipped-defaults test accepts `effort` in a role's keys, and
   checks that `effort: medium` is held by exactly the four Driver roles on `claude` and `t3code`
   and by none on `copilot`; for `claude`, each agent file's front matter `effort` equals the
   defaults' (the four Drivers `medium`, every other agent file none).
2. A parametrized check test: `effort: medium` accepted on `claude` and `t3code`; `effort: huge`
   refused with the one line naming the five values; any `effort` under `copilot` refused with the
   `effort-at-start` line; `effort: default` resets.
3. `playbook` on the shipped defaults prints `effort=medium` on the four Driver lines only; a
   project `chantier.yaml` setting `coder`'s effort to `low` prints `effort=low [surface project]`
   on `coder`'s line and in the `team:` lines; `playbook --batch` of a batch opened before the
   change prints its frozen effort.
4. A board save of a role's model in a file holding an `effort` line leaves that line unchanged
   (`test_board_config.py`).
5. `just test` stays within its time budget; `just check` passes.

The closing proof (done when): a Driver of the batch's closing cost eval runs at `medium`, read
from its transcript (on T3 Code: the child thread's recorded options or the Claude transcript's
effort; on Claude Code: the subagent's transcript). The eval report names the transcript and
the line. Until then the `effort-at-start` rows stay `untested`.

## Questions for the Chief of Staff

1. Copilot: the CLI's `task` tool and the agent front matter show no effort today, so the key is
   refused there. Should a trial look for a means (a front matter key or a `task` option) before
   the release, or does Copilot stay refused until a user asks?
2. T3 Code with a provider that names its effort otherwise (Antigravity's `thought_level`): this
   specification passes only an option named `effort` and says so in one line when the provider
   has none. Is mapping `effort` onto another provider's option wanted, or out of scope?
3. Escalation (effort-Q5 read as "the effort stays the role's"): an escalated Driver role would
   start on its escalation model at `medium`. Only workers (coder, conflict-resolver, debugger)
   carry an escalation in the defaults and none of them has an effort, so nothing changes today;
   should an escalation instead start at the host's default effort?
