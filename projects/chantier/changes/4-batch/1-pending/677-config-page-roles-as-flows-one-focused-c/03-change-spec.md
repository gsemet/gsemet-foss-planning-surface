# Configuration on one page: role flows, one focused card, newest models

Short name: `config-flows`

## Goal

What the owner does most on Chantier Web's Configuration page is change a model. Today that means finding a row in one of three long tables, then reading identifiers. After this CR the whole configuration is one simple page: the roles are flows of small cards, a click on a card opens its choices under the flow, a model can be chosen as "Newest Opus" and then follows the newer versions by itself, and the settings (limits, timing) sit under the flows.

Visual reference: `prototypes/02-one-page/index.html`, with `page.png` beside it (the owner's go of 2026-12-24, 13:27). `picker.png` shows the model menu only: it was taken before the page became one and before the cards showed the fallback. The page before the change: `prototypes/00-current/`. `prototypes/01-flows/` is no longer a reference. The mock's data (versions, lists, example environments) is not real; its layout and behaviour are the reference, except for the differences listed under "Differences from the mock".

## Decisions of the grill

- D1. The page is shaped for choosing the model and effort of a role, or of a model family everywhere.
- D2. One single page, no tabs: Timing and Limits are sections under the flows. "Team" and "Settings" at the top are jump links.
- D3. Without a click, a role card shows the role, the model, the effort and the first fallback.
- D4. A "Newest <family>" choice follows the catalogue shipped with chantier. A newer model is used at once when chantier knows it, with a notification to the owner; no yes is asked first. An exact version can be pinned. This is the owner's yes, by family, to the rule "no model outside the role's list".
- D5. The whole configuration UI is reorganised to be simple and direct, not the Models tab alone.
- D6. This CR goes first and owns the page's layout and components. The "Environments" section comes later, in a small CR of its own under Settings, after "All projects"; that CR declares the dependency.
- D7. A model is replaced everywhere on one host at a time. That line offers no effort: the effort is set per role in the editor.
- D8. From the intent: roles as flows joined by arrows; the focused card edited below its flow, one row per choice ("First choice", "If not available", "Add a choice"); a one-line note when a role is shared; a dashed card for a step with no model; an "Outside the flows" section; chantier's own tokens and words, nothing copied from the reference tool; the file written only after the dry run and Save.

## What changes

Paths starting with `web/` are under `skills/chantier/scripts/cli/src/chantier/clients/web/`; those starting with `cli/` are under `skills/chantier/scripts/cli/src/chantier/`.

### 1. The page (`web/js/views/config*.js`, `web/css/views/config*.css`)

From top to bottom:

1. The title, and at its right the host selector: T3 Code, Claude Code, Copilot. The page shows one host at a time.
2. The jump links "Team" and "Settings".
3. The banner's lines as today (read-only, next batch, problems, gone roles), plus the note of section 5.
4. "Everywhere, replace <model> by <model>" (section 2).
5. The flows, with the editor under the flow of the focused card (section 3).
6. "Settings" (section 4).
7. Two closed `details`: "Other settings (read-only)" and "Files read", as today.
8. The Save bar when something changed; otherwise one line naming the files the page saves in.

The tab bar goes. The addresses `#limits` and `#timing` still work: they open the page at Settings and at the "Waiting" section.

The flows, in this order:

| Flow | Subtitle | Cards, in order |
| --- | --- | --- |
| Specify | From a request to a specification. | Griller (dashed, "Your own session") › `spec-writer` › `spec-critic` |
| Build | A change, coded, reviewed and proved. | `cr-driver` › `investigator` › `coder` › `inspector` › `verifier`; under "When something goes wrong": `debugger`, `conflict-resolver` |
| Study | A question answered with prototypes. Inspector and Verifier only if it opens a pull request. | `study-driver` › `inspector` › `verifier` › `study-reviewer` |
| Deliver | A finished batch, up to its release. | `stack-driver` › `demo-driver` › Merge (dashed, "Your yes") › `release-driver` › `retro-critic` |
| Outside the flows | Started only when needed. | `foreman`, `board-griller`, `qa-driver`, `pruning-driver` |

- The flows are layout data of the web client, one constant. A role `config.get` returns that no flow names is drawn in "Outside the flows", so a new role never disappears.
- A card shows the role's name; the provider's mark (`web/js/ui/logos.js`) and the first model; the effort when one is in effect; and "then <model>" when the list has a second entry. It shows what is in effect, the repository's file included. "Newest Opus" reads "Opus" on a card; an exact model reads with its version ("Opus 5.6"). Provider, name and version come from `web/js/model/models.js`; a model it does not know shows its identifier with no mark, and `inherit` reads "Parent's model".
- A card with an unsaved change carries a dot, and a card whose start is refused says so; both also in words for a screen reader.
- `inspector` and `verifier` appear in two flows and are one role each. The editor opens under the flow that was clicked; the other card of the same role is tinted.
- Cards are built by `web/js/ui/card.js` (a new variant, no second card builder), are reachable by keyboard and carry `aria-expanded`. A dashed card is not a button.
- On a phone the cards wrap two by two, the arrows go, the editor's rows stack, and nothing overflows sideways.

### 2. "Everywhere, replace"

- The first select lists the models the shown host's roles hold in effect, in `model` or `escalation` ("Newest Opus" and an exact Opus are two entries). The second offers the host's families and exact models. "Replace" is disabled while both are the same.
- It changes every `model` and `escalation` list of that host that holds the first model, at the same position. If a list would then name a model twice, the later entry is removed.
- It is one dry run; the Save bar names the roles that change, and Save writes them together. A list that came from a weaker layer is written whole in the project's file, as a role's own edit does today. A list the repository's file overrides is written too, and the page says it is overridden.

### 3. The editor of the focused card

- One card is in focus at a time; the Coder is when the page opens. A click on the focused card closes the editor.
- Head: the role's name and one sentence. For a role in several flows: "Also used in <flow>: a change here applies there too." The Board Griller's says that the Issue Griller uses the same models.
- Rows of `model`: "First choice", "If not available", then "Then" for each further one. Each row has the model button, "Move up" (not on the first) and "Remove" (not when it is the only one). "+ Add a choice" adds a row.
- For a role whose shipped defaults carry an escalation, a second group of the same rows, "If the task is hard".
- The model menu lists the host's families, grouped by provider: "Newest Opus", with "now 5.6" beside it. "Pin an exact version…" switches the menu to exact models: the host's catalogue (with the plans on Copilot), a typed identifier on T3 Code and Copilot, and on T3 Code "Use the parent's model" (`inherit`, alone in its list). A model already in the list is not offered. Escape closes the menu and gives the focus back.
- "Effort": Default, Low, Medium, High, X-high, Max, one setting per role. "Default" removes the key from the project's file; the control says what then applies ("medium", or the host's own). No effort control on Copilot, which refuses the key.
- A closed "Details" keeps what today's row shows and the card does not: the agent (editable as today; none for a session), how the role starts, each layer's value, "overridden by <path>", and "use the inherited value" for the models and the escalation.

### 4. Settings

| Section | Rows | Saved in |
| --- | --- | --- |
| Batches | Changes specified at once (`specifying.parallel`); Drivers in a new batch (`batch.slots`) | the project's file |
| Driver context | Compact at (`context.autocompact`); Hand back at (`context.maximum`), both in thousands of tokens | the project's file |
| All projects | Drivers at once, all projects together (`surface.slots`, empty: no limit); Keep a freed slot for its project (`surface.reservation`, in minutes) | the surface root's file |
| Waiting, on <host> | the host's timing, read-only | nothing |

- A field shows the value in effect. Emptying it removes the key, so the inherited value applies. A key the repository's file overrides says so.
- A shown unit never changes a value: 167,500 tokens reads 167.5 and is written 167500; `90s` reads 1.5 minutes. An untouched field is never written.
- "Compact at" keeps the sentence on Claude Code's limit that the page shows today, and the context warnings stay above the "Driver context" rows.
- "All projects" is absent with no planning surface, as today.
- "Waiting" shows, for the selected host, each setting once when its columns agree and once per column when they differ. When a wake is longer than its cache it shows "The wake is longer than the cache: each wake starts cold.", by the rule of `timing_warnings` (`cli/playbook/lines.py`), which `config.get` returns for each host.
- **One Save bar** for the whole page: "<n> changes: <names>", when they apply, Cancel and Save. Every control goes through the existing dry run first; a refusal shows the server's text and the control goes back to the value the page holds.
- The server keeps its rule that the surface keys are saved alone. With both kinds pending, Save sends the project's changes, then the surface's. If the second is refused, the page says what was saved, shows the refusal and keeps the rest pending.
- A stale file is handled as today, for the file concerned. A read-only page disables every control.

### 5. "Newest <family>"

**Name and resolution** (`cli/playbook/models.py`)

- Written form in a `chantier.yaml`: `newest-<family>`, for instance `model: [newest-opus, gemini-4-neon]`. `resolve(host, name)` turns it into the exact model, so `brief`, `playbook`, `models`, `models set` and the page all accept it, and a start always gets an exact model.
- It follows the catalogue shipped with chantier, never the network: a newer model is known once the installed chantier's catalogue holds it, and the next start uses it.

| Host | Families and their newest model |
| --- | --- |
| Claude Code | the entries of `MODELS["claude"]`. A bare `opus`, already accepted there, means the same and is shown the same |
| Copilot | the `copilot-models.json` entries with `release_status` `GA` and an identifier `claude-<family>-<version>`, `gemini-<version>-<family>` or `gpt-<version>-<family>`; the highest version, compared as numbers |
| T3 Code, which has no catalogue | the Claude families of `MODELS["claude"]`, and a small table in `models.py` for the others: neon, carbon, hydrogen, astra, sol, terra, luna, each with the identifier the shipped T3 Code lists hold |

- An unknown family is refused on every host, T3 Code and Copilot included, where any identifier is otherwise taken: `model "newest-foo": no family "foo" on T3 Code; known: newest-opus, ...`. `<provider>/newest-<family>` is refused too.
- A list that holds `newest-opus` and the identifier it resolves to is refused by today's "names the model twice" check. If a later release makes a pinned entry equal to a "newest" one, the configuration must not become invalid by itself: the later of the two is ignored, with a `config warning:` line.
- The file keeps the text as written. `chantier models` and `playbook` show the alias with its model. If the host does not offer the model at a start, the next entry is taken, by today's rule.
- `config/chantier.defaults.yml` and the agent files keep exact identifiers.

**Notification** (`cli/forge/schemas.py`, `schemas.json`, `cli/board/`)

- When the Board starts, for each project it serves, it compares the newest model of each family and host with the last ones recorded in the project's `forge-journal.jsonl`. When one is newer, or none is recorded yet, it appends one line of a new published type, `newest@1` (`source: board`): the full table, the moves (host, family, old, new, the roles that use it) and `wakes`.
- `wakes` is true only when a family that moved is used by a list in effect of the project. The first line is a record and wakes no one. An older chantier started later writes nothing, so two installs do not answer each other.
- Its text: `newer model in use: Newest Opus claude-opus-5-5 -> claude-opus-5-6 (T3 Code: spec-writer, coder escalation); applies at the next start; for the Chief of Staff: tell the user, act on nothing`. The watcher carries it as it carries a `config@1` line, and the card `skills/chantier/references/topics/watcher-events.md` names it with those lines.
- The Configuration page's banner shows the last move of a family still in use, with its date, so the owner sees it with no session open.
- No new file and no network. A start made by a newer chantier before the Board restarts uses the newer model at once; the notification comes when the Board restarts.

### 6. The board's configuration API

- `cli/playbook/edit.py`, `edit_write.py`, `cli/board/config_api.py`: `effort` joins the keys a change may name. Its value is one of the five efforts, or null to inherit; an unknown value, or any effort on Copilot, is refused with the texts of `effort.py`. An effort change is journaled as a `config@1` line and "applies at the next start"; `schemas_config.py` words it so.
- `config.get`: each role gains `effort` (`layers`, `effective`, `layer`, `allowed`); each model entry gains `alias` when it was written as a family; each host gains `families` (`[{alias, id, name}]`) and `timing_warnings`; the view gains `newest` (the last moves, for the banner). Existing fields stay.
- No new operation.

### 7. Words, rules and docs

- `web/js/i18n/en-board.js` and `fr-board.js`: every new word in both languages, starting from the mock's drafts; words no longer used are removed.
- `web/DESIGN.md`: the "Configuration page" sections and the sentence on the Models table at 760 px, rewritten for the single page, the card variant, the editor and the Save bar. No new token.
- `AGENTS.md`, the rule "No model outside the role's list": a `newest-<family>` entry the user wrote is their yes, by family, to the newer models it resolves to.
- `CONSTITUTION.md`: "`models`" (the alias, resolved from the shipped catalogue, with no network) and the Board's journal lines (`newest@1`).
- `docs/chantier-web.md` "Configuration"; `docs/agents-and-models.md` (the alias, the notification, the yes by family, the `models` command, and the sentence saying the page neither shows nor changes the efforts); `docs/server-api.md` (`config.get`, `config.put`); `docs/planning-folder.md` (the new type).
- `skills/chantier/references/configure.md`: one sentence saying a list may hold `newest-<family>`.
- `scripts/docs_screenshots.py`: `config()` opens `details.catalog` and the second `section.host`, and the audit has Limits and Timing views; all follow the new page. The `config` images of `docs/chantier-web/` are retaken.

## Differences from the mock

1. The Environments section is not drawn (D6), and the footer does not name it.
2. "Details", the banner, "Other settings" and "Files read" are kept: without them the page would lose the agent's setting, the layers and the refusals.
3. An exact model shows its version on the card. The shipped lists are exact, so they read "Sonnet 5.6" until the owner chooses "Newest Sonnet".
4. "Pin an exact version…" also holds the typed identifier and the parent's model.
5. The "now" versions, the families offered and the roles' lists are the real ones.

## Defaults taken

Points the answers leave open, settled with the smallest sensible choice. The owner may change any of them.

1. The host shown is kept in the browser; T3 Code the first time, as drawn.
2. The alias is written `newest-<family>`, after the page's words.
3. "Newest" follows chantier's catalogue, not what T3 Code offers at a start.
4. The notification goes through the journal and the Configuration page, not the Inbox, which holds only what needs an action.
5. "Default" effort means the inherited value. The page offers no way to remove a shipped effort; `effort: default` in the file still does.

## Out of scope

- The "Environments" section and its `environments` key (D6).
- Any change of the shipped models, of the escalation rule or of the order in which a start tries a list.
- An effort per model, a speed or a context size per role; a flag of `chantier models set` for the effort.
- Editing the timing.
- A live list of the models a provider offers.

## Evidence

Every check on a shipped file reads it at the head under test.

- **C1**: the page on the demo project has no tab bar and shows the parts of section 1 in order; "Team" and "Settings" jump to their part; `#limits` and `#timing` open it at their section.
- **C2**: for each of the three hosts, every role `config.get` returns has a card, once per flow that names it, and `inspector` and `verifier` are in Build and Study. A role added to a prepared view, which the shipped file cannot hold, appears in "Outside the flows".
- **C3**: without a click, a card shows the role, the model, the effort when set and the first fallback, compared with `config/chantier.defaults.yml`: T3 Code's `coder`, `cr-driver` and `spec-critic`, and Claude Code's `coder` (no fallback).
- **C4**: changing the first choice, adding, moving and removing a choice, and changing an escalation each make a dry run that leaves `chantier.yaml` unchanged; Save then writes the expected list and keeps the file's comments and other keys; Cancel writes nothing.
- **C5**: an effort is saved from the page, shows on the card, is printed by `brief`'s start block, and its journal line says "at the next start"; "Default" removes the key. `config.put` refuses an unknown effort, and any effort on Copilot, and the page shows no effort control there.
- **C6**: "Everywhere, replace" from the shipped Sonnet to `newest-opus` on T3 Code changes every list of that host that holds it and no other list or host, names no model twice, changes no effort, and is written by one Save.
- **C7**: `newest-<family>` resolves as follows:
  - Claude Code: every family of `MODELS["claude"]`.
  - Copilot: the highest GA version, compared as numbers, for every family, `newest-opus` and `newest-sol` included.
  - T3 Code: every identifier of the shipped T3 Code lists is what its family's alias gives, so a release that changes the lists and forgets the table fails the test.
- **C8**: `newest-foo` is refused on each host with the known families, `<provider>/newest-opus` is refused on T3 Code, and a list with `newest-opus` and its own identifier is refused when it is saved.
- **C9**: `chantier models set coder newest-sonnet --host t3code` keeps the alias in the file; `models` and `playbook` show it with its model; `brief` starts on the exact model, or on the next entry when `--offered` does not hold it.
- **C10**: a refused change, a stale file, a read-only project (no planning surface) and a key the repository's file overrides each behave on the new page as before the change.
- **C11**: the limits and the surface keys are saved in their own files by the one Save bar. With both pending and the surface's refused, the project's are written, the page says so and the surface's stay pending. A context limit of 167500 and a reservation of `90s` are shown and left unchanged by a save of another key.
- **C12**: the page is usable by keyboard (focus a card, open it, change a model, save), and at 375 px wide nothing overflows sideways.
- **C13**: before and after captures, PC and phone, on the demo project. The after is compared with `prototypes/02-one-page/index.html` and `page.png`, and the open menu with `picker.png`: flows, arrows, cards, editor under its flow, dashed cards, settings, Save bar. Each difference is one listed in this specification.
- **C14**: every new word exists in English and in French, and `tests/test_board_design.py` passes with no new token.
- **C15**: the docs of section 7 describe the new page, and `just docs-screenshots-pr` runs its `config` view on the head.
- **C16**: with a catalogue whose Opus is newer than the recorded one (a prepared catalogue, which the shipped file cannot hold): the Board's start appends one `newest@1` line that wakes when a list in effect uses `newest-opus`, and one that does not wake when none does; a second start appends nothing; an older catalogue appends nothing; the first start on a journal with no such line records the shipped catalogue and wakes no one. The next `brief` starts on the newer model with no question asked, and the page's banner names the move.
- **C17**: a file that holds `newest-opus` and a pinned Opus stays valid when the catalogue makes them equal (prepared catalogue): the later entry is ignored, with one warning.

## Questions for the Chief of Staff

None blocks the CR; the specification holds with the default of each.

- **Q1**: the mock shows every shipped list as "Newest …", but the shipped lists hold exact models and stay so here (difference 3). Does the owner want them shipped as "Newest" too? On Claude Code and Copilot they must equal the agent files, so that would be a CR of its own.
- **Q2**: "when chantier knows it" is read as "when the installed chantier's catalogue holds it" (default 3). A model that a provider offers before a chantier release is not used until that release. Is that what the owner expects?
