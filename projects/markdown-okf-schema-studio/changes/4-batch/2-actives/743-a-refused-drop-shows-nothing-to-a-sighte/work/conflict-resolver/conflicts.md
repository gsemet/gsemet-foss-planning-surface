# CR-743 conflicts

rebase: done. HEAD 6dc4eba120ee793813f4397afc0758c42ad81d1a on origin/main 27cd6f626c59abdf3e01f7a5a0ffd6a9869b0dc5; one commit, message and trailer unchanged, no merge commit, tree clean, not pushed.
fast gate: `just check` (the project's fast gate) NOT run: the order forbids it, machine memory is very low.
run instead, all pass at the final tree: `npm run compile`; `node scripts/node-test.mjs conflict` on runtimeFileDrop, dropFiles.requirements and dropNoticeInChromium (29/29, headless Chromium, no VS Code window); `uv run --no-sync --group requirements --group docs pytest test/build/test_workflows.py` (129 passed).
`just dev` run after each rebase (exit 0); `just requirements-update` run after each, no file changed.
not run: `just preflight`, test/integration/dropFiles.test.ts (real window, CI).
open: none

## Rebase 1, onto ea11446b2 (base of the branch was c83b8613f)

- `CHANGELOG.md`, Unreleased: kept both. CR-743 line on top (newest first), then every entry of main.
- `package.json`, `test:breakout`: main's file list, plus `out/test/page/dropNoticeInChromium.test.js` after `listDirectionInChromium`.
- `test/build/test_workflows.py`, `chromium_files`: main's names, plus `"dropNoticeInChromium"` in the same place as in package.json.
- `test/page/runtimeFileDrop.test.ts`, imports: the union (`RuntimeElement`, `insertPointsOf`, `MOVE_IDENTIFIERS`, `openBlockEditorWithSource`).
- `test/page/runtimeFileDrop.test.ts`, end of file: main's S3 test (block or property editor open), then the CR's helpers and S5 tests.
- `test/session/dropFiles.requirements.test.ts`, `send`: main's parameter name `at` (the CR called it `pageRevision`), plus the CR's `dropId: 4` in the message.
- `test/session/dropFiles.requirements.test.ts`, end of file: main's S3 and S4 tests, then the CR's S5 test.

## Rebase 2, onto 27cd6f626

origin/main gained 4 commits during rebase 1 (PlantUML file check, plugin installs, update tool).

- `CHANGELOG.md`, Unreleased: kept both. CR-743 line on top, then main's two new entries and the older ones.

## Merged without conflict, checked

- `requirements/tiers/log.md`: the CR entry is under `## 2026-12-29`, every entry of main kept. One blank line added by hand before its `###` heading, which the union merge had joined to the entry above.
- `requirements/tiers/swrs/editing/SwRS-MDOKFSTUDIO-EDIT-075.md`: main had not changed it; S5 does not collide.
