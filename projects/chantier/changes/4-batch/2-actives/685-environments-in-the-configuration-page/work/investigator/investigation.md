# CR-685 investigation
Smallest change: `environments` becomes a third surface key of `config.put`/`config.get`, with its own list writer in `edit_text.py`, and one new view module drawn in `settings()` between "All projects" and "Waiting". No new token or component.
open: no question for the user. Risks, by heading:
- R1 writer: a one-entry list collapses into a mapping; a whole-list write drops the comment after the list.
- R2 invalid hand-written list: the page would show "none" and a save would overwrite it silently.
- R3 refused row: today's draft drops a refused change, so "Add an empty row" and "on the row concerned" need more.
- R4 code that assumes a surface value is a `surface.*` scalar: KeyError or TypeError in server and page.
- R5 width, screenshots and demo data.

Paths: `cli/` = `skills/chantier/scripts/cli/src/chantier/`, `web/` = `cli/clients/web/`. Base read at a9d5782d.

## Files and entry points

Server
- `cli/playbook/edit_write.py`: `SURFACE_CHANGES` (l.31) gains `environments`; `SURFACE_ALONE` text names it; `_one` (l.73-79) sends it to a list-of-mappings shape check, not `_limit_one`. Leave values to the YAML checks, so the words are the hand-written file's.
- `cli/playbook/edit_text.py`: the list writer (R1).
- `cli/playbook/edit_views.py` `surface_view` (l.99): add `environments` from the `surface` layer's tree (R2). `edit.py` l.312: the comment "the page has no section for it" becomes false.
- `cli/playbook/environments_check.py`: no change; `environments_key` is the check, reached by `layers.read_text` in `_candidate`.
- `cli/board/config_api.py`: `_word`, `_limit_line`, `_held`, `_config_changes` (R4).
- `cli/forge/schemas_config.py`: add `environments` to `LIMITS` and a "from the next take" branch, else `config_text` says "applies at the next batch". `Config1.old/new` are `str|int|None` (`forge/schemas.py` l.83): the names joined fit, `config@1` keeps its shape.
- `cli/board/write_api.py` `execute` (l.348): only if the refusal carries row indexes (R3).
- `board/api/protocol.py`: no change (`changes: Any`).

Page
- `web/js/views/config-settings.js` `settings()`/`limits()`: call the new `config-environments.js` after the "All projects" block. `view.surface` null already hides it (C1).
- `web/js/views/config.js`: 288 lines, Biome cap 300 (`biome.json` l.35): handlers live in the new module, one spread in `mount`.
- `web/js/views/config-save.js`: `isSurface` (l.31) and `unchangedSurface` (l.35) assume `surface.<key>`. With `environments` in `draft.surface`, C5's one request and `saveBoth` work as they are.
- `web/js/views/config-page.js` `names()`: must return "Environments" (R4). `applies()` puts it under "A limit applies from the next start or take.", acceptable.
- `web/js/i18n/en-board.js`, `fr-board.js` (~195 lines); `web/css/views/config-settings.css` (rows, phone stack); `web/DESIGN.md`.

Documents
- `CONSTITUTION.md` l.92-99 (the "no setup" text), l.263-270 (third exception: names only), l.588-593 ("written by hand only").
- `docs/chantier-web.md` l.151-153, `docs/server-api.md` l.141-142 and l.164, `docs/configuring-a-project.md` "Describing your machines".
- Not in the spec's list: `skills/chantier/references/topics/config.md` says `environments` is "written by hand"; it becomes false.
- The spec also names `AGENTS.md`, "no setup" bullet: that bullet (l.31-33) only points to CONSTITUTION and lists no file, so probably nothing to edit there.

Tests
- `tests/test_board_config_surface.py` (server), reuse `EXAMPLE` of `test_environments.py`; `tests/test_web_config.py` + `tests/web_config.mjs` (page logic under Node).

## Risks

### R1 writer (tried with ruamel 's round-trip on the project's env)
- `_set` -> `_value` turns a list of one into its value: one machine is written as `environments:\n  name: Mac`, which the check refuses. The list must bypass `_value`.
- Replacing the key's value loses every comment in the list, and also the comment that follows the list (before `surface:`), which belongs to another key: breaks C2.
- Mutating in place is no better: a comment is attached to the line before it. Appending lands after the next key's comment; removing the last entry deletes it; removing a middle one leaves its comment and drops the next.
- So the library does not keep comments reliably by itself. Proposed: splice the text. Each entry is a chunk (its leading comment lines and its lines); untouched chunks are copied, a changed one regenerated, a removed one dropped with its comments, everything outside the list left byte for byte. That meets "keeps those of the untouched entries" with no "comments may be lost" sentence.
- "An untouched list is never written": today a `surface.slots` save re-dumps the file and re-indents a list written at column 0 (tried; comments and values kept). The splice should also restore the block when the list is not among the changes.
- Writing: `main` as the string `yes` (a bool dumps `true`, refused); omit empty keys (`name: ''` answers `"name" is one line`, not `no "name"`); digit slots as integers (a string dumps `'2'`); tags as a flow list like the documented example; quote the text `default` (dumped plain it reads as a reset, so the name vanishes); `[]` or null removes the key.

### R2 an invalid list in the file
A surface file whose `environments` fails a check is skipped whole by `layers.read_user`: `surface_view` then has `own = None`. The page would show no machine, and adding one replaces the key, passes `_candidate` and erases the user's entries. Refuse an `environments` change while the file's own list is invalid (server), and give `environments: null` in the view so the section is disabled and the banner shows the problems. Add a test (C3/C4).

### R3 refused rows
- `judgeFile` keeps the previous pending list on a refusal, and `act` puts a refused field back. An added empty row would be refused at once ("no name") and vanish. The page needs its own draft of the rows, judged when a field changes, not on "Add".
- While the draft list is refused, Save must not write the older accepted list behind the screen (disable Save, or drop the environments part and say so). Cancel, a reload and a stale surface file must clear or re-judge the draft.
- "On the row concerned": refusals are `chantier.yaml:<line>: environments: ...` of the candidate text, which the page does not have. The server can map each line to the entry's index (`yaml_subset` item `.line`) and add `rows` to the refusal body; documented in `server-api.md`.
- The rename sentence needs each row to remember its name in the base view, not only its position (a removal shifts positions).

### R4 code that assumes a scalar `surface.*` key
- `config_api._held`: `view["surface"][key.partition(".")[2]]` is `view["surface"][""]`: KeyError.
- `config_api._word` would journal the whole list; `_limit_line` would print it. Compare the full lists to decide that the key moved (a slots-only change must still give one line, C6), then emit names only in `old`, `new`, the board journal and `lines`.
- `config-page.js names()`: `FIELDS["environments"].id` is a TypeError.
- `config-save.js`: `key.startsWith('surface.')` would send it with the project's keys, which the server refuses.
- No other reader of `surface.slots` is affected (`_freed`, `slot_series.py`, `forge/journal.py` l.330 test their own key). A raised environment slot tells nobody: "counts from the next take".

### R5 width, screenshots, demo data
- `.config .settings` is `max-width: 720px`; the mock's section spans ~1110px. The mock's columns (150/170/64/1fr/112) fit in 720 with a ~190px note. Keeping 720 follows the page at the base; say it in the PR, since C8 lists only two differences.
- The demo surface has no root `chantier.yaml`: the after capture needs one (made-up machines, one `main: yes`), which also feeds the retaken images.
- `config-settings` is taken at 1400x860 and 375x812: on the phone the section is below the fold. Make `scripts/docs_screenshots.py` `config_settings` use a taller viewport; do not add a step that waits for the section, or the before (base checkout) fails.
- The mock's new row has slots prefilled `1`; the spec says an empty row: follow the spec.

## Questions for the user
None.

## Evidence plan

Kind: a visible page change plus a new write path.

Before and after (project's screenshot guideline, demo, fixed clock):
- `just docs-screenshots-pr <out> <base worktree, detached> config,config-settings`, then the same on the PR's worktree, both with the PR's script. PC and phone. Compare the after with `page.png` of `3-done/677-config-page-roles-as-flows-one-focused-c/prototypes/02-one-page/`; list each difference (C1, C8).
- Extra after-only captures of the demo board for what the doc images do not show: the Save bar naming "Environments", a refusal on its row, the rename line, the empty-list sentence.
- Retake `config*` in `docs/chantier-web/` (`--views config,config-settings`).

| Check | Shown by |
|---|---|
| C1 | captures; Node render with `view.surface` null |
| C2 | pytest on `config.put`: file bytes unchanged after each dry run; expected text after save with comments above, between and after entries, one-entry and remove-all cases; Node: Cancel sends no write |
| C3 | pytest: same list by page and by hand gives equal `chantier environments` output; `config.get` of a hand file |
| C4 | pytest, parametrized: no name, equal names, bad slots, two marks, invalid file (R2): text and row, file unchanged |
| C5 | Node `save`/`stale` acts extended with an environments change; pytest for the single surface request |
| C6 | pytest: one `config@1` line with names, none when untouched, one when only slots change |
| C7 | pytest with the read key; Node render with `writable` false; on the demo board, Playwright at 375px: `scrollWidth <= clientWidth`, and Tab/Enter through add, edit, mark, remove |
| C8 | the captures above |
| C9 | i18n parity test and `tests/test_board_design.py` |
| C10 | the PR's `check`, `eval-dry-run`, `just scenario (ubuntu-latest)`; the local Windows `scenario` only if CR-685 is top of its stack part; `just mod` not owed |

Cannot be shown: a real phone or a screen reader (emulated viewport and labels only); the newer-data frozen page live (Node render only).
