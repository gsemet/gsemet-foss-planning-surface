# CR-689 conflicts
rebase: done, 49aaba2 onto origin/main 78da278, new head ecf3b0e2a8e98d026bc1dcb7643a5cf1d28bce2d (one commit)
gate: `just check-changed origin/main` passed (1137 passed, 72 of 286 test files selected; format, lint, mypy, lock, web, release notes ok)
open: none

## CONSTITUTION.md, section `brief` (one hunk, both intents kept)
- main (HEAD): `brief` records nothing and runs no git write, "but for the `newest@1` line below" and the copies in `work/scratch/`.
- CR-689: for the Foreman the printed prompt opens with its numbered first line and the command reads the seat; it still records nothing and runs no git write, but for those copies.
- Choice: CR-689's Foreman sentence, then its "It still records nothing ..." sentence with main's `newest@1` exception added; lines rewrapped. CRLF working-tree endings, no BOM, as before.

## Auto-merged files, both sides checked (diffs against the old base 938b345 and against 78da278)
- roles.yaml: main's `message-paused-driver` rows; CR's `session_first` (comment and foreman role) and `brief` in the foreman commands.
- commands/brief.py: main's `inspector_lines(repo, batch, c, ...)`; CR's `foreman_facts` call, removed helpers and `session_first` template.
- roles_data.py: main's `default_effort` and `WORKER_EFFORT` import; CR's `session_first` field and check.
- references/concepts.md: main's Handover entry; CR's Foreman prompt sentence.
- The other staged files were not changed by main.
