# CR-642 rebase onto CR-637 (11ba1666)

Rule: CR-637's names (forge reader, planning sync, Chantier Board, `forge/` and `plansync/` modules) with CR-642's additions.

- AGENTS.md (2 hunks): CR-637 wording + `surface-slot@1` in the Foreman watcher's lines; CR-637 "forge reader" paragraph + the `surface-slot@1` append sentence. Also line 42 "surface's writer" -> "surface's planning sync" (CR-642 text in CR-637 words).
- docs/planning-folder.md (3), docs/server-api.md (1): CR-637 text + `surface-slot@1` (type list, who writes, wake table) and `batch.slots` / `held_back` / `timeline.slots` in `project.state`.
- board/command.py: CR-637 imports, `load_board` from `playbook.layers_key` (CR-642 moved it there).
- commands/batch_status.py: `plansync_line` + `from chantier.core import surface_words`.
- forge/feed.py: `forge.state`, `layers_key.load_board`.
- playbook/layers.py: `read_key`/`load_board` stay removed (moved to `layers_key.py`, docstring now says `chantier board`).
- forge/schemas.py: import block rebuilt (forge names, `schemas_config`, `schemas_surface`, `schemas_forge` with `WaitCleared1`).
- forge/schemas_forge.py (2): docstring in CR-637 words, `WaitId` import. forge/schemas_config.py, schemas_surface.py (added by CR-642 as hub/): `chantier.hub` -> `chantier.forge`; same in commands/surface_told.py, tests/test_board_config_surface.py, tests/test_surface_slots.py.
- forge/journal.py: imports from `schemas`, `schemas_config`, `schemas_forge`; docstring trimmed by 2 lines to stay at 400 lines (test_code_targets). THIS EDIT IS NOT COMMITTED (see below).
- tests/test_board_config.py, tests/test_event_types.py: forge imports + `schemas_config.config_text`.
- tests/test_help_topics.py (commit 2): measured on the merged cards, topics 371,153 and references 703,253 bytes; figures set to exactly those (TOPICS_TOTAL 371_153, REFERENCES_TOTAL 703_253), with a CR-642 comment line.

Fast gate: `just check-changed chantier/batch-36/cr-637-name-the-server-chantier-board-its-clien` (before the journal.py trim): 2 failed, 2550 passed.
- test_code_targets: forge/journal.py 402 lines > 400: fixed by the uncommitted docstring trim; re-ran test_code_targets, test_event_types, test_help_topics, ruff check and format: only the next one fails.
- test_event_types::test_the_shipped_schemas_are_the_published_models_in_canonical_form: `forge/schemas.json` is CRLF in this Windows worktree; `.gitattributes` still says `eol=lf` for `.../chantier/hub/schemas.json`, a path CR-637 renamed (a CR-637 miss, not a conflict). Not touched.
