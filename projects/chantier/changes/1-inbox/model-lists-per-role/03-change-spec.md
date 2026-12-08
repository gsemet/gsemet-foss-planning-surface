# Model lists per role: Claude first, Gemini and OpenAI alternatives

## Goal

Which models a user can run depends on the harness and the provider, and that is the normal case.
chantier ships, for every role, an ordered list of models: Claude preferred, Gemini and OpenAI as
alternatives. A T3 Code user with only Gemini has a working default for every role, the Foreman
included. The user changes the lists in `chantier.yaml`, with a CLI command or on the web board.
The lists replace the per-host `fallback` list.

Builds on `foreman-model-without-asking` (CR-581, `depends.json`): its `foreman` entry, its
`playbook` line and its rule "ask before any other model". No release holds CR-581 without this CR.
The retro critic's CR sets no model default: this CR delivers the critic's list.

## Decisions (02-answers.md)

1. Several model ranges are normal: shipped per role, Claude preferred, Gemini and OpenAI
   alternatives; a Gemini-only T3 Code user gets a default for every role; configurable in the
   yaml, the CLI or the UI.
2. Its own CR (retro-bar-Q6).
3. A list of models written role by role, not strength levels (retro-bar-Q7).
4. The next model is taken when the one before is not available on the host, or a limit refuses it;
   `playbook` shows the one chosen (retro-bar-Q8).
5. The table below, proposed by the Chief of Staff and validated (model-lists-Q1, Q5).
6. A CLI command reads and sets the lists (model-lists-Q2).
7. The user's list replaces the shipped one; with none of its models available chantier stops and
   says so (model-lists-Q3).
8. Gemini strength: Hydrogen < Carbon < Neon.
9. The per-host `fallback` list is replaced; a yaml that still holds `fallback` is refused with one
   line saying how to write it (model-lists-Q4).
10. GPT-6.1 Sol stands in the OpenAI column of the strong roles until Astra's identifier is given.
    The base rule becomes "no model outside the role's list, shipped or the user's". CR-581's yes
    rule stays (model-lists-Q5).

## The shipped lists

| Roles | 1. Claude | 2. Gemini | 3. OpenAI |
|---|---|---|---|
| retro-critic (effort medium, see Q2) | claude-fable-5-2 | gemini-4-neon | gpt-6.1-sol |
| spec-writer, spec-critic, board-griller | claude-opus-5-5 | gemini-4-neon | gpt-6.1-sol |
| `escalation` of coder, debugger, conflict-resolver | claude-opus-5-5 | gemini-4-neon | gpt-6.1-sol |
| foreman (effort medium) | claude-sonnet-5-5 | gemini-4-carbon | gpt-6.1-terra |
| cr-, stack-, release-, qa-driver (effort medium) | claude-sonnet-5-5 | gemini-4-carbon | gpt-6.1-terra |
| coder, inspector | claude-sonnet-5-5 | gemini-4-carbon | gpt-6.1-sol |
| conflict-resolver, debugger, verifier | claude-sonnet-5-5 | gemini-4-carbon | gpt-6.1-terra |
| investigator, demo-explorer | claude-sonnet-5-5 | gemini-4-hydrogen | gpt-5.6-luna |

Per host, in `config/chantier.defaults.yml`:

- `t3code`: the three columns as bare identifiers (no provider instance name). They replace every
  `inherit`. `gemini-4-neon`, `gemini-4-carbon`, `gemini-4-hydrogen` and `claude-fable-5-2` were
  read from this machine's T3 Code (`orchestrator_capabilities`, 2026-12-08). The OpenAI
  identifiers were not: the Codex provider is disabled here.
- `claude`: the Claude column only, as the host runs no other model. The one change of a preferred
  model is the Retro critic's: Opus 5.5 to Fable 5.2, effort medium.
- `copilot`: Q1 decides. `gemini-4-neon` is not in `playbook/copilot-models.json`, so a Copilot
  list never holds it, and no other Gemini model stands in for it.

The agent files of `agents/` and `com.github.copilot/agents/` declare the first model of their
role's list (a test keeps them equal): `agents/retro-critic.md` moves to `claude-fable-5-2`.

## What changes

### 1. The configuration format

- `hosts.<host>.roles.<role>.model` and `.escalation` take one model, as today, or a list:
  `[a, b, c]` or `- a` lines. One model is a list of one. The `foreman` role takes a list for
  `model` too. `escalation` stays allowed only on the roles that carry one.
- Checks (`playbook/config.py`): the list is not empty; each entry is a model of that host by
  `models.resolve`; none twice; `inherit` stands alone, never in a list of two or more. Each
  refusal names file, line, role and key.
- `playbook/models.py`: `MODELS["claude"]` gains `claude-fable-5-2` ("Claude Fable 5.2", start
  value `fable`).
- Layers (`playbook/layers.py`): a stronger layer's value, one model or a list, replaces the weaker
  one whole, the shipped one included; `default` takes it back. Nothing is appended to a user's
  list. A role where the user set their own `agent` and no model keeps that agent's file's model:
  the shipped list does not apply to it. A role with only `effort`, `skills` or `tools` set keeps
  the shipped list.
- `hosts.<host>.fallback` is refused in every user layer, a `default` value included, with one
  line:
  `<file>:<line>: hosts.<host>.fallback is gone: write each role's list instead, hosts.<host>.roles.<role>.model: [<first>, <next>], and remove "fallback"`
- Remove `playbook/fallback.py`, `fallback_check.py`, `edit_fallback.py`,
  `plugin_files.read_fallback` and `lines.fallback_line`.

### 2. Which model is chosen

- One function: the chosen model of a role is the first entry of its list that is available. Every
  entry that passes the host's check is available, except on a session's word (below). `inherit`
  is always available.
- The CLI cannot see which providers a T3 Code user has, and gets no new read of T3 Code's store.
  The session that can see them tells it: `--offered <provider>/<model>`, repeatable, on
  `playbook` and `open`, from `orchestrator_capabilities` (its `search` for a listed model its
  short list omits), for enabled providers only.
  - A bare entry (`gemini-4-carbon`) is available when some offered pair has that model; the
    start is on the starting thread's provider when it offers it, else on the first offered pair.
  - A `<provider>/<model>` entry needs that exact pair.
  - With no `--offered`, `playbook` and `open` take the first entry and, on T3 Code, print one
    line `offered: not told (pass --offered <provider>/<model>)`.
  - On T3 Code every session that reads `playbook` to start or recommend a model passes
    `--offered`: the Chief of Staff (steering in direct mode too), the Griller (which starts the
    Spec-writer and the Spec critic) and `/chantier:configure`. `playbook --batch` prints what
    `open` recorded from its own `--offered`, so the Foreman and the Drivers pass none there.
- Consequence: Antigravity also offers `claude-opus-5-5` and `claude-sonnet-5-5`, so a user with
  that provider alone gets those where it offers them, and Gemini for the Retro critic (no Fable).
- No entry available: `playbook` prints `model=(none available: <entries>)` and one line
  `role "<role>": none of its models is available: <entries>; add one under hosts.<host>.roles.<role>.model`.
  `open` prints the same line and opens; the parent starts nothing for that role and reports the
  line.

### 3. What `playbook`, `open` and the Driver lines print

- `playbook` (`commands/rules.py`, `playbook/lines.py`) prints for every role, shipped or
  configured, the chosen model as `model=<start> (<id>, <name>)`, never `(its file's)` unless the
  role runs the user's own agent with no model. Then `next=<start values>` for the entries after
  it, `skipped=<entries> (not offered)` for those before it, and the layer of a user list. The
  escalation prints the same way (`escalation=`, `escalation-next=`), and so does `escalate:`.
- Example (T3 Code, only Antigravity's Gemini models offered):
  `coder: agent=coder model=antigravity/gemini-4-carbon (...) skipped=claude-sonnet-5-5 (not offered) next=gpt-6.1-terra escalation=antigravity/gemini-4-neon (...)`
- The `fallback:` line is gone.
- The start mode (`plugin`, `named`, `generic`) is judged on the chosen model: equal to the agent
  file's, no model needs to be passed.
- `open` (`commands/opening.py`) records for every role, the Foreman included, its list, its
  chosen model and its escalation list; `playbook --batch` prints them. The `team:` lines of
  `take`, `round` and `handoff` give every worker a Driver starts its model and `next=`, shipped
  ones included: a T3 Code worker must no longer fall to its agent file's Claude model.
- A batch recorded before this change stays readable: each recorded model is a list of one.
- Live or frozen list in a running batch: Q3.
- The board's Griller (`board/griller_host.py`) runs the chosen model of `board-griller`; the
  server walks no list.

### 4. The command `chantier models`

New command, declared beside `playbook` (`declare/`), role-free, built on the user's answer
model-lists-Q2, with no measured cost.

- `chantier models [--host claude|copilot|t3code]`: one line per role of the host, its `model`
  list and its `escalation` list, each with its layer (`defaults` for a shipped one). Writes
  nothing. Exit 2 on an invalid configuration, with `playbook`'s problem lines.
- `chantier models set <role> <model> [<model> ...] [--escalation] [--host ...]`: writes the list;
  `chantier models set <role> default` removes the key, back to the weaker layer. It goes through
  `playbook/edit.py`'s `edit_surface_file` (same checks, comments and other keys kept, nothing
  written on a refusal), prints the file written, the role's line, `applies at the next batch`
  (or as Q3 says) and, when a stronger layer holds the key, which file.
- It writes the surface's `projects/<name>/chantier.yaml`. Without an external surface: Q4.
- An agent runs `set` only on the user's word.

### 5. The web board and `/chantier:configure`

- Models tab (`clients/web/js/views/config.js`, `css/`, `i18n/en-*.js`, `fr-*.js`): each role's
  model and escalation is an ordered list the user adds to, removes from and reorders, with
  "inherited" to take it back; the Foreman's row too (no agent, no escalation). The per-host
  fallback block goes (`config-fallback.js`, `config-fallback.css`, their strings and help). Read
  `clients/web/DESIGN.md` first and keep it true.
- `playbook/edit.py`, `edit_text.py`, `board/config_api.py`, `hub/schemas.py`: a change's `value`
  for `model` or `escalation` may be a list; the `config@1` line holds the list as one text; the
  `fallback` change and its lines are removed. The published API: Q7. `docs/server-api.md` follows.
- `references/configure.md`, `skills/configure/SKILL.md`, `skills/chantier/SKILL.md`: topic 1 asks
  a list per role, the first being the preferred one; the "Fallbacks" topic goes; the write is
  `chantier models set` for models (effort and context size as today); descriptions say "models"
  and no longer "fallbacks".

### 6. The rule and the cards

- `references/floor.md`, line 3: "No model outside the role's list, shipped or the user's; no other
  tool or agent."
- `AGENTS.md`: the "No fallback but the user's own `fallback` list" bullet says the same, with the
  two triggers; its mentions of "each host's fallback list" in the board's rules go; the CLI scope
  names `chantier models` and its one write; the write rule lists it.
- `references/concepts.md`, "Starting an agent": the fallback block becomes the list rule:
  - only the parent that started an agent moves it along the list; the agent never switches itself;
  - the next entry is taken only when the host does not offer the model before, or when the exact
    text of a refusal or host failure says the model or its provider is unavailable or names a
    limit. Any other refusal is reported as today;
  - the start takes the first entry not yet skipped or refused, as printed; the escalated start
    walks the escalation list, skipping a model already tried;
  - list exhausted: stop and report each entry with its exact text;
  - said, never silent: the note `fallback: <role> on <model>; <model> refused|unavailable: <text>`,
    and the user told afterwards, never asked first;
  - a later start takes the first model again.
- CR-581's rule (`chief-of-staff.md`, `concepts.md`, `foreman.md`) keeps its question and yes. What
  is already a yes: an entry of the role's `model` or `escalation` list, shipped or the user's,
  taken in the list's order. A model outside the list needs the yes.
- Follow the same wording in `chief-of-staff.md` (the limit paragraph: Q5), `topics/config.md`,
  `escalation.md`, `host-turn-end.md`, `lost-restart.md`, `trouble-worker.md`, `foreman-start.md`
  (the Foreman restarts on the next entry of its list). Keep the added text short and update the
  pinned byte figures only as far as needed.
- `--offered` on T3 Code (section 2): every card that has a session read `playbook` or run `open`
  to start or recommend a model says to pass it, built as `$CHANTIER host models` says:
  `topics/config.md`, `topics/grill-specify.md`, `topics/grill-critic-steps.md`,
  `topics/demo.md`, `topics/batch-plan-show.md` (it reads `playbook`), the cards that run `open`
  (`topics/foreman-start.md`, `chief-of-staff.md`, `topics/batch-plan-mode.md` for direct mode),
  `griller-skill.md` (the desktop Griller; the
  board's Griller card, `griller.md`, starts no agent and is unchanged here) and `configure.md`
  (its "Read first" reads `host models` before `playbook`, and both its reads of `playbook` pass
  `--offered`).

### 7. Host rows (`references/hosts/*.json`)

- `fallback-start` (name becomes "Start the next model of a role's list") and `models`, all three.
- `t3code.json`:
  - `models`: no longer "every role is `inherit`"; how to build `--offered`; its `roles` gain
    `griller` beside `chief-of-staff` and `foreman`, and `start-spec-writer`'s gain `griller`
    too (`start-spec-critic` already names it);
  - `model-at-start`, `start-driver`: bare identifiers, the provider chosen as in section 2; a
    non-Claude worker goes by `delegate_task`;
  - `effort-at-start`: the printed effort goes in the provider's own reasoning option as
    `orchestrator_capabilities` lists it (`effort` on Claude, `thought_level` on Antigravity);
    neither, or no such value: start without it and say one line. Without this the Gemini Drivers
    and Foreman of the table run at the default `high`;
  - `start-foreman`, `start-spec-writer`, `start-spec-critic`, `start-retro-critic`: the printed
    model, no longer "when not `inherit`".
- `claude-code.json`, `copilot.json`: where a row says to pass a model "only when printed", it
  stays true; `models` says the lists and, on Claude Code, Fable for the Retro critic.
- A row marked `proved` keeps the mark only for what a real start was seen to do.

### 8. Documentation

`docs/agents-and-models.md` ("Models" table with the three columns, "Fallbacks" replaced by the
list rule, the yaml example, `chantier models`, T3 Code's defaults), `docs/web-board.md`,
`docs/server-api.md`, `docs/hosts.md`, `docs/protective-rules.md`, `docs/use-cases.md`,
`docs/tutorial-claude-code.md`, `README.md`, `CONTRIBUTING.md`: every present-tense mention of the
`fallback` list or of T3 Code's `inherit` default. Release notes, eval results and old proofs stay
as they are.

In `docs/agents-and-models.md`, two more paragraphs become wrong with the Retro critic on Fable at
medium:

- the **Effort** paragraph: the shipped `medium` is no longer for the Drivers alone; it names the
  Retro critic too (and the Foreman, already shipped at `medium`), on the hosts where the defaults
  set it (T3 Code's Retro critic as Q2 says);
- the default-models paragraph ("By default every role but ... runs Sonnet 5.5 on Claude Code"):
  it says which roles run Opus 5.5 and that the Retro critic runs Fable 5.2.

## Out of scope

- Strength levels, or any model chantier picks outside the lists.
- Querying a host or provider from the CLI.
- Prices for Gemini and OpenAI models (a project's `prices:` stays the way).
- The retro critic's bar and card (its own CR); "Fable on request" for the Spec critic stays.
- A model list for the Chief of Staff's or the Griller's own session.
- Effort per list entry; showing or editing effort on the board.
- The Copilot catalog (`copilot-models.json`): not edited by hand.
- A real limit on a host (it cannot be provoked on demand).

## Evidence

- `just check` (Linux, macOS, Windows), `just roles`, `just eval-dry-run` in the worktree (CLI
  `src/` changes); the pipeline's `just scenario (ubuntu-latest)`; the local `scenario` long gate
  as the project's rules ask by batch mode.
- Tests (`skills/chantier/scripts/cli/tests/`), few and parametrized, reading the shipped
  `config/chantier.defaults.yml` and agent files at the head under test:
  - every role of every host has a list equal to the table; its first entry is the agent file's
    model (`claude`, `copilot`);
  - the choice: all offered, Gemini only, OpenAI only, none; `<provider>/<model>`; no `--offered`;
  - refusals (prepared texts): `fallback` present or `default`, empty list, duplicate, `inherit`
    in a list, a model unknown on the host;
  - a user list replaces the shipped one; `default` brings it back;
  - a batch record of the old shape reads;
  - `models` and `models set`, `default` included, and nothing written on a refusal;
  - the board view and a save of a list;
  - the shipped cards hold the new floor line and no `fallback` list wording.
  The `fallback` tests (`test_board_config_fallback.py` and the others) are replaced.
- Host and default matrix, `playbook` quoted from the worktree, one line per cell:

| Host | Shipped lists | User list in `chantier.yaml` |
|---|---|---|
| Claude Code | Claude column; Retro critic on Fable | replaces it, with its layer |
| T3 Code, Claude offered | Claude column | replaces it; none offered: the stop line |
| T3 Code, Gemini only | Gemini column, all 16 roles | replaces it |
| T3 Code, OpenAI only | OpenAI column | replaces it |
| Copilot | per Q1 | replaces it; own agent with a model refused as today |

- On T3 Code, one real start of a Gemini worker or Driver from a printed line, the model read back
  by `model-ran-on` (`providerInstanceId`, `model`, `executedModel`; `executedModel` was `null` on
  Antigravity, `docs/proofs/t3code.md`, so a `null` leaves only the recorded `model`, said as
  such). Antigravity is enabled here. The start passes `thought_level`; `model-ran-on` cannot read
  it back, so the PR quotes the call and lists the applied value as a known gap.
- Before the PR is ready, one real start of `chantier:retro-critic` on Fable under Claude Code,
  from a session that loads the worktree's plugin, the model it ran read from that agent's
  transcript (`claude-fable-5-2`). A refused start is reported with its exact text and the PR is
  not ready; no other model stands in. This is not a known gap.
- The Models tab against the view's data.
- Known gaps for the PR: OpenAI identifiers on T3 Code never seen; no real limit or unavailable
  model refusal seen; the `thought_level` a T3 Code start applied is not read back.

## Open questions for the Chief of Staff

- **Q1, Copilot.** Does the table apply to Copilot too? It would move Coder, Inspector, Verifier,
  Debugger, Conflict resolver, Investigator and Demo explorer from GPT models to Claude Sonnet 5.5,
  and the stack and release drivers from Opus 5.5 to Sonnet 5.5 (agent files included). A: yes,
  Claude first on every host (strong roles without Neon). B: Copilot keeps today's preferred
  models, with the others as later entries.
- **Q2, the Retro critic's effort.** The table writes "(medium)" for Fable only, and effort is one
  value per role. On T3 Code, do Neon and the OpenAI model also run at medium? A (recommended):
  yes, the role's effort is medium. B: no effort for the role on T3 Code, each model at its own
  default (Fable's is medium there).
- **Q3, a running batch.** Today the `fallback` list is read live and the models are frozen with
  the batch. Is a list changed during a batch used by that batch? A (recommended): no, the whole
  list is frozen, from the next batch. B: yes, the lists are read live, so a user can add a model
  during a limit.
- **Q4, `models set` without an external surface.** The only file is then the code repository's
  root `chantier.yaml`, which chantier writes nowhere today. A: the command writes it. B: it
  refuses, as the board does, and the user or `/chantier:configure` edits the file.
- **Q5, the user's own session.** Today a limit on the Chief of Staff names the first model of the
  `fallback` list to resume on; the Chief of Staff has no list. A (recommended): it says the exact
  refusal and names no model. B: it names the next model of the Foreman's list.
- **Q6, Astra.** `playbook/copilot-models.json` lists `gpt-6-astra` ("GPT-6 Astra"). Is that the
  Astra meant? Until the user says so, GPT-6.1 Sol stands there.
- **Q7, the published API.** Dropping the `fallback` field of `config.get` is, by
  `docs/server-api.md`, protocol 2. A (recommended): stay protocol 1, keep the field always empty
  and refuse its change with the line of section 1; `model` gains a `list` field and its
  `effective` stays the chosen model. B: protocol 2, the field removed.
