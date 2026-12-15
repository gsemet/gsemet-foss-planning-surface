# Conflicts CR-616 (rebase on origin/main f6d3fa31)

- CHANGELOG.md, `## Unreleased`: both sides added a bullet (main: perf CR-613; ours: fix CR-616). Kept both, main's first, ours second.
- requirements/tiers/log.md: auto-merged, but wrongly (our `## 2026-12-15` entry landed glued to the end of main's `2026-12-14` entry, no blank line). Moved our entry above `## 2026-12-14` (newest first). This fix is an UNCOMMITTED working-tree change made after `git rebase --continue` (I may not commit): the Driver must commit it (amend or fixup).

Rebase done: HEAD cb18de2d on f6d3fa31, no merge commit.

Fast gate: `just requirements-lint` -> first run failed ("log.md line 13: a heading needs exactly one blank line before it"), after the log fix: exit 0. `uv run pytest test/build/test_review_skill.py -q` -> 64 passed.
