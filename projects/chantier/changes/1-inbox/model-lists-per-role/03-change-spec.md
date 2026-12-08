# Model lists per role: Claude first, Gemini and OpenAI alternatives

## Goal

Which models a user can run depends on the harness and the provider, and that is the normal case.
chantier ships, for every role, an ordered list of models: Claude preferred, Gemini and OpenAI as
alternatives. A T3 Code user with only Gemini has a working default for every role, the Foreman
included. The user changes the lists in `chantier.yaml` (or through `/chantier:configure`). At each
start, `brief` gives the prompt, the model to use, the next ones and the effort, read now, so a
change applies at the next start. The lists replace the per-host `fallback` list.

Builds on `foreman-model-without-asking` (CR-581, `depends.json`), merged into main on 2026-12-08
(`e468ece6`): the `foreman` session role (`session_model` in `roles.yaml`, keys `model` and `effort`
only), its `foreman:` line (`plugin_sessions.py`, `playbook/lines.py` `session_line`) and its rule on
asking before another model. No release holds CR-581 without this CR, nor this CR without `models-command-and-editor`, stacked above it (the `chantier models`
command and the board's list editor). The retro critic's CR sets no model: this CR delivers the
critic's list.

## Decisions (02-answers.md, by point)

1. Several model ranges are normal: shipped per role, Claude preferred, Gemini and OpenAI
   alternatives; a Gemini-only T3 Code user gets a default for every role; configurable in the
   yaml, the CLI or the UI (CLI and UI editing: point 11 moves them to the second CR).
2. Its own CR.
3. A list of models written role by role, not strength levels.
4. The next model is taken when the one before is not available on the host, or a limit refuses it;
   `playbook` shows the one chosen.
5. The Chief of Staff proposed the table; the user validated it, corrected.
6. A CLI command reads and sets the lists: in the second CR (point 11).
7. The user's list replaces the shipped one; with none of its models available chantier stops and
   says so.
8. Gemini strength: Hydrogen < Carbon < Neon.
9. The per-host `fallback` list is replaced; a yaml that still holds `fallback` is refused with one
   line saying how to write it.
10. Grilled enough. CR-581's yes rule stays; no release holds CR-581 without this CR. Its GPT-6.1
    Sol stand-in is superseded by point 13, its rule's wording by point 14.
11. Two CRs. This one: the list format, the shipped lists, the choice, the rules, host rows and
    docs, and only what the board needs to show lists and drop the fallback block.
12. Copilot accepts a list per role like every host (deprecations, internal models); its shipped
    preferred models do not change here (a list of one each); its shipped lists are grilled later.
13. The OpenAI entry of the strong roles and of the escalations is GPT-6.2 Astra, else the closest
    Astra.
14. "No model outside the role's list without the user's yes to that model."
15. A listed model is matched against the offered ids with `.` and `-` in a version treated as the
    same; the provider's own spelling is printed for the start; a `model_unavailable` refusal
    moves to the next entry; none left: stop and say it.
16. The parent that starts the agent keeps its own provider when it offers the model.
17. A limit on the Chief of Staff's own session: it gives the exact refusal and names no model.
18. The lists are read live; a change applies at the next start.
19. The Retro critic's `medium` effort applies to whichever model of its list runs; the published
    API stays protocol 1, the `fallback` field kept and always empty.
20. At a start one command only, `brief`, gives the prompt, the chosen model, the next ones and the
    effort, read live; `playbook` stays for looking at and checking the setting, and no start
    depends on it.
21. A Copilot user's list accepts any well-formed identifier, in the catalog or not; a refusal at
    the start moves to the next entry; a typo shows only at the start.
22. The Astra entry is `gpt-6.2-astra` only; `gpt-6-astra` is not added.
23. An escalation with no usable model stops that unit: chantier says which models failed and asks
    the user.
24. A T3 Code user with none of the three families: stop, and the line also says that
    `model: inherit` runs the parent's model.

## The shipped lists

| Roles | 1. Claude | 2. Gemini | 3. OpenAI |
|---|---|---|---|
| retro-critic (effort medium) | claude-fable-5-2 | gemini-4-neon | gpt-6.2-astra |
| spec-writer, spec-critic, board-griller | claude-opus-5-5 | gemini-4-neon | gpt-6.2-astra |
| `escalation` of coder, debugger, conflict-resolver | claude-opus-5-5 | gemini-4-neon | gpt-6.2-astra |
| foreman (effort medium) | claude-sonnet-5-5 | gemini-4-carbon | gpt-6.1-terra |
| cr-, stack-, release-, qa-driver (effort medium) | claude-sonnet-5-5 | gemini-4-carbon | gpt-6.1-terra |
| coder, inspector | claude-sonnet-5-5 | gemini-4-carbon | gpt-6.1-sol |
| conflict-resolver, debugger, verifier | claude-sonnet-5-5 | gemini-4-carbon | gpt-6.1-terra |
| investigator, demo-explorer | claude-sonnet-5-5 | gemini-4-hydrogen | gpt-5.6-luna |

Per host, in `config/chantier.defaults.yml`:

- `t3code`: the three columns as bare identifiers (no provider instance name), replacing every
  `inherit` (and CR-581's single Foreman model).
- `claude`: the Claude column only, as the host runs no other model. The one change of a preferred
  model is the Retro critic's: Opus 5.5 to Fable 5.2.
- `copilot`: unchanged models, each a list of one, escalations and CR-581's Foreman included.
- Effort: the Retro critic gains `effort: medium` on `claude` and `t3code`; Copilot takes no effort.

The agent files of `agents/` declare the first model of their role's list (a test keeps them
equal): `agents/retro-critic.md` moves to `claude-fable-5-2`. `com.github.copilot/agents/` does not
change.

Identifiers, as checked on 2026-12-08:

- `claude-*` and `gemini-4-neon|carbon|hydrogen`: read from this machine's T3 Code
  (`orchestrator_capabilities`). Its `antigravity` provider also offers `claude-opus-5-5` and
  `claude-sonnet-5-5`, so on this machine "Gemini only" is told by `--offered`, not by the provider.
- `thought_level`, same read: `gemini-4-neon` and `gemini-4-hydrogen` take `low`, `medium`, `high`,
  `xhigh`; `gemini-4-carbon` takes `low`, `medium`, `high`; all default to `high`.
- `gpt-6.2-astra`: it exists as OpenAI's identifier (public web search naming OpenAI's models
  page), and is the Copilot spelling the user gave. It is the only Astra entry (point 22). It is not
  in `playbook/copilot-models.json`, which holds `gpt-6-astra`.
- `gpt-6.1-sol`, `gpt-6.1-terra`, `gpt-5.6-luna`: in `copilot-models.json`.
- Not checked: any OpenAI identifier on T3 Code (the Codex provider is disabled here).

## What changes

Paths under `skills/chantier/scripts/cli/src/chantier/` unless said.

### 1. The configuration format

- `hosts.<host>.roles.<role>.model` and `.escalation` take one model, as today, or a list
  (`[a, b, c]` or `- a` lines). One model is a list of one. The `foreman` role takes a list for
  `model`. `escalation` stays allowed only on the roles whose shipped defaults carry one.
- Checks (`playbook/config.py`): the list is not empty; each entry is a model of that host by
  `models.resolve`; none twice; `inherit` stands alone. Each refusal names file, line, role and key.
- Copilot identifiers (`playbook/models.py`, `resolve`), for `model` and `escalation`, one value or
  a list:
  - a name or short name that matches one model of `copilot-models.json` is that model, as today;
    one that matches several stays refused as ambiguous;
  - a name that matches none is accepted as written when it is well formed: one run of
    `A-Z a-z 0-9 . _ : @ -` holding a letter (no space, no `/`). It is its own display name and
    start value;
  - a malformed one is refused with one line naming it, and `inherit` stays refused on Copilot;
  - nothing checks that the identifier exists, and nothing warns: a typo shows only at the start.
  - Claude Code's table and T3 Code's check do not change. The shipped Copilot defaults stay in the
    catalog.
- `playbook/models.py`: `MODELS["claude"]` gains `claude-fable-5-2` ("Claude Fable 5.2", start
  value `fable`). Its price is already in `costs/transcripts.py`.
- Layers (`playbook/layers.py`, `escalation.py`): a stronger layer's value replaces the weaker one
  whole, the shipped one included; nothing is appended; `default` takes it back. A role where the
  user set their own `agent` and no model keeps that agent's file's model: the shipped list does
  not apply. A role with only `effort`, `skills` or `tools` set keeps the shipped list.
- Copilot: a user's list of several is accepted. The user's own agent with a model stays refused.
- `hosts.<host>.fallback` is refused in every user layer, a `default` value included:
  `<file>:<line>: hosts.<host>.fallback is gone: write each role's list instead, hosts.<host>.roles.<role>.model: [<first>, <next>], and remove "fallback"`
- Remove `playbook/fallback.py`, `fallback_check.py`, `edit_fallback.py`,
  `plugin_files.read_fallback` and `lines.fallback_line`.

### 2. Which model is chosen

One function, used by `brief`, `playbook` and the board's Griller.

- The chosen model is the first entry of the role's list that is available. The next ones are the
  available entries after it.
- Without an offered list, every entry is available. On Claude Code and Copilot that is always so:
  there, an unavailable model is learnt from the host's refusal.
- On T3 Code the starting session says what it sees (the CLI reads nothing new of T3 Code):
  - `--offered <provider>/<model>`, repeatable: the pairs of the enabled providers, from
    `orchestrator_capabilities`;
  - `--provider <provider>`: the starting thread's own provider instance.
  - A bare entry matches an offered model with `.` and `-` in the version treated as the same. A
    `<provider>/<model>` entry needs that provider and, by the same match, that model. `inherit` is
    always available.
  - The pair used is on `--provider` when it offers the model, else the first offered pair that
    does. It is printed in the provider's own offered spelling, for chosen and next entries alike.
  - Without `--offered`: the list as written, and the line
    `offered: not told (pass --offered <provider>/<model>)`.
  - A skipped entry that the short list of `orchestrator_capabilities` may omit: the session looks
    it up with `search` and runs the command again.
- `--offered` and `--provider` on another host are refused with one line.
- No entry of a `model` list available (only T3 Code can say so, from `--offered`):
  `role "<role>": none of its models is available: <entries>; add one under hosts.t3code.roles.<role>.model, or set model: inherit there to run the parent's model`.
  It is the same line for a shipped list and a user's. `brief` refuses with it (exit 2) and gives no
  prompt; `playbook` prints it. When the list is instead used up by refusals at the start, the
  parent's report on T3 Code ends with the same two ways out.
- No entry of an `escalation` list available does not stop the role's ordinary start:
  `escalation: none of its models is available: <entries>`. The unit stops when the escalation is
  due (section 6).

### 3. `brief` gives each start

`commands/brief.py`, `declare/brief.py`.

- For every role that has a configured model on the host (agents, Drivers and the Foreman; not the
  Chief of Staff or the Griller), `brief` prints the short prompt as today, then a block that is not
  part of the prompt:

  ```text
  Read <brief file> whole, first.
  === start (not part of the prompt)
  agent: coder
  model: antigravity/gemini-4-carbon next=codex/gpt-6.1-sol skipped=claude-sonnet-5-5 (not offered)
  escalation: antigravity/gemini-4-neon next=codex/gpt-6.2-astra skipped=claude-opus-5-5 (not offered)
  effort: high
  ```

  - `model:` and `escalation:` name the start value (on Claude Code the alias, as
    `sonnet (claude-sonnet-5-5, Claude Sonnet 5.5)`), `next=` the following ones in order;
    `escalation:` only for a role that has one; `(its file's)` only for the user's own agent with
    no model.
  - `effort:` the role's, else for a role a Driver starts the host's default
    (`models.WORKER_EFFORT`), else no line. No line on Copilot.
  - `agent:` the plugin's, the user's, or `(generic)`.
- The lists and the effort are read now from the configuration, in a batch or not. An invalid
  configuration refuses the `brief` with its problem lines; nothing recorded stands in. The agent,
  skills and tools stay those the batch opened with.
- Copilot: whether a start is generic is judged per entry on the model's difference from the agent
  file's. The start block marks each generic entry `(generic)`, and the brief file holds the
  contract lines whenever any entry of either list is generic.
- `brief foreman --batch <b> --epoch <n>`: the Chief of Staff runs it before starting or restarting
  the Foreman, and takes the model and effort from its start block; the Foreman's prompt stays the
  one `help foreman-start` composes.
- `brief` still records nothing and renews no lease.
- Everything that reads `brief`'s output (cards, tests, `evals/kit/`) takes the prompt above the
  `=== start` line.

### 4. The other lines

- `playbook` (`commands/rules.py`, `playbook/lines.py`, `plugin_sessions.py` for the `foreman:`
  line): for every role, shipped or configured, the chosen model, `next=`, `skipped=`, the escalation the same way, and the layer of a user list. It
  takes `--offered` and `--provider` as above. `playbook --batch` prints the models and effort read
  live, and the agents, skills and tools as the batch opened with. The `fallback:` line is gone.
- The `team:` lines of `take`, `round` and `handoff` (and a Driver's `Team:` line) keep agent,
  skills, tools and review steps; they no longer carry a model, an escalation or an effort.
- `open` (`commands/opening.py`) no longer freezes models, escalation or effort for starts. A batch
  recorded before this change stays readable; its recorded models are not used to start anything.
- The board's Griller (`board/griller_host.py`) runs the first model of `board-griller`'s list and
  its effort, read at each run; the server walks no list.
- `config@1` wording (`board/config_api.py`, `hub/schemas.py`): a model or escalation change
  "applies at the next start"; agent changes and limits keep their wording; old journal lines with
  a `.fallback` key stay readable.

### 5. The web board

Only what shows lists and drops the fallback block. Read `clients/web/DESIGN.md` first and keep it
true.

- Models tab (`clients/web/js/views/config.js`, `css/`, `i18n/en-*.js`, `fr-*.js`): a model or
  escalation with several entries is shown as the ordered list, not editable (the editor is the
  second CR's), with the layer that set it. A one-entry value keeps today's control, which already
  shows a model that is not in the catalog as written (a Copilot one included, with no plans).
- Remove `config-fallback.js`, `config-fallback.css`, their strings and help.
- Published API (`playbook/edit.py`, `edit_text.py`, `board/config_api.py`), protocol 1:
  `model` and `escalation` gain a `list` field, `effective` is the first entry; the `fallback`
  field stays, always empty; a change of `fallback` is refused with the line of section 1.
  `docs/server-api.md` follows.

### 6. The rules and the cards

- `references/floor.md`, line 3: "No model outside the role's list without the user's yes to that
  model; no look-alike tool or agent."
- `AGENTS.md`: the "No fallback but the user's own `fallback` list" bullet says the same, with the
  list's two triggers; "each host's fallback list" leaves the board's rules; `brief`'s paragraph
  names the start block, `--offered` and `--provider`.
- `references/concepts.md`, "Starting an agent" and "Escalation":
  - the parent runs `brief` for each start and passes the model and effort of its start block; the
    prompt it passes ends before `=== start`; on T3 Code it passes `--offered` and `--provider`;
  - only the parent that started an agent moves it along the list; the agent never switches itself;
  - the next entry (`next=`) is taken only when the host does not offer the model before, or when
    the exact text of a refusal or host failure says the model or its provider is unavailable
    (T3 Code's `model_unavailable` among them), or that the host does not know or refuses that
    model's identifier (a typo in a Copilot list included), or names a limit. Any other refusal is
    reported as today;
  - the escalated start walks the `escalation:` list, skipping a model already tried;
  - list exhausted: stop and report each entry with its exact text;
  - an escalation with no usable model (none offered, or each refused or already tried) stops that
    unit: no start on the ordinary model or any other. It names each model with why it failed and
    asks the user. A Driver: `handback <cr> blocked question: <role> escalation: no model can start: <model>: <why>; …`.
    The stack driver: `msg steering anomaly` with the same text. The steering session puts the
    question to the user; other units go on. A role that has no escalation at all keeps today's
    rule (the usual route, note `no escalation on this host`, no stop);
  - said, never silent: the note `fallback: <role> on <model>; <model> refused|unavailable: <text>`
    and the user told afterwards, never asked first;
  - a later start runs `brief` again and so takes the first model again.
- CR-581's rule (`chief-of-staff.md` rule 6, `concepts.md`, "Starting an agent"): an entry of the
  role's `model` or `escalation` list, shipped or the user's, taken in order, needs no question. A
  model outside the list needs the user's yes to that role and that model.
- CR-581's wording that reads `playbook` at a start now reads `brief`'s start block:
  `chief-of-staff.md` rule 6 ("only with the model and effort of `playbook`'s `foreman:` line") and
  its rule on an agent's prompt, `foreman.md` "Starting Drivers", `concepts.md` "Starting an agent"
  and `topics/foreman-start.md` step 4.
- `chief-of-staff.md`, its own session refused for a limit: it says the exact refusal, names no
  model and starts nothing. The Griller's and the board Griller's sessions never switch.
- The Foreman ended by a limit restarts on the next entry of its list (`topics/foreman-start.md`,
  whose step 4 takes model and effort from `brief foreman`, and whose `Team:` lines carry no model).
- Follow in `topics/config.md`, `escalation.md`, `trouble-worker.md`, `cr-workers.md`,
  `host-turn-end.md`, `lost-restart.md`, `grill-specify.md`, `grill-critic-steps.md`,
  `grill-critic.md`, `demo.md`, `retro-critic*.md` where they start the critic,
  `griller-skill.md`, and any other card that has a parent take a model or effort from `playbook`
  or a `team:` line. Keep the added text short; move the pinned byte figures only as needed.
- `references/configure.md`, `skills/configure/SKILL.md`, `skills/chantier/SKILL.md`: topic 1 asks
  an ordered list per role, the first preferred; the "Fallbacks" topic goes; the write stays the
  agent's own file edit after the user's yes; "When it applies" says models and effort apply at the
  next start; on T3 Code it reads `host models` first and both its `playbook` reads pass
  `--offered` and `--provider`; descriptions drop "fallbacks".

### 7. Host rows (`references/hosts/*.json`)

- `fallback-start` (name: "Start the next model of a role's list") and `models`, all three hosts.
- `t3code.json`:
  - `models`: no longer "every role is `inherit`"; how to build `--offered` and `--provider`; its
    roles include every role that starts an agent, `griller` and the Drivers too;
  - `model-at-start`, `start-driver`: the printed pair; a worker of another provider goes by
    `delegate_task`; `model_unavailable` moves to the next entry;
  - `effort-at-start`: the printed effort goes in the provider's own reasoning option as
    `orchestrator_capabilities` lists it (`effort` on Claude, `thought_level` on Antigravity);
    none, or no such value: start without it and say one line;
  - `start-foreman`, `start-spec-writer`, `start-spec-critic`, `start-retro-critic`: the model of
    `brief`'s start block, no longer "when not `inherit`"; `start-spec-writer`'s roles gain
    `griller`;
  - `start-foreman` (CR-581's lines): "a bare id being Claude's" goes, as `brief` prints the pair; a
    provider or model the host lacks moves to the next entry, not "start nothing"; a missing effort
    option still starts nothing, as CR-581 says (`thought_level` counts as the effort option);
  - `model-at-start`: "disabled or absent, stop and report" becomes the next entry of the list;
  - a printed `inherit` runs the parent's model for every role (point 24): a Driver, spec role or
    critic by `delegate_task` with no model, the Foreman by `t3_thread_launch` with no model, and a
    worker by `delegate_task` with no model too. Today's "no `model`, the agent file's model runs"
    for a worker (`start-driver`'s `Agent` way, `model-at-start`) applies only when no model is
    printed (the user's own agent).
- `claude-code.json`, `copilot.json`: every "only when `$CHANTIER playbook` printed one" becomes
  `brief`'s start block; `models` says the lists and, on Claude Code, Fable for the Retro critic.
- `copilot.json`: `models` says the catalog names the known identifiers and a user's list may name
  another; `fallback-start` says a refused identifier moves to the next entry. `model-ran-on` keeps
  its rule: a start that ran another model than the printed one is stopped and reported.
- A row marked `proved` keeps the mark only for what a real start was seen to do.

### 8. Documentation

`docs/agents-and-models.md` ("Models" table with the three columns; "Fallbacks" replaced by the list
rule; the yaml example; T3 Code's defaults; when a change applies), `docs/web-board.md`,
`docs/server-api.md`, `docs/hosts.md`, `docs/protective-rules.md`, `docs/use-cases.md`,
`docs/tutorial-claude-code.md`, `README.md`, `CONTRIBUTING.md`: every present-tense mention of the
`fallback` list, of T3 Code's `inherit` default or of models frozen with a batch. Release notes,
eval results and old proofs stay.

In `docs/agents-and-models.md`, also:

- the **Effort** paragraph: the shipped `medium` is the Drivers', the Foreman's and the Retro
  critic's, on Claude Code and T3 Code;
- the default-models paragraph: which roles run Opus 5.5, and that the Retro critic runs Fable 5.2;
- what `inherit` means on T3 Code (section 7): the parent's model for a worker too;
- the configuration check's paragraph ("it refuses an unknown role, key or model"): on Copilot a
  well-formed identifier outside GitHub's tables is accepted as written, a typo shows only at the
  start, and an ambiguous short name stays refused.

`docs/proofs/t3code.md` records, dated 2026-12-08: the three trials of point 15 (`delegate_task`:
`claudeAgent` with `claude-sonnet-5.5` ran `claude-sonnet-5-5`; `antigravity` with
`claude-sonnet-5.5` and `claudeAgent` with `gpt-6.2-astra` refused with `model_unavailable`, the
advertised models named) and the `thought_level` values listed above.

## Out of scope

- The `chantier models` command and the board's list editor (`models-command-and-editor`).
- Which shipped lists Copilot gets (grilled later); `copilot-models.json` is not edited by hand.
- Strength levels, or any model chantier picks outside the lists.
- Querying a host or provider from the CLI, or checking that a Copilot identifier exists.
- Prices for Gemini and OpenAI models (a project's `prices:` stays the way).
- The retro critic's bar and card (its own CR); "Fable on request" for the Spec critic stays.
- A model list for the Chief of Staff's or the Griller's own session.
- Effort per list entry; showing or editing effort on the board.
- A real limit on a host (it cannot be provoked on demand).

## Evidence

- `just check` (Linux, macOS, Windows), `just roles`, `just eval-dry-run` in the worktree; the
  pipeline's `just scenario (ubuntu-latest)`; the local `scenario` long gate as the project's rules
  ask by batch mode.
- Tests (`skills/chantier/scripts/cli/tests/`), few and parametrized, reading the shipped
  `config/chantier.defaults.yml`, agent files and cards at the head under test:
  - every role of every host has the lists above; the first entry is the agent file's model
    (`claude`, `copilot`);
  - the choice: all offered, Gemini only, OpenAI only, none; `<provider>/<model>`; `inherit`; no
    `--offered`; a `.` and `-` difference printing the offered spelling; `--provider` preferred;
    the flags refused off T3 Code; the none-available line names `model: inherit`; an escalation
    list with nothing offered leaves the ordinary start and says so;
  - refusals: `fallback` present or `default`, empty list, duplicate, `inherit` in a list, a model
    unknown on Claude Code, a malformed or ambiguous one and `inherit` on Copilot;
  - on Copilot, a user's list with an identifier outside the catalog is accepted, printed as
    written and marked `(generic)` in the start block;
  - a user list replaces the shipped one; `default` brings it back;
  - `brief`'s start block, escalation and effort included; a list changed after `open` shows in the
    next `brief`; the prompt above `=== start` keeps its first line;
  - a batch record of the old shape reads;
  - the board view of a list, and the `fallback` field empty and its change refused;
  - the shipped cards hold the new floor line, no `fallback` list wording and the stop on an
    escalation with no usable model.
  The `fallback` tests (`test_board_config_fallback.py` and the others) are replaced.
- Host and default matrix, `playbook` and one `brief` start block quoted from the worktree:

| Host | Shipped lists | User list in `chantier.yaml` |
|---|---|---|
| Claude Code | Claude column; Retro critic on Fable | replaces it, with its layer |
| T3 Code, Claude offered | Claude column | replaces it; none offered: the stop line |
| T3 Code, Gemini only | Gemini column, every role | replaces it |
| T3 Code, OpenAI only | OpenAI column | replaces it |
| Copilot | today's models, lists of one | replaces it; ids outside the catalog accepted; generic entries marked; own agent with a model refused |

- On T3 Code, one real start of a Gemini worker or Driver from a `brief` start block (with
  `--offered` naming Gemini pairs only), the model read
  back by `model-ran-on` (`providerInstanceId`, `model`, `executedModel`; `executedModel` was `null`
  on Antigravity, `docs/proofs/t3code.md`, so a `null` leaves only the recorded `model`, said as
  such). The start passes `thought_level`; nothing reads it back, so the PR quotes the call.
- Before the PR is ready, one real start of `chantier:retro-critic` on Fable under Claude Code, from
  a session that loads the worktree's plugin, the model read from that agent's transcript
  (`claude-fable-5-2`). A refused start is reported with its exact text and the PR is not ready; no
  other model stands in. This is not a known gap.
- The Models tab against the view's data.
- Known gaps for the PR: OpenAI identifiers never seen on T3 Code, nor any Copilot or OpenAI
  provider there; no real limit refusal seen; the applied `thought_level` is not read back; no
  Copilot start of an identifier outside the catalog was tried, so its refusal text is unseen; no
  Gemini batch (Foreman, Driver, then its workers) was run, unless one was seen, then said with its
  date; the board Griller's T3 Code list has no effect today (`board/griller_host.py` runs Claude
  Code only and refuses on T3 Code); no `inherit` worker was started by `delegate_task` from a
  Driver, unless one was seen.
