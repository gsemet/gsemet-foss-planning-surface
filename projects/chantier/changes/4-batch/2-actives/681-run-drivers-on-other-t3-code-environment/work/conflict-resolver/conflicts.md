# CR-681 restack onto CR-686

- result: rebase done, 2 of 2 commits; new head 819fd0aa40bdc2d7fe95f0529b631b5f50cb9c55 on 411c0a24; old head accfcaad, old base 68cc7ebc; not pushed
- gate: `just --justfile <worktree>/justfile --working-directory <worktree> check-changed chantier/batch-37/cr-686-spec-writer-card-gives-the-summary-comma`
- gate result: pass (whole suite selected: 5191 passed, 39 skipped; no failing line)
- open: none

## skills/chantier/scripts/cli/tests/test_help_topics.py (commit 2, budget comment)

- CR-686 side: keeps CR-679's comment line and adds CR-686's "no raise" line.
- CR-681 side: rewrites CR-679's line to also name CR-681's raise by `remote-driver`.
- choice: kept both lines of the CR-686 side unchanged and added one line for CR-681's raise after them, so CR-686's "that references figure" still points at CR-679's.
- `REFERENCES_TOTAL = 744_700` (merged without conflict, CR-681's figure): holds on the combined tree, the file's 27 tests pass.
