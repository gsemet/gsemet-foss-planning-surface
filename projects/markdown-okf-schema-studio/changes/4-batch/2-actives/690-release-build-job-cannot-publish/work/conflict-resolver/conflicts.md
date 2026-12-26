# CR-690 rebase onto origin/main 8ff00b5e
rebase: done; 789b81ab (on 17f10de5) -> d48fe345, one commit, message unchanged, not pushed
gate: the rules name none; `uv run --no-sync --group requirements python scripts/requirements_log.py --check requirements/tiers/log.md`: passed
gate: `just requirements-ids-check origin/main`: FAILED only on SwRS-MDOKFSTUDIO-DELIV-049 "also added by origin/chantier/batch-16/cr-690-... (789b81ab)", this branch's own pushed head
tests: pytest on test_release_split.py, test_workflows.py, test_release_comment_job.py, test_release_copilot_plugin_job.py (test/build/): 160 passed
not run: `just check` (ordered not to)
open: none

## requirements/tiers/swrs/delivery/index.md (end of the list, one hunk)
- main added DELIV-050 and DELIV-051, the commit added DELIV-049. Kept all three lines, in id order: 049, 050, 051.
- `just requirements-update` then reported 0 indexes and 0 requirement projections updated, and changed no file.

## requirements/tiers/log.md (union merge, not a marked conflict)
- No damage: 10 lines added, 0 removed, blank lines in place, no duplicated `###` heading.

## Drift against 789b81ab
- Outside log.md and index.md: same stable patch-id (0b9115fc), same 20 files in the commit.
- main changed no release workflow. In scripts/, unpack_vsix.py changed in its docstring only; release.yml does not call it.
- Also from main, under this commit: justfile (`ci-visual` runs `test:walks`), package.json and package-lock.json (`test:walks`, nanoid override), ci.yml (a timeout comment). None is the release job.
