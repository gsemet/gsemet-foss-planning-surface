# Configuration on one page: role flows, one focused card, latest models

Short name: `config-flows`

## Goal

What the owner does most on Chantier Web's Configuration page is change a model. Today that means finding a row in one of three long tables, then reading identifiers. After this CR the page is one simple page: the roles are drawn as flows of small cards, a click on a card opens its choices under the flow, a model can be chosen as "latest Opus", and the limits and the timing are sections under the flows.

Visual reference: `prototypes/01-flows/index.html` (the mock of the scope the owner confirmed on 2026-12-24). The page before the change: `prototypes/00-current/`. `prototypes/02-one-page/` is a later mock that the owner has not approved: it is not a reference for this CR (see Q1).

## Decisions of the grill

- D1. The page is shaped for choosing the model and effort of a role, or of a model family everywhere.
- D2. One single page: Timing and Limits become sections under the flows; the three tabs go.
- D3. Without a click, a role card shows the role, the model, the effort and the first fallback.
- D4. A "latest <family>" choice that follows the shipped catalogue is part of this CR.
- D5. The whole configuration UI is reorganised to be simple and direct, not the Models tab alone.
- D6. This CR goes first and owns the page's layout and components. The "Environments" section belongs to a later small CR, after `run-drivers-on-other-t3-code-environment` (agreed between the two Grillers, for the owner to confirm).
- D7. From the intent: roles as flows joined by arrows; the focused card edited below its flow, one row per choice ("First choice", "If not available", "Add a choice"); a one-line note that a role is shared; a dashed card for a step done by the user's or lead session, with no model; an "Outside the flows" section; chantier's own tokens, words and look; nothing copied from the reference tool; the file written only after the dry run and Save.

## What changes

Paths starting with `web/` are under `skills/chantier/scripts/cli/src/chantier/clients/web/`; those starting with `cli/` are under `skills/chantier/scripts/cli/src/chantier/`.

### 1. The page (`web/js/views/config*.js`, `web/css/views/config*.css`)

From top to bottom:

1. The banner as today (read-only, next batch, problems, gone roles).
2. A host selector: Claude Code, Copilot, T3 Code. The page shows one host at a time.
3. "Change a model everywhere" (section 2).
4. The flows, with the editor of the focused card under the flow that holds it (section 3).
5. "Limits": the rows of today's Limits tab and its context warnings, then "The whole surface" with its own Save and Cancel, saved alone in the surface root's file as today.
6. "Timing": today's read-only card, for the selected host only, with its legend.
7. Two closed `details`: "Other settings (read-only)" and "Files read".

The tab bar goes. The addresses `#limits` and `#timing` still work: they open the page scrolled to that section.

The flows, in this order:

| Flow | Cards, in order |
| --- | --- |
| Code change | `investigator` › `coder` › `inspector` › `verifier`; "On demand": `debugger`, `conflict-resolver`, `cr-driver` |
| Specification | Griller (dashed: "Your own session, no model here") › `spec-writer` › `spec-critic` |
| Study | `study-driver` › `study-reviewer` |
| Outside the flows | `retro-critic`, `board-griller`, `demo-driver`, `qa-driver`, `pruning-driver`, `release-driver`, `stack-driver`, `foreman` |

- The flows are layout data of the web client, one constant. A role the server returns that no flow names is drawn in "Outside the flows", so a new role never disappears.
- A card shows: the role's name; the provider's mark (`web/js/ui/logos.js`) and the first model; the effort when one is set; and a second line, "then <model>", with the first fallback when the list has one. It shows what is in effect, the repository's file included. A refused role and a role with an unsaved change are marked in words.
- A model with no known provider shows its name with no mark.
- Cards are built by `web/js/ui/card.js` (a variant, no second card builder), are buttons reachable by keyboard, and carry `aria-expanded`. The dashed card is not a button.
- On a phone the cards wrap, the arrows may be hidden, the editor's rows stack, and nothing overflows sideways.

### 2. Change a model everywhere

One line: "Replace <model> by <model>, effort <unchanged>", and a button. The first select lists the models the selected host's roles hold in effect (a `latest-*` entry and an exact identifier are two entries); the second offers the same choices as a role's row.

- It changes every `model` and `escalation` list of the selected host that holds the first model, at the same position. If the list already holds the replacement, the replaced entry is removed, so that no model is listed twice.
- With an effort chosen, it also sets that effort on each role whose first choice was the replaced model. The effort is not offered on Copilot.
- It sends all these changes as one dry run; the page then names the roles that change, and Save writes them together. A list that came from a weaker layer is written whole in the project's file, as a role's own edit does today. A list the repository's file overrides is written too and says so.

### 3. The editor of the focused card

- One card is in focus at a time; the Coder is when the page opens. A second click on the focused card closes the editor.
- Head: the role's name and description, and one line: "<Role> is one role: a change here applies everywhere it is used."
- Rows of `model`: "First choice", "If not available", then "Then" for each further one. Each row is a model control with move up, move down and remove; remove is disabled on a list's only entry. "Add a choice" adds a row.
- Where the host's defaults give the role an escalation, a second group of the same rows, "When the work is too hard (escalation)".
- One "Effort" control for the role: inherited, low, medium, high, xhigh, max. Copilot shows none, since it refuses the key.
- The model control offers, in this order: the "Latest <family>" choices, each with what it is today ("Latest Opus, now claude-opus-5-6"); the host's exact models (with the plans on Copilot); on T3 Code and Copilot a typed identifier, and on T3 Code "use the parent's model" (`inherit`, alone in its list). These are today's rules per host.
- A closed "Details" holds what today's row shows and the card does not: the agent (editable as today), how the role starts, the value of each layer with its layer, "overridden by <path>", and "use the inherited value" for each key.
- Every control goes through the existing `judge` (dry run) and Save or Cancel. A refusal shows the server's text and the control goes back to the value the page holds. A stale file is handled as today. A read-only page disables every control.

### 4. "Latest <family>" (`cli/playbook/models.py`)

- Written form in a `chantier.yaml`: `latest-<family>`, for instance `model: [latest-opus, gemini-4-neon]`. `resolve(host, name)` turns it into the exact model, so `brief`, `playbook`, `models`, `models set` and the page all accept it, and a start always gets an exact model as today.
- What it follows is the catalogue shipped with chantier: it moves when a chantier release ships a newer model, never by a network read.
  - Claude Code: the family's entry in `MODELS["claude"]`.
  - Copilot: the highest version among the `copilot-models.json` entries whose `release_status` is `GA` and whose identifier is `claude-<family>-<version>`, `gemini-<version>-<family>` or `gpt-<version>-<family>`. Versions compare as numbers.
  - T3 Code, which has no catalogue: a small table in `models.py`, one identifier per family of the shipped T3 Code lists (opus, sonnet, fable, neon, carbon, hydrogen, astra, sol, terra, luna).
- An unknown family is refused on every host, T3 Code and Copilot included, where any identifier is otherwise taken: `model "latest-foo": no family "foo" on T3 Code; known: latest-opus, ...`. `<provider>/latest-<family>` is refused too.
- A list that holds both `latest-opus` and the identifier it resolves to is refused by today's "names the model twice" check.
- The file keeps the text as written; the page and `chantier models` show the alias with its model. If the model is not offered at a start, the next entry is taken, by today's rule.
- `config/chantier.defaults.yml` and the agent files keep exact identifiers.

### 5. The board's configuration API

- `cli/playbook/edit.py` and `edit_write.py`: `effort` joins the keys a change may name. Its value is one of the five efforts, or null to inherit; an unknown value, or any effort on Copilot, is refused with the existing texts of `effort.py`.
- `config.get`: each role gains `effort` (`layers`, `effective`, `layer`, `allowed`), and each host gains `families` (`[{alias, id, name}]`). Existing fields stay.
- `cli/board/config_api.py` and the reader of `config@1` lines: an effort change is journaled like a model's and "applies at the next start".
- No new file is written, no new operation is added and there is no network use.

### 6. Words and docs

- `web/js/i18n/en-board.js` and `fr-board.js`: every new word, in both languages; the words no longer used are removed.
- `web/DESIGN.md`, "The Configuration page" sections: rewritten for the single page, the role card variant and the editor. No new token.
- `docs/chantier-web.md`, "Configuration"; `docs/agents-and-models.md` (the alias, the `models` command, and the sentence that says the page neither shows nor changes the efforts); `docs/server-api.md` (`config.get`, `config.put`); `CONSTITUTION.md`, "`models`" (the alias is resolved from the shipped catalogue, with no network).
- `skills/chantier/references/configure.md`: one sentence saying a list may hold `latest-<family>`.
- `scripts/docs_screenshots.py`, `config()`: it opens `details.catalog` and the second `section.host`, which go; it captures the new page, and the `config` images of `docs/chantier-web/` are retaken.

## Defaults taken

Points the answers leave open, settled with the smallest sensible choice. The owner may change any of them.

1. One host shown at a time. The choice is kept in the browser (`pref`), Claude Code the first time.
2. The alias is written `latest-<family>`.
3. Effort is one setting per role, as in the file. The mock draws it on each row; per-choice effort would need a new key.
4. The mock's provider, speed and context columns are left out: `chantier.yaml` has no such keys, and the provider shows by its mark.
5. "Change a model everywhere" acts on the selected host only.
6. The mock's grouped "QA / Pruning / Release / Stack drivers" card becomes four cards, so that each shows its model (D3).
7. The shared-role note names no flow, so that it is true for every role.
8. The agent stays editable, under "Details".
9. Timing stays read-only.

## Out of scope

- The "Environments" section (D6).
- What only `prototypes/02-one-page/` proposes: the Team and Settings tabs, the Deliver flow, the reworded limits.
- Any change of the shipped models, of the escalation rule or of how a start chooses a model.
- An effort per model, a speed or a context size per role.
- A flag of `chantier models set` for the effort.
- A live list of the models a provider offers.

## Evidence

- **C1**: at the head, the page on the demo project has no tab bar, and shows the flows, Limits, the surface group and Timing in this order; `#limits` and `#timing` open it at their section.
- **C2**: for each of the three hosts, every role `config.get` returns has exactly one card. A role added to a prepared view, which the shipped file cannot hold, appears in "Outside the flows".
- **C3**: without a click, a card shows the role, the model, the effort when set and the first fallback, compared with the shipped `config/chantier.defaults.yml` read at the head: T3 Code's `coder`, `cr-driver` and `spec-critic`, and Claude Code's `coder` (no fallback).
- **C4**: changing the first choice, adding, moving and removing a choice, and changing an escalation each make a dry run that leaves `chantier.yaml` unchanged; Save then writes the expected list and keeps the file's comments and other keys; Cancel writes nothing.
- **C5**: an effort is saved from the page, shows on the card, is printed by `brief`'s start block, and its journal line says "at the next start". `config.put` refuses an unknown effort, and any effort on Copilot, and the page shows no effort control there.
- **C6**: "Change a model everywhere" from the shipped Sonnet entry to `latest-opus` on T3 Code changes every list that holds it and no other, lists no model twice, sets the effort only on the roles whose first choice it was, and is written by one Save.
- **C7**: `latest-<family>` resolves as follows, the expected values read from the shipped files at the head:
  - Claude Code: every family of `MODELS["claude"]`.
  - Copilot: the highest GA version, compared as numbers (`latest-opus`, `latest-sol`).
  - T3 Code: every identifier of the shipped T3 Code lists is what its family's alias gives, so a release that changes the lists and forgets the table fails the test.
- **C8**: `latest-foo` is refused on each host with the known families, `<provider>/latest-opus` is refused on T3 Code, and a list with `latest-opus` and its own identifier is refused.
- **C9**: `chantier models set coder latest-sonnet --host t3code` keeps the alias in the file; `models` shows it with its model, and `brief` starts on the exact model, or on the next entry when `--offered` does not hold it.
- **C10**: a refused change, a stale file, a read-only project (no planning surface) and a key the repository's file overrides each behave as before the change, on the new page.
- **C11**: the limits and the surface keys are saved as before, the surface's alone in its own file.
- **C12**: the page is usable by keyboard (focus a card, open it, change a model, save), and at 375 px wide nothing overflows sideways.
- **C13**: before and after captures, PC and phone, on the demo project. The after is compared with `prototypes/01-flows/index.html`: flows, arrows, focused card, editor under its flow, dashed card, "Outside the flows". Each difference is one listed in this specification.
- **C14**: every new word exists in English and in French, and `tests/test_board_design.py` passes with no new token.
- **C15**: the docs of section 6 describe the new page, and `just docs-screenshots-pr` runs its `config` view on the head.

## Questions for the Chief of Staff

- **Q1 (before `order add`)**: which mock holds? The owner confirmed the scope above for batch-37 at 12:19 on 2026-12-24. At 12:30 `02-answers.md` gained a wider wish (reorganise the whole configuration UI, a free hand) with the mock `prototypes/02-one-page/`, "not yet approved", and says that this CR's destination is not decided. This specification follows the confirmed scope and `01-flows`. The second mock differs on: two tabs (Team, Settings) where the owner answered "one single page"; no fallback on the cards where the owner asked for it; a Deliver flow; the Drivers placed in the flows; one Save bar. If the owner prefers it, sections 1 and 3 and C1, C2 and C13 change.
- **Q2**: does the owner confirm D6, this CR first and "Environments" in a later CR?
- **Q3**: is "a model family everywhere" (D1) the replacement described in section 2, effort included and on one host at a time?
