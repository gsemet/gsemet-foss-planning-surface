# CR-614 restack: conflicts

Old head 4a72216e (base origin/main ad127fdd), new base
chantier/batch-35/cr-611-add-a-factory-alias-to-chief-of-staff (8aab445b), new head 6481eb41.
One commit replayed; two files conflicted, one hunk each.

## skills/chantier/scripts/cli/tests/test_brief_bytes.py, module docstring

Both sides appended a sentence after CR-598's. Kept both: CR-611's first, then CR-614's.
`BRIEF_BYTES` merged without conflict (CR-611's chief-of-staff, griller and foreman figures,
CR-614's worker card figures).

## skills/chantier/scripts/cli/tests/test_help_topics.py, `_FIGURES` first lines

- CR-614's side: `worker-shell=1492`; `verifier-description` and `inspector-audit` removed
  (the pages are deleted).
- Base's side: `lease=3269` (it was 3052, which CR-614 had only carried unchanged).

The rest of the table merged without conflict (base's raised figures and `factory=5137`).

## Fast gate

`just --justfile <worktree>/justfile --working-directory <worktree> check-changed chantier/batch-35/cr-611-add-a-factory-alias-to-chief-of-staff` at 6481eb41: passed (ruff, mypy, uv lock, biome;
22 of 225 test files selected, 277 passed; release notes ok).
