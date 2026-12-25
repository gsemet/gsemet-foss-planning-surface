# CR-677 investigation
Smallest change. Round 1a: `newest-<family>` inside `playbook/models.resolve` (an `alias` carried by every model entry), `effort` as a fourth role key through edit, edit_write and config_api, new `config.get` fields, `newest@1` appended at board start. Round 2: one page of flows, editor and settings in place of the four config views, over the same `config.get` / `config.put`; no new operation.
Questions for the user: none new (the mock, and the spec's Q1 and Q2, are already asked).
Risks:
R1 today's write path accepts an effort on Copilot, which then breaks every Copilot start
R2 `newest-foo` is accepted today as a free T3 Code identifier
R3 a list rebuilt from resolved ids silently drops the alias
R4 "names the model twice": refuse at write, ignore with a warning at read
R5 the `newest@1` check must not stop the board, and changes journals that tests read
R6 the journal schema takes no nested model
R7 card and design-test rules
R8 budgets, quoted card lines, tests and scripts that name the old page
R9 an older chantier reading a shared file that holds `newest-<family>`

## Files and entry points

Worktree `C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-677`. `cli/` below is `skills/chantier/scripts/cli/src/chantier/` (tests: `skills/chantier/scripts/cli/tests/`), `web/` is `cli/clients/web/`.

### Round 1a, section 5 (Newest)

- `cli/playbook/models.py`: `Model` gains `alias`; the small T3 Code table (T3 shipped lists give neon, carbon, hydrogen = `gemini-4-*`, astra `gpt-6.2-astra`, sol `gpt-6.1-sol`, terra `gpt-6.1-terra`, luna `gpt-5.6-luna`); `families(host)`; `resolve` handles `newest-` and `<provider>/newest-` before `_resolve_open` and `_unlisted`; Claude bare `opus` is shown the same. Copilot: GA only, `claude-<family>-<v>`, `gemini|gpt-<v>-<family>`, version compared as a number tuple (`claude-sonnet-5` < `5.6`; `gpt-5.3-codex` matches, as family `codex`; `gemini-helium` does not match).
- Carry `alias` wherever an entry dict is built or printed: `playbook/role_models.py::_one_model`, `lists.py::entry`, `escalation.py::row`, `edit.py::_model_entry`; shown with its model by `commands/models.py::_listed`, `playbook/lines.py::_list_text`, `choice.py` entry text. Matching on T3 Code `--offered` stays on `id`.
- Warning (C17): `role_models.py::role_models`; print it where `gone_warnings` go (`playbook/gone_warn.py` is the pattern: the config view, `models`, `commands/rules.py::config_warnings`).
- Nothing to freeze: `commands/opening.py::_freeze_rules` drops model, escalation and effort from the batch record, `plugin_lists.read_starts` reads them at each start.
- Notification: model in a new `cli/forge/schemas_newest.py`, `Entry(..., wakes="wakes")` in `forge/schemas.py::PUBLISHED`, `just journal-schemas` for `schemas.json`, the type list in `forge/journal.py`'s docstring; comparison in a new module (e.g. `playbook/newest.py`), called from `board/command.py::_run` (claim held) over `ctx.projects.all()`. Projects added later by `Projects.refresh()` get it at the next board start, which the spec's wording allows.
- View field `newest`: `edit.py::_view` reads the project's journal.

### Round 1a, section 6 (API)

- `playbook/edit.py`: `KEYS` (also drives `_overridden`/`overridden_keys`, `_flat`); `_row` gains `effort {layers, effective, layer, allowed}` (values from `effort.effort_map`; no `layer` = shipped); `_host` gains `families` and `timing_warnings` (`lines.timing_warnings(timing_from(user, defaults)[host], host)`).
- `playbook/edit_write.py`: `_one` / `_value_shape` (a text or null, never a list); refusals with `effort.py`'s texts. `edit_text.py` is generic already.
- `board/config_api.py`: `_held` reads `row["effort"]["effective"]`; `_applies`; `_word`. `forge/schemas_config.py::config_text`: add `effort` to the "at the next start" keys. `brief`'s start block prints effort already (`commands/brief_start.py::_effort`).
- `board/api/protocol.py::ConfigPutArgs` takes `changes: Any`: no protocol change.
- Words: `docs/agents-and-models.md` (line 347 says the page shows no effort), `docs/server-api.md` (line 140), `docs/planning-folder.md` (lines 143, 154, 164), `CONSTITUTION.md` (`models`, journal near line 130), `AGENTS.md` (model-list rule), `references/configure.md`, `references/topics/watcher-events.md`.
- Tests: `test_board_config.py` (its parametrize at line 290 takes an effort case; "keeps effort" says the page shows no effort), `test_model_lists.py` (the "twice" rows, lines 167-180), `test_models_command.py`, `test_playbook_edit.py`, `test_event_types.py`, `test_watch_events.py`.

### Round 2, sections 1-4 and 7 (web)

- `web/js/views/config.js` (state, `judge`, `save`, `judgeSurface`, `saveSurface`, stale handling at `res.status === 409`, `frozen` for read-only, `banner`), `config-models.js`, `config-limits.js`, `config-surface.js`, `config-timing.js` (tabs, `HASH` for `#limits`/`#timing`); `web/js/api/config.js` unchanged.
- `web/css/views/config*.css` and their links at `web/index.html` lines 55-58.
- `web/js/ui/card.js` (builds `div`, `section`, `a` only); `web/js/model/models.js::parseModel` (knows nothing of `newest-`, `inherit`, `provider/`); `web/js/ui/logos.js` as is (null for an unknown provider).
- `web/js/i18n/en-board.js`, `fr-board.js` (drop `config.tab_*` and other unused keys).
- `web/DESIGN.md`: line 107 (the Models table at 760px), the component table (~441), "The Configuration page, surface group / Models tab / banner" (~1236-1280).
- `scripts/docs_screenshots.py`: `config()` (opens `details.catalog`, second `section.host`), `config_tab`, `AUDIT_ONLY`, `STEPS`. `docs/chantier-web.md` "Configuration" (~149), `docs/chantier-web/config-*.png`.
- Data the page has no API field for: the flows, and that the Issue Griller borrows the Board Griller's lists (`roles.yaml` `models_of`): layout constants. The Foreman is the only `session_model` row.
- Two saves stay two `config.put` calls (surface keys are refused mixed, `SURFACE_ALONE`), each with its own sha: project first.

## Risks

- **R1.** `edit_write._candidate` judges with `tolerate=True`, so `effort.effort_problems` for Copilot lands in `Judged.refusals`, not `problems`: the file would be written, and `read_starts` (no tolerate) then reports a problem at every Copilot start. Refuse explicitly, and test a dry run and a save.
- **R2.** `_resolve_open` takes any well-formed name on T3 Code, `_unlisted` on Copilot. The `newest-` check comes first, or C8 fails and a start asks the host for `newest-foo`.
- **R3.** View entries have `id` = the resolved model. Every list the page writes (reorder, remove, add, "Everywhere", a copy of a weaker layer's list) must send `alias ?? id`. The old `config-models.js` sends ids: harmless inside one PR, but not to copy. Same care in `_held`: moving from an exact id to the alias of the same model changes the text and not the model; decide that the journal line compares what was written (`_printable` of the alias), else that save journals nothing.
- **R4.** `role_models` refuses duplicates at read time, which covers the save too. Split: the same text or two spellings of one model stays refused; alias against pinned is ignored with a warning when read, and refused by `edit_write` and `models set` only for a list the change writes (an unrelated save must not be blocked by a catalogue move). A hand-written file with both then warns instead of refusing: C8 says "when it is saved". Bare `opus` must not turn today's "twice" refusal of `opus` + its id into a warning unnoticed.
- **R5.** A broken `chantier.yaml`, an unwritable journal or a read-only project must not fail the board's start. Board-starting tests that count journal lines or `seq` may move. "Newer" is a version comparison, never "different": an older install and a removed family write nothing. `wakes` follows the written alias in the lists in effect (shipped lists are exact: by default it never wakes).
- **R6.** `forge/schemas.py::_shape` reads `b["type"]`: a nested Pydantic model (`$ref`) raises. Use `dict[str, ...]` / `list[dict[str, ...]]` for the table and moves.
- **R7.** `test_board_design.py`: only `ui/card.js` writes `card` / `card-*`; a component's class is styled only in its own sheet (a page sheet may only place and size it); tokens only. A button card means extending `ELEMENTS` and adding the variant to `card.css` or a sheet listed in DESIGN.md's table. The dashed "Your own session" / "Your yes" boxes are not buttons.
- **R8.** `test_help_topics.py::REFERENCES_TOTAL` (731_400) may need raising for the two card edits, with its comment line. `test_card_homes.py` holds quotes of `watcher-events.md` for `docs/protective-rules.md` (N7): add a bullet for `newest@1`, do not rewrite the config bullets. Removing the tabs breaks the screenshot steps `config`, `config-limits`, `config-timing` (also used by the narrow audit).
- **R9.** A chantier without this change (another machine on the same surface) refuses `newest-opus` on Claude Code and Copilot, so its starts stop, and takes it as a real identifier on T3 Code. Inherent to the feature; the docs and release note should say it.

## Questions for the user

None new.

## Evidence plan

Kind: a board page (visible), CLI and configuration behaviour, one journal type, docs. Long gate `scenario` applies (CLI change); workers run `just check-changed chantier/batch-37/cr-675-set-a-role-s-models-once-for-every-proje`.

Captures (screenshot guideline): `just docs-screenshots-pr`, demo only, PC and phone. Before: the base's own script on a detached base worktree, views `config,config-limits,config-timing`. After: the PR's script on the PR's worktree; round 2 rewrites `config` and adds steps for the open editor, the model menu and the settings (Copilot with its repository-override rows kept visible). The base cannot run the PR's steps, so each side uses its own script. Compare with `prototypes/02-one-page/` and list each difference (C13). Mock choice: with the owner.

| Id | What shows it | Technique |
| --- | --- | --- |
| C1 | parts in order, no tab bar, `#limits` / `#timing` land on Settings | capture; browser run on the demo board (README "A live demo" steps 1-4) |
| C2 | every `config.get` role drawn once per flow; an added role in Outside | node render probe like `tests/web_triage_render.mjs` on a prepared view (needs a pure `render`) |
| C3 | card text against the defaults | same probe; captures |
| C4 | dry run leaves bytes, save keeps comments, Cancel writes nothing | in-process `test_board_config.py`; browser run for Cancel |
| C5 | save, card, `brief` block, journal line, refusals (unknown, Copilot, R1) | in-process tests; no control on the Copilot capture |
| C6 | one dry run, only that host, no duplicate, no effort | probe on the pure function that builds the change list, then `config.put` in-process; one browser run |
| C7 | each family per host; every T3 shipped id equals its family's | parametrized test on the real catalogues |
| C8, C9, C17 | refusals, alias kept and shown, next entry, one warning | in-process CLI tests, prepared catalogue by monkeypatch for C17 |
| C10, C11 | stale file, read-only, override, surface refused, 167500 and `90s` untouched | existing and new in-process tests; browser run on a throwaway demo copy edited between load and Save |
| C12 | keyboard walk, `aria-expanded`, Escape returns focus; no sideways scroll at 375px | browser run; `scripts/web_narrow_audit.py` / `--widths 375` |
| C13 | before and after | captures above |
| C14 | EN and FR keys, no new token | `test_board_design.py`; compare the two key sets |
| C15 | docs and regenerated config images | diff; `just docs-screenshots-pr` on the head |
| C16 | one line, wakes or not, second and older start nothing, first silent, next `brief` newer | in-process test with a prepared catalogue; banner capture from a demo copy seeded with a `newest@1` line |

Cannot be shown: a real provider release reaching the notification (prepared catalogue only), a real Copilot or T3 Code start on the alias's model (the `brief` block stands), a screen reader's speech (attributes and text are checked).
