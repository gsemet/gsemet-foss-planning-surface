# Conflicts: rebase of CR-654 onto CR-652's head 19f85325

Two files conflicted (both under skills/chantier/scripts/cli/tests/).

## test_brief_bytes.py, BRIEF_BYTES
- `demo-driver: 6_200` kept (my side; no conflict).
- chief-of-staff / griller / foreman: both sides changed. Base had exact figures (11_938 / 8_304 / 8_172), mine rounded figures from before the base. Remeasured on the merged cards: chief-of-staff 12038, griller 8404, foreman 8172 (unchanged by CR-654). Set 12_100, 8_500 (next 100, the file's convention) and kept the base's 8_172 for the foreman. board-griller 3_579 kept from the base.

## test_help_topics.py, TOPICS_TOTAL / REFERENCES_TOTAL
- Kept both comments (CR-652's and CR-654's). Remeasured on the merged cards: topics 382,825, references 722,751. Set 382_900 and 722_800 (next 100, as CR-654's comment says).

## Fast gate
Command: `just check-changed chantier/batch-36/cr-652-griller-shows-more-mocks-in-the-current-` (also `just roles`, `just lint`), run in the worktree after the rebase.
Result: green. `just roles`: 22 roles, 18 wrappers agree. `just lint`: all passed (ruff, mypy, biome). check-changed: 4844 passed, 39 skipped; release-notes ok. Log: work/conflict-resolver/check-changed.log.
