# No other model without the user's yes; Sonnet medium for the Foreman

issue: https://github.com/gsemet/chantier/issues/582

## Goal

The Foreman, and any agent or session chantier starts, never runs on a model other than the
configured one unless the user said yes to a direct question. The Foreman has a configured model,
Sonnet 5.5 at effort medium, changeable like the other roles' models and shown by `playbook`, and
the Chief of Staff checks that it starts the Foreman with that model and effort.

Why: on T3 Code a Chief of Staff started the Foreman on a model far costlier than Sonnet, from a
loosely worded sentence of the user. No Foreman model is configured today:
`config/chantier.defaults.yml` has no `foreman` entry, `playbook` prints no Foreman line, the
`start-foreman` row of `hosts/t3code.json` takes an optional `modelSelection` with no rule for its
value, and `help foreman-start` says nothing about the model.

## Decisions (02-answers.md)

1. Q1: the Foreman's default model is Sonnet, configurable like the other roles.
2. Q2: any agent or session on a model other than the configured one needs an explicit yes to a
   question naming the role, the model and the effect on cost. What the user wrote (configuration,
   escalation, `fallback` list) already counts as that yes.
3. Q3: no CLI check. A strict rule in the Chief of Staff's card: it checks that it starts the
   Foreman at the right level.
4. Point 4 and Q4: nothing changes for the Foreman's context; the 200K wish is out of scope.
5. Q5: the right level is Sonnet 5.5 at effort medium, not high.
6. Q6: specify, for the running batch (batch-34). No spec critic.

## What changes

### 1. The Foreman is a configured role

- `config/chantier.defaults.yml`: a `foreman` entry under `hosts.<host>.roles`:
  - `claude`: `model: claude-sonnet-5-5`, `effort: medium`.
  - `t3code`: `model: claude-sonnet-5-5`, `effort: medium` (not `inherit`).
  - `copilot`: `model: claude-sonnet-5.5`, no `effort` (Copilot refuses the key). The Copilot
    Foreman moves from Opus 5.5 to Sonnet 5.5 (open question 1).
  - The header comment says that the Foreman's entry is a session's: no agent file declares it.
- A `chantier.yaml` accepts `hosts.<host>.roles.foreman.model` and `.effort`, in every layer, with
  the same checks, layers, `default` reset and refusals as the other roles (`playbook/config.py`,
  `playbook/layers.py`, `playbook/effort.py`). `agent`, `escalation`, `skills` and `tools` under
  `foreman` are refused with one line naming file, line, role and key: the Foreman is a session,
  not an agent. Nothing else gains these keys (the Chief of Staff and the Griller stay refused).
- Which roles are sessions with a configurable model is data of `skills/chantier/roles.yaml`
  (read by `roles_data.py`), not a role name written in the CLI. Today `plugin_roles(host)`
  (`plugin_files.py`) lists the agent files, or on T3 Code the roles with a first line, and holds
  no `foreman`. The Foreman must not become an agent for `brief`, `chief_prompt_lines` or
  `just roles`.
- `fallback` is unchanged.

### 2. `playbook` shows it

- `chantier playbook` (`commands/rules.py`, `playbook/lines.py`) prints one `foreman:` line with
  the roles, with no `agent=`, always naming the model in effect, the shipped one included (never
  `(its file's)`), then the effort and, for a value a user layer set, that layer. Examples:
  - Claude Code: `foreman: model=sonnet (claude-sonnet-5-5, Claude Sonnet 5.5) effort=medium`
  - T3 Code: `foreman: model=claude-sonnet-5-5 (claude-sonnet-5-5, claude-sonnet-5-5) effort=medium`
  - Copilot: `foreman: model=claude-sonnet-5.5 (claude-sonnet-5.5, Claude Sonnet 5.5)`
- `playbook --batch <batch>` shows the Foreman's model and effort as the batch opened with them,
  as for the other roles.
- A Driver's `team:` lines (`take`, `round`, `handoff`) gain no `foreman` line.

### 3. The start uses it

- `references/topics/foreman-start.md`, step 4: start the Foreman with the model and effort of the
  `foreman:` line of `$CHANTIER playbook --batch <batch>`, as printed, passed explicitly; before
  the start, compare what the call carries with that line. The same holds for a restart, a switch
  back to Foreman mode and a reused stopped session. Where the host row `model-ran-on` gives a
  means, read the model back and report a difference as that row says.
- Host rows `start-foreman` (`references/hosts/*.json`): no model identifier written in the row;
  each takes the `foreman:` line.
  - `t3code.json`: `modelSelection` is no longer optional: the printed model (provider and model
    for `<provider>/<model>`) with the effort in its `options`; `inherit`, only when the user
    configured it, passes no model. A provider, model or effort option the host does not have:
    start nothing and report the exact text (floor 3). The row is marked `proved` today; the new
    parameters keep that mark only if a real start was seen to take them, else the row is
    `untested`.
  - `claude-code.json`: the printed start value and effort replace
    `model: "claude-sonnet-5-5", effort: "medium"`.
  - `copilot.json`: the printed start value replaces `model: "claude-opus-5.5"`.
  - The `fallback-start` rows are unchanged. The `models` rows are brought in line:
    `t3code.json` no longer says that every `t3code` role is `inherit`; `claude-code.json` and
    `copilot.json` say where the Foreman's model is set.

### 4. The rule: ask before any other model

- `references/chief-of-staff.md`, "Asks first" (a strict rule, in a few lines): starting the
  Foreman, an agent or a session on a model other than the configured one, only after a direct
  question to the user (`$CHANTIER host ask-questions`) naming the role, the model and the effect
  on cost, and an explicit yes. Not a yes: a vague or indirect phrase, a grant of autonomy, a
  notice after the start. A yes covers that role and that model, as asked, and no other start.
  The same card says: start the Foreman only with the model and effort of `playbook`'s `foreman:`
  line, checked before the start.
- Already a yes, no question: a model the user wrote in a `chantier.yaml`, the escalation model
  `playbook` prints, the next model of the user's `fallback` list for a limit.
- `references/concepts.md`, "Starting an agent": the same rule for every parent. A parent that
  cannot ask the user itself (a Driver, a Foreman without a way to the user) starts on the
  configured model or sends the question to the session that can; silence is no yes.
- `references/foreman.md`, "Starting Drivers": one short pointer that another model than
  `playbook --batch` prints needs the user's yes, asked through the usual ask.
- A start with no configured model keeps passing none.

### 5. The board's Configuration page and `/chantier:configure`

- "Configurable like the other roles": the Models tab shows a `foreman` row on each host
  (`playbook/edit.py`, `clients/web/js/views/config.js`) whose model is editable, with no agent
  field and no escalation field; a save writes `hosts.<host>.roles.foreman.model` and appends its
  `config@1` line like the others. As for every role, the page shows no effort. Read and keep true
  `clients/web/DESIGN.md`; the published API only gains the row (protocol 1, addition only).
- `/chantier:configure` offers `foreman` among the printed roles, model and effort (no change to
  `references/configure.md` unless its text excludes it).

### 6. Documentation

- `docs/agents-and-models.md`: "Models" table (the Foreman row: Sonnet 5.5 medium on Claude and
  T3 Code, Sonnet 5.5 on Copilot), the sentence that every T3 Code default is `inherit` (not the
  Foreman's), the Effort paragraph, and the rule of section 4 in a few lines.
- `CONTRIBUTING.md`: "its model is in the host row `start-foreman`" becomes: in
  `config/chantier.defaults.yml`, read by `playbook`.
- `docs/web-board.md`, Models tab: the Foreman row.

### Tests and pinned figures

- `tests/test_playbook_layers.py`: the shipped defaults' roles are the agent files' plus the
  Foreman; the shipped `medium` is the four Drivers' and the Foreman's on `claude` and `t3code`.
  Read from the shipped `config/chantier.defaults.yml` at the head under test.
- Few, parametrized cases: the `foreman:` line per host with the shipped default and with a
  configured value; the refused keys; the Configuration view's row.
- One check on the shipped cards and host rows: `chief-of-staff.md` and `concepts.md` hold the
  rule; no `start-foreman` row names a model identifier.
- Byte figures moved by the card text (`tests/test_brief_bytes.py`, `tests/test_help_topics.py`)
  are updated only as far as the text needs; keep the added text short.

## Out of scope

- Any CLI check or refusal of the model a session runs on, a Foreman claim included (Q3; the
  request's long-term fix 3 is dropped).
- Context limits and autocompact, the Foreman's included (Q4).
- The models and escalations of the other roles, and the `fallback` list.
- The model of the user's own sessions (Chief of Staff, Griller), and so of direct mode.
- Showing or editing effort on the board.

## Evidence

- `just check` passes (Linux, macOS, Windows); `just eval-dry-run` (the CLI's `src/` changes);
  the pipeline's `just scenario (ubuntu-latest)` job; the local `scenario` long gate as the
  project's rules ask by batch mode.
- `playbook` run in the worktree, its `foreman:` line quoted for each host and default or
  configured cell:

| Host | Shipped default | Configured in `chantier.yaml` |
|---|---|---|
| Claude Code | Sonnet 5.5, medium | the written model and effort, with its layer |
| T3 Code | `claude-sonnet-5-5`, medium | `<provider>/<model>` or `inherit`, with its layer |
| Copilot | `claude-sonnet-5.5`, no effort | the written model; `effort` refused |

- The Models tab with the `foreman` row, checked against the view's data.
- Not provable by tests: that a Chief of Staff follows the card rule (Q3 chose no CLI check), and
  that a host honours the model and effort passed at a real Foreman start unless one was seen.
  The PR's Known gaps names what was not seen.

## Open questions for the Chief of Staff

Each is written above as the first option; a different answer changes the specification.

1. Copilot's Foreman runs Opus 5.5 today. Does "Sonnet by default" move it to Sonnet 5.5 too
   (as written, following the request's "on every host"), or does Copilot keep Opus 5.5 as its
   configured default?
2. The shipped escalation to Opus (Coder, Debugger, Conflict resolver) is not something the user
   wrote. As written it stays automatic, as the configured escalation. Should it need a yes?
