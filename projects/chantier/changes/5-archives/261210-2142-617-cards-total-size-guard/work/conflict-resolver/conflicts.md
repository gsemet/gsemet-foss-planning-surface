# CR-617: rebase of 160f5d17 onto a80a694e (CR-613's branch)

Result: db660520, one commit on a80a694e. Not pushed.

## Hunk 1: `skills/chantier/scripts/cli/tests/test_help_topics.py`, the figures block

- Base side: raised the per-topic figures `ticket-summary` (2736 to 2751), `titles` (1647 to 1742)
  and `issues` (3112 to 5689) inside `_FIGURES`.
- CR side: removes `_FIGURES`, `TOPIC_BYTES`, `CUT_FROM` and adds `TOPICS_TOTAL` and
  `REFERENCES_TOTAL`.
- Choice: the CR's two totals. The three raised figures guard card text the base added, which the
  totals now count. The base changed nothing else in this file (no assertion, no topic).

## Figures set on the resolved tree

- `TOPICS_TOTAL` 359_300 to 362_000 (measure 361 930, CRLF as LF, 207 files).
- `REFERENCES_TOTAL` 669_800 to 679_900 (measure 679 842, 247 files).
- Comment's base commit: 4090cdf4 to a80a694e.
- `work/pr-body.md` and `work/measures.txt` were not touched: any figure they quote is the old
  base's.

## Checks on what the base added

- `topics.json` merged with no conflict: the base added the `issue-griller` role to two topics and
  no `review_by` key.
- `rg` over the worktree at the resolved tree: no `review_by`, `TOPIC_BYTES`, `_FIGURES` or
  `CUT_FROM` left (only the two new total names).

## Fast gate

`just check-changed a80a694e`: passed (ruff format and check, mypy, uv lock, biome, 44 of 230 test
files selected, 807 passed, release notes ok). No long gate run.
