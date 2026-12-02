# Round 1, coder D: board, docs, evals

Worktree `C:/Users/gaeta/Projets/chantier.worktrees/batch-33-CR-548`, base `d67855b8`. Nothing is
committed. Only chunk D's files were touched (paths under `skills/chantier/scripts/cli/src/chantier/`
are written `src/`).

## Checklist

1. Board view and words: done.
   - `src/clients/web/js/views/config-limits.js`: `LIMITS` gains `context.autocompact` (id
     `autocompact`, min 1) and `context.maximum` (id `maximum`, min 1). `limitsTab` draws
     `view.context_warnings` above the rows, one `note bad` line each (an existing class, so no CSS
     change). The header comment is reworded for the four numbers.
   - `en-board.js`/`fr-board.js`: `config.limits.autocompact`, `.maximum` and both `.text`. The
     autocompact's text carries the S2 sentence word for word. The maximum's text says it is the
     safety net for a missing or badly configured autocompact. Both say "applies from each
     Driver's next take".
   - `en-help.js`/`fr-help.js`: "Two limits" is now "The limits", and the four keys are listed.
     Biome reformatted the English body into double quotes because of the added `\'`.
   - `DESIGN.md`: not changed. It says nothing about the Limits tab, and the change uses existing
     classes only.
2. `config_api.py`: done. `_limit_line` gives `<key> <old> -> <new>: applies from each Driver's
   next take` for a `context.*` key. A save's `lines` end with `view["context_warnings"]`, and the
   docstring says so. `hub/schemas.py`: done. `LIMITS` gains the two keys, and `config_text` for a
   `context.*` key ends `; applies from each Driver's next take; tell the user, act on nothing`.
   `Config1` is unchanged, so `board/api/protocol.json` does not move.
3. `edit.py`, `edit_text.py`, `edit_views.py`: done. The view dict gains `"context_warnings"`,
   computed by `edit_views.context_warnings(hosts, limits_view)`. That function builds
   `{key: {"value": effective}}` and a Claude Code `resolved` from the view's own claude rows
   (`agent.effective`, `start`), then calls `context.context_warnings(values, "claude", resolved)`.
   The board shows the Claude Code warnings whatever the host, since the page edits every host.
   It lives in `edit_views.py` because adding it to `edit.py` took that file over the 400-line
   limit of `test_code_targets.py`. Writing and checking already ran off `LIMIT_KEYS`. The
   docstrings say "the limits" and name the four keys.
4. Docs: done.
   - `AGENTS.md`: "the two limits (`specifying.parallel`, `batch.slots`)" is now "the limits
     (`specifying.parallel`, `batch.slots`, `context.autocompact`, `context.maximum`)". The
     `config@1` line says "the limits".
   - `CONTRIBUTING.md` (~124): "the limits".
   - `docs/agents-and-models.md`: new section "The Drivers' context limits" (between Fallbacks and
     Models). It has the S1 block, both settings, the S2 sentence, the host matrix, the three
     warnings and the known gaps.
   - `docs/web-board.md`: the config@1 sentence (~70) covers the four keys and quotes the
     context-key line. The Limits paragraph (~126) covers the two new rows, the S2 sentence, the
     warnings and when a change applies.
   - `docs/server-api.md` (~120): `config.get` names the four limits and `context_warnings`.
     `config.put` names the lines and the warnings.
   - `docs/tutorial-claude-code.md` (~239): the Drivers compact at the shipped autocompact
     (300,000), the others at 200,000. It also covers the maximum, the Limits tab,
     `playbook --context` and the S2 limit.
   - `docs/proofs/claude-code.md` (`compact`): the recommendation's "the plugin's agents carry
     200,000" now reads "the plugin's Drivers carry the shipped `context.autocompact`, the other
     agents 200,000". A new paragraph, "The Drivers' window", gives the files, the S2 sentence, the
     maximum, the known gap and the trial. Headings are unchanged (`test_host_rows`).
5. `evals/kit/audit.py`: done. `WINDOW = 200_000` is replaced by `agent_window(agent_type)`. It
   reads `autoCompactWindow` in the frontmatter of `ROOT / "agents" / f"{type.removeprefix('chantier:')}.md"`
   and returns None for a missing file or key. J17 checks `peak <= window` per agent and makes no
   claim for an agent whose file declares no window. Checked: cr-driver 300000, coder 200000,
   board-griller None. `just eval-dry-run`: run, 26 of 26 cases as expected.
6. `git grep -nE "115[,_]?000|130[,_]?000" -- docs evals AGENTS.md ':!docs/release-notes' ':!evals/results'`:
   nothing (exit 1). Done.

## Tests

The four-key assertion: CR-539's test (`test_board_config_fallback.py`, the "limits holds exactly
two keys" assert) does not exist at this base. I wrote the four-key assertion in
`cli/tests/test_board_config.py` as the new test
`test_the_limits_hold_the_context_keys_and_a_save_says_when_they_apply_and_warns`. The test checks
that `set(view["limits"])` holds the four keys and that the shipped values give no warning. A save
of `context.maximum` 200000 gives the `applies from each Driver's next take` line, W1 in
`view.context_warnings`, and W1 as the reply's last line. `config_text` for a context key ends as
expected. `SAVES` gains `autocompact` and `maximum`, so each now writes one `config@1` line per
changed key. At the restack onto CR-539, its two-key assert must become these four keys.

## Gates run

- `uv run --no-sync pytest -q -n auto` (from `cli/`) on `test_board_config.py test_board.py
  test_board_design.py test_board_help.py test_event_audience.py test_event_types.py
  test_forge_hub.py test_limits.py test_playbook_config.py test_context_limits.py
  test_board_web_menu.py test_board_dashboard_client.py test_board_read_key.py
  test_board_running_lane.py test_card_homes.py test_command_names.py test_host_rows.py
  test_code_targets.py`: all pass, after `_context_warnings` moved to `edit_views.py`.
- `uvx ruff@0.17.5 format --check` and `check` on the touched Python files: pass.
- `uvx --from nodejs-wheel==24.19.0 npx --yes @biomejs/biome@2.6.7 check src/clients/web`: pass.
- `uv run --no-sync --group dev --with mypy==1.20.0 --with types-psutil mypy`: no issues, 572 files.
- `just eval-dry-run`: 26 of 26 cases as expected (324 s).
- `just check`: not run (the tree is mid-edit, as the round said).

## Open points and hand-over

- `src/clients/web/js/api/config.js:8` still says "or one of the two limits". It is a comment only,
  outside my file list, so I left it.
- A save's warnings come back in `lines`, and `views/config.js` (not mine) draws `lines` as green
  `note ok` lines. After the save the view reloads, and the Limits tab shows the same warnings as
  red lines above the rows. Marking `context warning:` lines in `config.js` would make the saved
  lines red too.
- No screenshot of the Limits tab yet. The spec's acceptance asks for one in the PR body.
- Line endings: the `.py` files stay CRLF in the working copy (autocrlf) and the web files stay LF
  (`.gitattributes`).
