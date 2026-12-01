# The web Configuration page shows and edits the fallback list

## Goal

The Models tab of the board's Configuration page shows, for each host, the ordered list of fallback models the project has, and lets the user edit it, so that `/chantier:configure` (part (b)) and the page write the same file, the project's `projects/<name>/chantier.yaml` in the planning surface. This is part (c) of `chantier-configure`: part (a) (`1-inbox/chantier-configure`) adds the setting `hosts.<host>.fallback`, its check, its print by `playbook` and the switch rule; this CR makes the page and the board's `config` ops carry it. Nothing else of the page changes, and no context-size input is added (the context setting does not exist yet).

The first specification's text of this part, before the split, is `1-inbox/chantier-configure/work/spec-v1-before-split.md` (its sections 2, "The board", and 5, "The Configuration page"); this document replaces it and corrects it where the owner's later answers changed the rule (below, "The list applies from the next agent start").

## What this CR takes from part (a)

This CR goes `after` part (a). It relies on these, and reads their real names at the base the CR rebases on (the head of this specification does not hold them):

- the key `hosts.<host>.fallback`, in any of the layers (`chantier.yaml` at the surface root, the surface project's, the code repository's), an ordered list of one or more model identifiers of that host; a list replaces a weaker layer's list whole; `default`, `~` or `null` takes it back, as for the other keys;
- its check in `playbook/config.py` (a non-empty list of models that resolve on that host, none twice, `inherit` refused on T3 Code), whose refusals name the file, the line and the reason;
- the one function that gives the effective list with its layer and its resolved models, from which `playbook` prints its `fallback:` line.

The page's view reads the effective list through that one function and writes nothing the check would refuse: it adds no second reading and no second check. Every refusal the page shows is the CLI's text.

## What changes

### 1. The board's view: `config.get` and the dry run

`playbook/edit.py` (`_host`, `_view`, `_flat`), `playbook/edit_views.py` if the new view is built beside the others:

- Each host of `view.hosts` gains `fallback`, shaped like a role's key but a list: `layers` (for `defaults`, `surface`, `surface project`, `repository`: the list the layer holds as its texts in order, `"reset"` when it holds `default`, `~` or `null`, `null` when it holds nothing), `effective` (the ordered models as part (a)'s function resolves them, each `{id, name}` as `_model_entry` gives, `[]` when none), `layer` (the layer that sets the effective list, `null` when none) and `overridden_by` (the display path of the code repository's file when it sets or resets the key, as `limits_view` gives it, else `null`). `_leaf` and `_by_layer` read scalars only: a list leaf is read by a new small reader beside them, not by changing what they return for the other keys.
- `_flat` ("Other settings", read-only) leaves out `hosts.<host>.fallback`, as it leaves out the timing and the limits, so that the page shows the list once.
- The view is an addition to the protocol (`ConfigPutArgs.changes` is `Any`; protocol 1 stays, `board/api/protocol.json` does not change).

### 2. The board's write: `config.put`

`playbook/edit.py` (`_one`, `_shape`), `playbook/edit_text.py` (`_path`, `_set`, `_remove`), `board/config_api.py`:

- A change of this key is `{host, key: "fallback", value}` with no `role`: `value` is a list of one or more non-empty texts, or `null` for "inherited". `_one` checks the shape (400 otherwise: `'value' of fallback is a list of one or more models, or null to inherit`); an empty list, a non-text item or a duplicate is never written. An item named `default` is refused (409) with the sentence `DEFAULT_TEXT` already gives for a model, "choose inherited".
- `edit_text` writes the list under `hosts.<host>.fallback` as a block sequence in the file's own indentation, replacing a list or a plain reset held there whole, keeping the file's comments and other keys and the byte-order mark and LF rules as for the other keys; `null` removes the key and every map it leaves empty (a role's own reset stays, as now).
- The whole text is judged by the same `_candidate` pass as a role's change, so part (a)'s check refuses what it refuses (the dry run returns its problem lines, the write stops with them), and `Save` writes only a text that passed.
- The two journals: `journal.record(repo, "config", [], words)` gets the word `fallback = <ids joined by ", ", or inherited> (<host>)` and, where the code repository's file overrides the key, `, overridden by <path>` (`_word`); the forge journal gets one `config@1` line for the key `hosts.<host>.fallback` when its effective value moved (`_dotted`, `_held`, `_config_changes`). **`config@1`'s `old` and `new` are a text, an integer or null in `hub/schemas.json` and `Config1`, never a list**, so the event carries the effective models' ids joined by `", "` (null for none): the schema does not change, and a list there would be set aside as `skipped:`.

### 3. The list applies from the next agent start, not at the next batch

The owner's answer (Chief of Staff's answer to the critic, in `1-inbox/chantier-configure/02-answers.md`, applying answer 4) is that the list is read at each agent start, not frozen at `open`. Every sentence the page and the board say that the change "applies at the next batch" becomes false for this key and is changed for it only:

- `config_api.py`: a save that changes a fallback list answers the line `fallback applies from the next agent start (a running agent keeps its model)` instead of `applies at the next batch`; a save that changes both a role's key and a list answers both lines, the role line (`APPLIES`) last as today. A save of limits only is unchanged.
- `hub/schemas.py` `config_text`: the line told for a `config@1` of `hosts.<host>.fallback` ends `applies from the next agent start`, not `applies at the next batch` (the rest of the line, `for the Chief of Staff: tell the user, act on nothing`, stays).
- `config.next_batch` in `en-board.js` and `fr-board.js` (the banner shown while a batch is open: "A batch is open ({batch}): a change applies at the next batch.") is reworded in both languages to: a change of a model applies at the next batch; a change of the fallback list, from the next agent start.
- `docs/web-board.md` ("Configuration": "it applies at the next batch, never to a running one") says the same difference in one sentence.

### 4. The page: the Models tab

`clients/web/js/views/config.js` (`hostBlock`, `mount`, `judge`), a new `clients/web/js/views/config-fallback.js` (the block's markup and its change, as `config-limits.js` does for the Limits tab), `clients/web/css/views/config-fallback.css` (new, linked in `index.html` after `config-limits.css`), `js/i18n/en-board.js` and `fr-board.js`.

Under each host's role table, inside the host's `section.host` and before the Copilot catalogue, a block "Fallback models" with its one-line text ("when a limit refuses a model, an agent starts on the next one of this list; it applies to every role of the host"):

- the project's own list (the `surface project` layer's) as ordered rows: its position, the model (its id and name when the host's catalogue knows it, the text as written otherwise), and three controls per row, move up, move down and remove (the first row cannot move up, the last cannot move down); all disabled when the view is not writable;
- to add a model: on a host with a catalogue (Claude Code, Copilot) a select of the catalogue's models not already in the list, which appends the chosen model; on an open-model host (T3 Code, `host.open_models`) a text input with an add button for a free identifier (`inherit` included in what the user may type: part (a)'s check refuses it, the page does not), as the model cells do;
- the weaker layers' list greyed with its layer, and a reset wherever a layer holds one (as `inherited()` does for a role's key), the value in effect with its layer (`in effect: a, b (surface project)`, or `none: a refused limit stops the start, as before` when no list applies), and the line `overridden by <path>` when the code repository's file sets or resets the key;
- a control "use the inherited value" (shown only when the project's own file holds a list), which takes the key back.

A change is made as the Models tab's other changes are: each add, move, remove or inherit builds the project's whole new list and sends one change `{host, key: "fallback", value}` through `judge` (the dry run first; a refusal shows the board's own lines and keeps the list the page holds; a stale file reloads), and `Save` writes the pending changes, with the same `Cancel`. The pending change of a host's list replaces its earlier pending change (`judge`'s `same` also compares `host` and `key` for a change with no `role`, which it already does as `role` is `undefined` on both sides). Removing the last model sends `null`: an empty list is never written. Adding a model to a project that holds no list of its own starts a new list of that model alone; it does not copy a weaker layer's list (the weaker list stays shown above, greyed).

Words: every string goes through `t()` with keys `config.fallback`, `config.fallback.text`, `config.fallback.none`, `config.fallback.add`, `config.fallback.add_text` (the placeholder of the free identifier), `config.fallback.add_button`, `config.fallback.up`, `config.fallback.down`, `config.fallback.remove` and `config.fallback.inherit`, in `en-board.js` and `fr-board.js` alike (the French in plain French, as the board's other strings); the overriding line reuses `config.overridden` and the layer line `config.in_layer`. The controls carry the words as `aria-label` and `title`.

### 5. The design rules

`clients/web/DESIGN.md` is read first and kept true: the new sheet uses tokens only (spacing, radius, type, colour through `var()`, no literal), no side accent border, no restyling of a component (the `btn` and `.eff` classes only get placement in the sheet), no new custom property that holds a value of those kinds, one-line titles unaffected. `DESIGN.md` gains one short section, "The Configuration page, Models tab", that says the fallback block sits under a host's role table, is a column of rows with plain `btn` controls, adds no component and no token, and that a new setting of the Models tab follows the same block; the sheets, components and tokens tests of `tests/test_board_design.py` pass with the new sheet.

### 6. The context size

Not added. The Limits tab keeps its two rows (`specifying.parallel`, `batch.slots`: `LIMITS` in `config-limits.js`, the one place the CR that defines a context setting extends); `config.get`'s `limits` keeps its two keys; no input, key, word or placeholder for a context size is added. The page shows it once a setting exists, in that CR's own change (the owner's answer 5 and the Chief of Staff's answer 5 to the writer: ship first, the context question dormant).

### 7. The docs

- `docs/web-board.md` ("Configuration"): the fallback block, the effect line of section 3, the rule that removing the last model takes the key back; the page's "applies at the next batch" sentence made exact.
- `docs/server-api.md` (the rows of `config.get` and `config.put`): `config.get` also gives, per host, the `fallback` of section 1; `config.put` also takes `{host, key: "fallback", value}` with a list or null.
- The board's help topic (`js/i18n/en-help.js`, `fr-help.js`): the sentence of the `help.costs` text that names what the Configuration page sets stays as it is (the limits); no new help text, since the page's own words (section 4) say what the list does.
- Not edited here: `docs/agents-and-models.md`, `docs/protective-rules.md`, `AGENTS.md`, `CONTRIBUTING.md`, `floor.md`, the cards and the host rows (part (a)); the command and its card (part (b)). `AGENTS.md`'s long paragraph that lists what chantier writes already says the board's Configuration page edits "each role's agent, model and escalation, per host, and the two limits ... in the project's configuration file in the planning surface"; it becomes false by omission once the page edits a host's `fallback`, so this CR adds those words to that sentence (and to the `config@1` sentence that lists "the two limits, and each role's agent, model and escalation"): "and each host's fallback list". No other `AGENTS.md` edit.

## Decisions of the owner (`02-answers.md`), none dropped

1. Answer 7: the Configuration page of the web UI shows and edits the fallbacks (an ordered list) and the context size, so the command and the page write the same file: sections 1, 2 and 4 (the list), section 6 (the context size, only once a setting exists, as the request and answer 5 say).
2. Answer 3: preferences are kept per project, in the project's configuration file, the one the board's Configuration page already writes: section 2 (`projects/<name>/chantier.yaml`, by the existing `config.put`).
3. Answer 2 (the switch is automatic, the user's own ordered list, nothing chosen by chantier) and answer 4 (the return at the next agent start; running agents keep their model): the page ships no list and picks no model (the list is empty until the user writes one; the add control offers the host's catalogue and the user chooses); section 3 says "a running agent keeps its model".
4. Answer 5 (the command sets models, fallbacks and context size, not the batch limits): the page's Limits tab is unchanged, and no limit is added to the fallback block.
5. Answer 6 (every role of a batch): the page's list is one per project and host, applied to every role, and says so in its text (section 4).
6. The Chief of Staff's defaults for the night (answer: "Defaults for the night"): an open point takes the cautious default and is noted as taken for the owner (the questions below list each); a card sentence only where an old one becomes false (section 3 and 7 name each sentence made false, and no other); tests parametrized in existing files; `order: after` part (a).
7. The Chief of Staff's answers to the writer and the critic that apply: one list per project and host, none per role; the list is read at each agent start, so the "applies at the next batch" wording is removed for this key (section 3); a check accepts one or more models and no fixed count; no shared CLI write path (the page writes through its existing `config.put`; this CR adds no CLI command); the release CR-524 stays above this CR.

## Out of scope

- The key, its check, the `playbook` print, the switch rule, the host rows, the rewrite of floor 3 and every card edit (part (a)); the `/chantier:configure` command and its skill (part (b)).
- A context-size input, key or placeholder; the Drivers' context settings and `drivers-compact-not-hand-back` (their own CRs).
- A list per role or per escalation; a fallback list shared by all hosts; copying a weaker layer's list into the project's own; a drag-and-drop reorder (the controls are move up and move down).
- A note on the page for a Copilot role that carries the user's own agent (part (a)'s `playbook` line says that role has no fallback); the page's problem lines show what the CLI refuses and nothing more.
- A new CLI command for writing the configuration; a change to `config.put`'s existing keys (`agent`, `model`, `escalation`, the two limits) or to the protocol version.
- Retaking `docs/web-board/config-pc.png` (`just docs-screenshots`, by hand before a release).
- A change to what the CR board pane draws (`hooks/register.tsx`, `status.py`'s STATUS fields): the pane is not touched, so the PR owes no screenshot of it (AGENTS.md's pane rule).

## Evidence

All checks are few, parametrized and in existing test files; a check on a shipped file reads that file at the head under test.

- **The view** (`tests/test_playbook_edit.py`, `tests/test_board_config.py`): `config.get` gives, for each of the three hosts, `fallback` with its per-layer lists (a list, `"reset"`, `null`), its effective models and layer, and `overridden_by`; a list held by the repository's file is shown as overriding; `others` no longer lists `hosts.<host>.fallback`; `limits` still holds exactly the two limits, and no context key appears anywhere in the view.
- **The write** (`tests/test_playbook_edit.py`, `tests/test_board_config.py`, parametrized cases): a list of one model and a list of two are written under `hosts.<host>.fallback` keeping the file's comments and other keys, its BOM and LF; a new list replaces an older one and a plain `default` whole; `null` removes the key and the maps it empties and leaves a role's own reset; refused: an empty list, a scalar, a non-text item, a duplicate, an item `default` (400/409 as named above), and what part (a)'s check refuses (an unknown model, `inherit` on T3 Code), each with the file, the line and the reason from the dry run, nothing written; a stale hash writes nothing.
- **The journals and the effect line** (`tests/test_board_config.py`, `tests/test_limits.py` and the test of `config_text`): a save of a list appends the board's `config` line with `fallback = a, b (<host>)` and one `config@1` with `key: hosts.<host>.fallback` and `old`/`new` as joined texts (never a list: the schema's `Config1` accepts it, and no `skipped:`); a save that moves nothing appends none; the answer's lines are `wrote <file>` and the start line for a list, `applies at the next batch` still last for a role's change, both for a save of the two, none of them wrongly added for a limit-only save; `config_text` ends `applies from the next agent start` for that key and still `applies at the next batch` for any other non-limit key.
- **The page** (`tests/test_board_design.py`, or the nearest existing client file; `just check`'s Biome and design tests): the shipped `config.js` and `config-fallback.js` draw the block under each host's table, carry the controls (add select on a catalogue host, add input on `open_models`, up, down, remove, inherit) and send `{host, key: "fallback", value}` through `judge`; `index.html` links `config-fallback.css`; the sheet passes the tokens, side-accent and component checks; DESIGN.md's token table and component table still match (the existing tests); every `config.fallback*` key is in `en-board.js` and `fr-board.js`, and every `t('config.fallback…')` the views use is a key of both; the reworded `config.next_batch` is in both languages.
- **The host and default matrix**, one line per cell, through the board's real flow (the surface from `tests/conftest.py`'s `Surface`, no hand-built record): Claude Code, Copilot, T3 Code, each with (shipped default) the view's `fallback.effective == []`, `layer null`, no key in the file; and (configured) a `config.put` of a list of that host's own model ids (a catalogue id on Claude Code and Copilot, `<provider>/<model>` on T3 Code) written, the view's effective list and layer `surface project`, and `playbook`'s `fallback:` line (part (a)) showing the same models in the same order.
- **The docs and the rule** (the nearest existing test that reads the shipped files, `tests/test_plugin_files.py` or `tests/test_server_api_calls.py`, found at the base): the shipped `AGENTS.md`'s two sentences name each host's fallback list among what the page edits; the shipped `docs/server-api.md` and `docs/web-board.md` name the new key and the effect line.
- **The gates**: `just check` on Linux, macOS and Windows; `just eval-dry-run` (a change under the CLI's `src/`); `just mod` is not owed (no change under `hooks/` or `types/`); the pipeline's `just scenario (ubuntu-latest)` job green at the PR's head, and, before the PR is called ready to merge, the local long gate (`chantier gate <cr> scenario`) at its head (a change to the CLI).
- **Known gaps to say in the PR**: the page was never run against a real board with a real limit refusal (a limit cannot be provoked on demand); no screenshot of the CR board pane is owed (not touched); a screenshot of the Models tab with a list, captioned with the head's SHA, is recommended in the Deliverables; the doc's `config-pc.png` is not retaken here.

## Questions for the Chief of Staff

Each is a default taken for the owner above, to confirm or change; none blocks the work.

1. **Where the board's side belongs.** Part (a)'s answer 7 (split) lists no board file, and this CR takes `config.get`, `config.put`, `edit.py`, `edit_text.py`, `config_api.py`, `hub/schemas.py` `config_text`, `docs/server-api.md` and the `AGENTS.md` sentences that name what the page edits (sections 1, 2, 3 and 7). If part (a)'s final specification already carries the view or the write, move those items there at the join and keep sections 3 (the effect line), 4 and 5 here.
2. **The effect line.** The list applies from the next agent start (the critic's answer 1), so the banner `config.next_batch` and the `applies at the next batch` line are reworded for this key only. Is "from the next agent start (a running agent keeps its model)" the wording the owner wants on the page?
3. **Starting a list.** Adding a model to a project that holds no list of its own starts a new list of that model alone and does not copy the inherited list (the weaker list stays shown, greyed). Does the owner want a "copy the inherited list" control instead?
4. **The last model removed.** Removing the last model takes the key back (writes nothing, removes the key) instead of keeping an empty list, which part (a)'s check refuses. Confirm.
5. **Copilot roles with their own agent.** The page shows no per-role note (part (a)'s `playbook` line says it); only the list per host. Does the owner want the note on the role's row too?
6. **Reordering.** Move up and move down, no drag and drop. Confirm.
