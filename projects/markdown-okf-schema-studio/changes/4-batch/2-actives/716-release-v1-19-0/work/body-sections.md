## Summary

Release 1.19.0: users can install what is on `main` since 1.18.0. Comments can name one element of a Mermaid or PlantUML diagram, a Mermaid label can be edited with a double-click, and large documents answer much faster.

## Deliverables

The version files, the dated changelog heading, and the release folder `docs/releases-notes/2026-12-31-v1.19.0/` with the notes, the announcement thread and their images. Both are rendered below.

## Changes

- Version 1.18.0 to 1.19.0 in the package, the lock file, the plugin manifests and the two plugin catalogs.
- Changelog lines moved under `## 1.19.0`, each with its commit and pull request.
- Release notes, announcement thread and five images.
- `test/integration/acceptanceRunner.ts`: `semgrep.js-shell-command`.
- Copilot catalog pin `copilot-plugin-v1.19.0`.

## Impacts

Merging this pull request publishes 1.19.0 to the VS Code Marketplace and Open VSX. The screenshots are in the rendered notes below.

## Blast radius

Grade: 3. A published version cannot be taken back; a fault is fixed by a new version.

## Test plan

- [x] New or changed tests: no new test; `test/integration/acceptanceRunner.ts` changed
- [x] Requirements: no behaviour change
- [x] Changelog: the version heading and references
- [ ] Local gates: `just check`, then `just preflight` on the final head (on Windows: static and security stages)
- [x] Heavy run of `main` before the version commit: run 53029106976 at `e5a8b1106`, green, `stress` and `perf` included
- [ ] Copilot plugin candidate prepared and promoted (static check is red until then)
- [ ] Review
- [ ] CI green
