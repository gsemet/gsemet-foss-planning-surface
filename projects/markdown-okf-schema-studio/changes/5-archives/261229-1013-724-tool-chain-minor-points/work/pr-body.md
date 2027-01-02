## Summary

Three tool-chain weaknesses found by a security review. `just update` downloaded whatever version of its update tool the registry had that day. A new install of the agent plugin in Claude Code or Codex served the skills of the latest commit under the last release's version label. With your own PlantUML JAR or command, some ways of naming a file were not checked, so a diagram could read a file outside the workspace.

## Deliverables

| | Before | After |
|---|---|---|
| Update tool | `npm exec --yes --package=npm-check-updates` (latest) | locked dev dependency, `npm exec --no -- ncu` (never downloads) |
| Claude Code and Codex catalogs | the repository at its current commit | the release tag `vX.Y.Z`, moved by the version commit |
| PlantUML check, JAR or command | `!include` and the colon image tag | also `!includeurl`, includes with no space, image tags with a space or `src=`, `sprite`, scheme-like names, nested image tags, `~` in image paths, home-folder includes |

## Changes

- `package.json`, lock file, `justfile` (`update`): `npm-check-updates` is pinned by the lock file.
- `.claude-plugin/marketplace.json`, `.agents/plugins/marketplace.json`: the plugin source names the release tag; `scripts/version.py` moves it in the version commit.
- `src/core/render/plantUmlIncludes.ts`: the check knows the forms above. The built-in engine is unchanged.
- `CONTRIBUTING.md`, `README.md`, `docs/security-evidence.md`, requirements.

## Impacts

- No visual change: only the existing refusal message can appear. With your own JAR or command, a diagram that reads a file outside the workspace through one of these forms now shows the refusal message.
- Newly refused by choice: some image paths and theme folders written from the home folder, and some computed names with a non-web scheme.
- Claude Code and Codex installs serve the last release. Between the merge of a version pull request and the creation of its tag, a new install from these two catalogs fails.
- `just update` needs `just dev` to have run.

## Blast radius

Grade: 2. The PlantUML check is shared by every JAR or command render, and the catalogs and version script are part of the release. A revert restores the previous behaviour.

## Autonomous decisions

- The check also covers `sprite`; some home-folder paths and computed names are refused by choice.

## Known gaps

- Deeper preprocessor forms are out of this change. These are procedures, variables and indirect calls.
- A standard library include or theme with a trailing comment can be refused in rare cases.
- The repository tests run no PlantUML JAR. A run of the 1.2026.8 JAR outside them, at d30e79b (carried from 8147b64), showed that `!includeurl`, the unquoted includes with no space, the image forms and `sprite` are read; the quoted includes with no space and `!import` were not seen to read a file and are refused as a precaution.

## Test plan

- [x] New or changed tests (PlantUML, catalogs, version script, update recipe)
- [x] Requirements: SwRS updated, markers in code and tests, `just requirements-update`
- [x] Changelog: two lines under `## Unreleased` in `CHANGELOG.md`
- [x] Local gates: `just check` passed at d30e79b (carried from 3d845ff, same tree)
- [x] Review: approved, last change committed as d30e79b
- [x] Real installs in Claude Code and Codex give the `skills/` folder of v1.18.0 at d30e79b (carried from 8147b64)
- [x] CI green at d30e79b

🤖 Generated with [Claude Code](https://claude.com/claude-code)
