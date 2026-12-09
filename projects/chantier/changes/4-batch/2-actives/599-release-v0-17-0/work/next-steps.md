# CR-599: where the release stands

The release folder is written, uncommitted, in the worktree:
`docs/release-notes/2026-12-10-v0.17.0/` (notes, thread, three pictures). Picture sources are in
`work/release-src/`.

Left, once the report PR of eval run 11 is open:

1. `git -C <worktree> rebase origin/<report branch>` (the folder is untracked and survives).
2. In `release-notes.md`: replace `CLAIMS_PENDING` with the claims of
   `evals/results/claims-v0.17.0.md` that are not `exercised`; update the `32 changes` count
   (`git rev-list --no-merges --count v0.16.0..HEAD`); rename the folder if the PR opens on another
   day than 2026-12-10.
3. Check every `feat:` and `fix:` commit has a claims row (report a missing one, never add it).
4. `just release minor`, push, open the version PR on `main`, then the long gate at its head.
