# CR-132 r1: restore the gate's by-products

Result: done. `git status --porcelain` is empty; HEAD stays b4d4682c15c6b96b2e1276d31b1a1b7592b4367b.
Gate: not run (the note says not to run it again).
open: none

- [x] done: checked `git diff --ignore-space-at-eol`: the only content change was in `CHANGELOG.md`
  (the regenerated `## v0.22.0 (2026-12-27)` heading and its blank line).
- [x] done: the ten files under `examples/okfreq-examples/` had line-ending differences only.
- [x] done: restored these eleven paths to HEAD by name (`git restore --source=HEAD --worktree`); no commit.

Restored, under `examples/okfreq-examples/`:

- `dist/`: `requirements-manifest.json`, `requirements-manifest.schema.json`,
  `requirements-report.json`, `requirements-report.md`, `requirements-use-case-diagram.svg`
- `requirements/`: `config.yml`, `tiers/strs/StRS-CORE-001.md`,
  `tiers/swrs/SwRS-CORE-001.md`, `SwRS-CORE-002.md`, `SwRS-CORE-003.md`

And `CHANGELOG.md`.
