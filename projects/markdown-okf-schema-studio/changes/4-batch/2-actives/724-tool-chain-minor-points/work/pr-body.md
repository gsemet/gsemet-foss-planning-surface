## Summary

Three tool-chain weaknesses found by a security review. `just update` downloaded whatever version of its update tool the registry had that day. A new install of the agent plugin in Claude Code or Codex served the skills of the latest commit under the last release's version label. With your own PlantUML JAR or command, some ways of naming a file were not checked, so a diagram could read a file outside the workspace.

## Deliverables

| | Before | After |
|---|---|---|
| Update tool | `npm exec --yes --package=npm-check-updates` (latest) | locked dev dependency, `npm exec --no -- ncu` (never downloads) |
| Claude Code and Codex catalogs | the repository at its current commit | the release tag `vX.Y.Z`, moved by the version commit |
| PlantUML check, JAR or command | `!include`, `<img:...>`, ... | also `!includeurl`, includes with no space, `<img src=...>`, `<img path>`, `sprite $name path` |

## Changes

- `package.json`, lock file, `justfile` (`update`): `npm-check-updates` is pinned by the lock file.
- `.claude-plugin/marketplace.json`, `.agents/plugins/marketplace.json`: the plugin source names the release tag; `scripts/version.py` moves it in the version commit.
- `src/core/render/plantUmlIncludes.ts`: the new forms follow the existing rules (inside the workspace passes, outside and computed paths are refused). The built-in engine is unchanged.
- Also fixed, each with a test: `<img::path>` (extra colons) was not checked; a name starting with `<` but not ending with `>` was skipped as standard library; a `!define` word expanding to `src=...` in an image tag was not checked.
- `CONTRIBUTING.md`, `README.md`, `docs/security-evidence.md`, requirements.

## Impacts

- No visual change. With your own JAR or command, a diagram using one of the new forms on a file outside the workspace now shows the refusal message.
- Claude Code and Codex installs serve the last release. Between the merge of a version pull request and the creation of its tag, a new install from these two catalogs fails.
- `just update` needs `just dev` to have run.

## Blast radius

Grade: 2. The PlantUML check is shared by every JAR or command render, and the catalogs and version script are part of the release. A revert restores the previous behaviour.

## Known gaps

- **UNVERIFIED:** which of the new forms PlantUML 1.2026.8 really reads; they come from its source code.
- **UNVERIFIED:** real installs with Claude Code and Codex from these catalogs.
- A name with a URL scheme (for example `zz:/../../x`) passes the check as before; whether PlantUML reads it as a file is not proven.

## Test plan

- [ ] New or changed tests (they fail on the previous code)
- [ ] Requirements: SwRS updated, markers in code and tests, `just requirements-update`
- [ ] Changelog: two lines under `## Unreleased` in `CHANGELOG.md`
- [ ] Local gates
- [ ] Review
- [ ] CI green
