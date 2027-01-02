## Summary

Some dependencies are held at an old version by a package that depends on them, so Dependabot's own runs fail on them. This pull request moves them forward with overrides: KaTeX, lodash-es and minimatch in the npm locks, and docutils in the Python lock.

## Deliverables

| Package | Where | Before | After | Held back by |
| --- | --- | --- | --- | --- |
| `katex` (ships) | root, direct | 0.19.4 | 0.19.8 | nothing |
| `katex` | root, under `@excalidraw/mermaid-to-excalidraw` | 0.16.47 | 0.19.8, one copy | `mermaid` 11.17.2 asks for `^0.16.47` |
| `lodash-es` | root, under `langium` | 4.17.21 | 4.18.1, one copy | `chevrotain` 11.0.3 asks for 4.17.21 |
| `minimatch` | root | 10.2.6 | 11.0.33 | `@stryker-mutator/core` and `@vscode/vsce` ask for `minimatch` 10 |
| `minimatch` | `.github/release-tools` | 10.2.6 | 11.0.33 | `@vscode/vsce` |
| `docutils` | `uv.lock`, group `docs` | 0.22.4 | 0.23.2 | `sphinx` 9.1.1 asks for `<0.23` |

Not moved:

- `mcp` stays at 1.29.0 in the group `security` (1.30.0, on the same 1.x line, in `plugin-scanner`) and `wcmatch` at 8.5.2: `semgrep` 1.190.0 asks for those ranges, and `uv pip check` in the CI job `security` refuses others.
- `mcp` stays on the 1.x line: `semgrep` imports `mcp.server.fastmcp`, which `mcp` 2.4.1 does not have, and `hol-guard` (behind `plugin-scanner`) asks for `mcp<2`.
- `pillow` stays at 13.0.0, the newest release on PyPI.

## Changes

- `package.json`: `katex` `^0.19.8`; overrides for `katex` (follows the direct dependency), `lodash-es` (under `@excalidraw/excalidraw`) and `minimatch`.
- `.github/release-tools/package.json`: the same `minimatch` override, and the release test now expects it there.
- `pyproject.toml`: a uv override for `docutils` (`>=0.23.2,<0.24`).
- The three lock files follow. Besides the packages above, `brace-expansion` moves from 5.0.12 to 5.1.6, `@isaacs/nonrecursive-glob-match` 1.1.15 arrives, and the nested `commander` 8.3.0 goes.
- `CONTRIBUTING.md` ("Dependency overrides") says what each override is for and when it can go.

## Impacts

Maths is now rendered with KaTeX 0.19.8. No other change of the shipped packages: of the packages the built extension carries, only KaTeX moved, and the VSIX holds the same file names as the one built from the base.

No visual change: the visual tests, formulas included, pass at a7448c0 with the reference pictures unchanged.

## Blast radius

The KaTeX bump reaches every formula; `minimatch` 11 reaches the packaging tools. A `git revert` restores the previous locks.

Grade: 2

## Test plan

- [x] New or changed tests: the release test of the publish tools' overrides includes `minimatch`
- [x] Requirements: no behaviour change
- [x] Changelog: one line under `## Unreleased`
- [x] Local gates: `just sphinx-check` (304 tests), the release tests (18) and both `uv pip check` passed at a7448c0; the full `just check` passed before the branch was rebased, and the CI covers the head
- [x] Review: passed at a7448c0 (carried from fa32268, whose files are identical)
- [x] CI green at a7448c0, including the jobs that run in a real VS Code (one acceptance job passed on its second attempt)

## Autonomous decisions

- `mcp` and `wcmatch` were planned to move to 1.30.0 and 13.0.2. They keep their versions instead of loosening the `uv pip check` step of the CI job `security`.

## Known gaps

- `just mutation-core` does not run: its checker's self-test fails to load `typescript/unstable/sync` with the locked TypeScript 7.1.2, which this change does not move. So `minimatch` 11 in Stryker is not verified by a mutation score; a probe run without the checker selected the expected file, then stopped on a failing test of the initial run.
- One acceptance test timed out waiting for the preview to render, then passed on a re-run.
- The publication with the new `minimatch` is only proved by a real release.

## Internal references

CR-758, batch-16.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
