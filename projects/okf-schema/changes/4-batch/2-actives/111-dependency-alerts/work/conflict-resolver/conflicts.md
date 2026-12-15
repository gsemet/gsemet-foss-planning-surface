# CR-111 restack onto CR-110 (2b33e52)

Command: `git -C <worktree> rebase --onto 2b33e52 776896a` (776896a = old CR-110 head carried by 111; this drops the stale copies e8c167e, 539bf7b, 776896a and replays only CR-111's own commit 272e3a0).
Result: no conflicted hunks. New head 3075753 on top of 2b33e52; one commit, no merge commit.
(ced5465 is already in the new base's history; e8c167e's content is in the base as 45aa6f7.)

Fast gate (as run in the worktree): `just style-check` and `uv lock --check`: pass (ruff format 84 files already formatted, ruff check passed, uv lock resolved 75 packages). The long gate (`just preflight`) was not run.
