# /chantier:configure: a chat sets models and fallbacks

## Goal

A user sets chantier up for their harness by answering questions in the chat: `/chantier:configure` asks which model each role runs, which one or two fallback models take over when a limit (a weekly limit and the like) refuses the preferred model, and the context size when the project's configuration carries it. Each user has their own preferences; the command recommends from what the host offers, the user decides. After a full restatement and the user's yes, it edits the project's `chantier.yaml` (the file the board's Configuration page writes), then shows `playbook`. It adds no CLI command.

This is part (b) of `chantier-configure`. Part (a) (the CR that precedes this one, `order: after` it) owns the key `hosts.<host>.fallback`, its check, the `fallback:` line of `playbook`, the switch rule in the cards and the rewrite of "No fallback". Part (c) owns the Configuration page. This CR owns the skill, its card and the five-skill ripple.

## What this CR relies on from part (a)

Part (a) has joined first. At the head this CR rebases on, these exist, and this CR does not write them:

- the key `hosts.<host>.fallback` (an ordered list of one or more models of the host, no model twice, no `inherit` on T3 Code; `default` takes it back) and its refusals, named with file, line and reason;
- `playbook`'s `fallback:` line next to `escalate:`;
- the rule that the list is read live at each agent start, not frozen at `open` (part (a), answer 2 of the Chief of Staff's answers): a list added while a batch runs applies to the agents the batch starts afterwards; running agents are not touched;
- floor 3 and `AGENTS.md`'s last bullet already rewritten.

If one of these is missing at the head, the Driver stops and says so, and writes none of it (the CR's `after` is the guard).

## What changes

### 1. The skill `skills/configure/SKILL.md`

A new thin skill shaped like `skills/status/SKILL.md`:

- Front matter `name: configure`, an `icon` and `color` like the others', a `description` that says what it is for: setting up the project's models, fallbacks and context size by questions in the chat, in any session. Alphabetical place among the skills: `chantier`, `chief-of-staff`, `configure`, `griller`, `status`.
- `# chantier: configure`, then `chantier-version: <the current version>` (the same line as the other four, equal to `__version__` at the head; it is stamped afterwards by `scripts/version.py`, see section 4), then the `$CHANTIER` launch paragraph, word for word the one of the other four skills.
- `Cards: ../chantier/references/`; `CLI: ../chantier/scripts/cli/`.
- A body of a few lines: it takes no role, no seat, no epoch, no lease and no brief (it is not in `roles.yaml`); it runs in any session, with or without a batch; it writes one file only, after the user's yes; it reads [configure](../chantier/references/configure.md) and nothing else of chantier (not the router, not the Chief of Staff's card, not the introduction).

### 2. The card `skills/chantier/references/configure.md`

The skill's whole contract, in plain words and in this order. It names no host tool (`test_each_host_has_its_reference_and_the_cards_hold_no_host_tool`): a host's way of asking or listing is read through `$CHANTIER host <capability>`.

1. **Read first**, in this order: `$CHANTIER playbook` (the host the session runs under is on its first line; each role's agent and model, `escalate:`, the `fallback:` line, the limits, and any warning or refusal); `$CHANTIER host models` (what the host offers and what each role runs by default); `$CHANTIER host ask-questions` (the host's way of asking a series of questions: how many questions and options per call, the free answer). If `playbook` exits 2 (the configuration is invalid), the session reports its exact text and stops: it fixes nothing the user did not ask for. The session never types a model identifier from memory: it offers what these outputs list; the CLI's check judges the rest.
2. **Ask, one topic at a time, in the user's language**, each question with a recommendation marked as one and a way to keep the current value; a free answer is always possible:
   1. **Models.** First question: which roles' models to change (the printed roles, grouped by what they are for so the question fits the host's option limit; the user may name any role; the recommendation is "none, keep the defaults"). Then, for each role named, the model on the host the session runs under. The recommendation for a role is the shipped default `playbook` prints for it (on T3 Code `inherit`); the card says it is a recommendation, never an order, and that a stronger model costs more (the `cost` prices are the project's).
   2. **Fallbacks.** One ordered list for the project and the host (not per role). The card says in one sentence what it does: when a limit refuses a model, the session that starts the agent passes by itself to the next model of the list and tells the user afterwards; with no list chantier stops and reports as before; agents already running stay on the model they have; each agent started afterwards takes the preferred model again first. It recommends two models (it accepts one or more, the user may leave it empty), the first from a different model or provider than the preferred ones where the host offers one, so that one limit does not refuse both; the card claims nothing about which limits a host shares. It offers no model it did not list (never `inherit` on T3 Code: the check refuses it, a fallback that is the parent's own model is no fallback), and it says that a role that runs the user's own agent on Copilot has no fallback (`playbook` says so on that role's line).
   3. **Context size.** Asked only when `playbook`'s output names a context setting of the project's configuration. Today part (a) adds none and the Drivers' context settings are their own CR, so the session says in one line that there is nothing to set and moves on. When a CR adds the setting, the question is there already.
   4. **Not asked**: the batch limits (`specifying.parallel`, `batch.slots`), timing, prices, `ci`, `long_gate`, a role's agent, skills, tools and escalation. The session says where those are set (the board's Configuration page, or the Chief of Staff) when the user asks.
3. **Restate, then ask for the yes.** One restatement of every change: for each key, the effective value now and the new one, and the file it goes to; with a running batch, what applies when. Nothing is written before an explicit yes. A no, or a change of mind, goes back to the question concerned.
4. **Write**, by the session's own file tools, as the Chief of Staff already does on the user's word (`topics/config-p1.md`):
   - the file: in an external planning surface `projects/<name>/chantier.yaml` of the surface (the folder `$CHANTIER`'s `--project` names), the file the Configuration page writes; with no external surface, the code repository's root `chantier.yaml` (`chantier.yml` when that is the one present, never both); the file is created with only the changed keys when it does not exist;
   - the keys: `hosts.<host>.roles.<role>.model` for a model and `hosts.<host>.fallback` for the list, `<host>` as `playbook`'s first line names the host the session runs under (no other host is set by this command); a model or a list the user takes back to "inherited" is written `default` (never empty, never quoted), as the layer rules in `topics/config-p1.md` say;
   - how: only the lines that change, as a text edit that keeps every other key and comment of the file; no re-serialisation of the file; no other file written;
   - the session commits and pushes nothing (P18: the planning surface is committed and pushed by its writer, which picks the file up while the board runs; the session says whether the board runs when it knows); a refused write is reported with its exact text and `$CHANTIER access` is run before asking the user (floor 9, never worked around).
5. **Show the result**: run `$CHANTIER playbook` again and show the changed roles' lines, the `fallback:` line and every warning, in the user's language. A refusal of the CLI on the session's own edit is reported with its exact text: when it names the session's own line and the fix is plain it fixes that line once and runs `playbook` again; otherwise it puts back the previous text of the lines it changed, says so, and stops. If the printed effective value is not the one written because a stronger layer holds the key (the code repository's `chantier.yaml` over the surface's project file, `playbook` names the layer), it says which file holds it and asks the user whether to edit that file instead; it changes no second file unasked.
6. **When it applies**, said in the same message: a model change applies from the next batch (a running batch keeps the playbook it opened with); the fallback list applies to agents started from now on, even in a running batch (part (a): read at each start), and running agents keep their model; `playbook --batch <batch>` shows what a running batch opened with.

The card keeps itself short; the long lists (which role does what, how a limit is read, the switch rule) stay in the cards that hold them, and it points to them by name.

### 3. What the host rows say about the models

The v1 specification took `host models` for a printout of what each host offers. It is not: the `models` row of Claude Code names only the roles' defaults (Opus 5.5, Sonnet 5.5), Copilot's names the catalogue's rule and `just copilot-models`, which a user of the plugin may not have, and only T3 Code's names a way to list (`orchestrator_capabilities`). So that "recommendations by what the host offers" rests on real data, with no new command:

- `references/hosts/claude-code.json`, `models` row: the means gain one line naming the identifiers the CLI accepts, each with its display name, as `playbook/models.py`'s `MODELS["claude"]` holds them (the three Claude models: `claude-opus-5-5`, `claude-sonnet-5-5`, `claude-haiku-5-5`).
- `references/hosts/copilot.json`, `models` row: one line saying the session reads the shipped catalogue `skills/chantier/scripts/cli/src/chantier/playbook/copilot-models.json` (relative to the plugin root: each model's `id`, `name`, status and plans) for what the user's plan offers.
- `references/hosts/t3code.json`, `models` row: unchanged (it already names `orchestrator_capabilities`); the card says the session calls it once per thread.
- The marks stay as they are; a row not proved keeps ending with the "never tried for real here" sentence through `host`.

### 4. The five-skill ripple

Every place that lists or counts the skills, found by searching the repository at this head; each becomes five (`chantier`, `chief-of-staff`, `configure`, `griller`, `status`, in that order):

- `.github/plugin/plugin.json`: `skills` gains `./skills/configure`. `.claude-plugin/plugin.json` lists no skills (Claude Code reads the folder): unchanged.
- `scripts/install_t3code_skills.py`: `SKILLS`, the module's and function's docstrings ("four skills"); the `justfile` comment above `install-t3code-skills`.
- `scripts/version.py`: `TARGETS` gains `skills/configure/SKILL.md` with `^chantier-version: {V}$`, once.
- `skills/chantier/SKILL.md`: the `description` line that names the commands (`/chantier:chief-of-staff`, `/chantier:griller` start a role; `/chantier:status` gives the progress report) gains `/chantier:configure` ("sets up the models and fallbacks"). Its body is unchanged.
- Host rows, the three `skills` rows (`claude-code.json`, `copilot.json`, `t3code.json`) and the line of `copilot.json` that says "The four skills are declared in `.github/plugin/plugin.json`": the new name and "five". The `skills` row of T3 Code is marked `proved` for the four skills of the proof (`docs/proofs/t3code.md`, 2026-11-29); a fifth skill was never listed by a T3 Code thread, so that row becomes `untested` (default taken for the owner, see the questions). The dated proofs under `docs/proofs/` are not edited.
- `README.md`: "symlinking the four skills" (T3 Code install), the paragraph that lists the entries, and the table of what to say (a row for `/chantier:configure`: the questions about models and fallbacks, writes the project's `chantier.yaml` after your yes). `docs/tutorial-claude-code.md`: "This installs four skills" (five, with `configure` in the list; "fifteen agents" is unchanged) and one sentence next to the `/chantier:status` sentence. `docs/hosts.md` ("Expose the four skills"), `skills/chantier/references/topics/host-configuration-t3code.md` (its install step names four skills and their folders), `CONTRIBUTING.md` (the line that lists the thin skills, and the folder tree: `skills/configure/ ← /chantier:configure ... (thin: it loads configure.md)`). `docs/agents-and-models.md` gains one sentence pointing at the command as the way to set models and the fallback list from the chat.
- `AGENTS.md`: the long paragraph of what chantier writes names, among the project's `chantier.yaml` writes, "a `/chantier:configure` session's own edit of the project's `chantier.yaml`, after the user's yes (an agent's file edit, not the CLI's)", if part (a) did not already add it; the rest of that paragraph, and "each of the four skills" in the measure that built the launcher (a past measure), are not edited.
- Tests: `tests/test_plugin_files.py` (`test_four_skills_the_router_and_three_thin_ones_listed_by_copilot` and the check-line test: the names tuples, the Copilot manifest's list, the thin skills' links), `tests/test_launch_modes.py` (the launch-paragraph test and the checked-sync test: their loops and names), `tests/test_cli_stop.py` (the `floor 4` parametrization), each with `configure` added and "four" turned to "five" in the names; `tests/test_t3code_host.py` follows `SKILLS` and needs no edit.
- Not edited because still true: `hooks/register.tsx` (`configure` is neither a pane skill nor a role skill, so the Claude Code mod needs no change: no `just mod`), `skills/chantier/roles.yaml` (not a role), `evals/kit/behaviour.py` (it reads the skills folder), `.claude-plugin/plugin.json`, `topics/compacting-p2.md` and every card (a card sentence only where an old one becomes false: none does).

## Decisions of the owner (`02-answers.md`), none dropped

1. The command `/chantier:configure` sets the models, the context size and the like by questions and answers in the chat, in the user's harness, with recommendations (the owner's words in `intake/request.md`): sections 1 and 2.
2. At least one or two fallbacks (the same words): section 2.2, recommended at two, accepted at one or more.
3. Fallback switch is automatic, the user told afterwards (answer 1 of the parent CR): described by the card in one sentence, the rule itself is part (a)'s.
4. Preferences kept per project, in the project's configuration file (answer 3 of the parent): section 2.4.
5. The command sets models, fallbacks and context size when the project's configuration carries it, with recommendations by what the host offers, and not the batch limits (answer 5): sections 2.1 to 2.4 and section 3.
6. The command and the Configuration page write the same file (answer 7): the file and the keys of 2.4 are the page's.
7. The Chief of Staff's defaults of the night: an open point takes the cautious default noted below; a card sentence only where an old one becomes false; tests parametrized in existing files; the CR goes `after` the part (a) CR and below the release CR-524.

## Out of scope

- The key, its check, the print, the switch rule, the rewrite of "No fallback" (part (a)); the board's Configuration page and its help topics (part (c)); a new CLI command, a shared write path, or any change to `config.put`.
- The Drivers' context settings (their own CRs): no context key is added.
- A fallback list per role, a list shared by hosts, a model chosen or shipped by chantier, a switch of the user's own sessions.
- Setting another host than the one the session runs under; a role's agent, skills, tools or escalation; the batch limits, timing, prices, `ci` and `long_gate`.
- A measure of what the interview costs or of how a host words a limit refusal.

## Evidence

Few checks, parametrized, in existing files; each check on a shipped file reads that file at the head under test.

- **Five skills** (`tests/test_plugin_files.py`, `test_launch_modes.py`, `test_cli_stop.py`): `skills/configure/SKILL.md` exists with `name: configure`; the five skills hold the same launch paragraph and the same checked-sync line; the Copilot manifest's `skills` lists the five in order; the thin ones link `../chantier/references/` and `../chantier/scripts/cli/`; every link of the new skill and card resolves (`test_skill_and_references_links_resolve`).
- **The stamp** (`tests/test_plugin_files.py`, beside the check that reads `TARGETS`): a new case fails when a `skills/*/SKILL.md` has no `TARGETS` entry, and `chantier-version:` of `configure` equals `__version__` at the head.
- **The card** (`tests/test_plugin_files.py`, a case reading the shipped card): it names `playbook`, `host models`, `host ask-questions`, `hosts.<host>.fallback`, `hosts.<host>.roles.<role>.model`, `default`, `access`, the restatement before the write, the user's yes, "next batch" and "started from now on", and holds no host tool (the existing check over all cards).
- **The install script** (`tests/test_t3code_host.py`): `install_t3code_skills.py` links the five skills (it already follows `SKILLS`).
- **The host rows** (`tests/test_host_rows.py`): the `models` row of Claude Code names every `id` of `MODELS["claude"]`; the Copilot row names a catalogue file that exists in the plugin; the three `skills` rows name `configure`; the existing checks (marks, the "never tried for real here" sentence) still hold.
- **The rules** (`tests/test_card_homes.py` or the nearest existing file): `AGENTS.md` names the configure session's edit among the `chantier.yaml` writes; `docs/tutorial-claude-code.md`, `README.md`, `docs/hosts.md` and `CONTRIBUTING.md` no longer say "four skills".
- **Gates**: `just check` on Linux, macOS and Windows. `just eval-dry-run` is not owed (no change under the CLI's `src/` nor the eval kit); `just mod` is not owed (no change under `hooks/` or `types/`); the pipeline's `just scenario (ubuntu-latest)` job green at the PR's head and, before the PR is called ready, the local `chantier gate <cr> scenario` at its head (the cards change).
- **Known gaps for the PR**: the interview was never run in a real session on any host (no automated way to answer a host's question tool): the first real run is the proof, on Claude Code, Copilot and T3 Code each; the new `skills` row of T3 Code is `untested`; no screenshot is owed (the CR board pane is not touched).

## Questions for the Chief of Staff

Each is a default taken for the owner, to confirm or change at the join; none blocks the work.

1. **The T3 Code `skills` row**: it is `proved` for four skills. This CR turns it `untested` until a T3 Code thread lists the fifth. Keep that, or leave the mark and say "five" without a new proof?
2. **The host rows' model lists** (section 3): v1 took `host models` for a listing; it prints none. The default adds two lines of data to the Claude Code and Copilot rows and no CLI command. If the owner prefers a CLI listing (`host models` printing the host's accepted identifiers), it is a new measured-cost question, not decided here.
3. **`AGENTS.md`'s sentence about the configure session's edit**: this CR adds it unless part (a)'s spec already does. Does part (a)'s spec carry it, to avoid a double?
4. **A context question with no key**: the card's step "context size" is dormant and cannot be run by a test; it is checked only by its wording. Accepted?
