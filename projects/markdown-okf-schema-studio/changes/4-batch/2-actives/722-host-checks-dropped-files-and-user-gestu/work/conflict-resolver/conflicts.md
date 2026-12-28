# CR-722 restack onto 2d9cffef (CR-720)

- rebase: done, one commit, d8d5c685 -> e3929611ab2657224b1090e5fe5c35025cee7f1e; worktree clean; not pushed
- gate: `just check` NOT RUN (launcher: low memory, no full suite); it is still due before the push
- narrow checks on e3929611, all pass: `npm run compile`; the dropReferences, dropFiles.requirements and webHost tests (25/25); `just requirements-lint` (warnings only); `npm run check:limits`; `just check-no-merge-commits 2d9cffef`
- not run: `test/integration/dropFiles.test.ts` (real VS Code window; compiled only)
- open: none

## CHANGELOG.md, "Unreleased" (the only conflict)

Both sides added lines under the CR-720 `feat:` line. All four are kept, unchanged: the two
CR-722 lines first (where d8d5c685 had them), then CR-721, then CR-719.

## requirements/tiers/log.md (no conflict: `merge=union`)

The union merge dropped the blank line between the CR-721 entry and the CR-722 heading.
Added it back. `scripts/requirements_log.py` then reported "unchanged".
