# CR-574 restack: 12e930c onto b203573 (CR-573), old base origin/main 6152bb7

Rebase finished. New head: a6edd89f4adc1f93020d686854959f5caecb90f8.

## Hunks

One conflicted file, one hunk: `skills/chantier/scripts/cli/tests/test_eval_audit_readers.py`, end of file.

- Both sides appended independent tests at the same place.
  - CR-573: `CALL`, `RUN`, `test_a_function_or_alias_that_holds_the_cli_is_followed`, `test_a_take_through_a_function_owes_its_epoch`.
  - CR-574: `PAD`, `test_a_scratchpad_write_passes_unless_it_is_a_script`, `test_a_shell_write_of_a_script_in_a_scratchpad_is_seen`.
- Choice: keep both blocks whole, CR-573's first, CR-574's after.

`evals/kit/audit.py` merged without conflict. Its tests (both CRs') pass.

## Left uncommitted: the Driver must fold it into a6edd89f

My resolution dropped the space after `CALL =` and `PAD =`, and the file's final newline. I saw it only
at the fast gate, after `git rebase --continue` had made the commit. a6edd89f therefore fails
`just check` (`ruff format --check`). The fix (3 lines, that file only) is in the worktree, unstaged;
I may not commit. Amend it into a6edd89f before any push.

## Fast gate

Command: `just check`, in the worktree, on a6edd89f plus the unstaged fix above.

1. On a6edd89f as committed: failed at `ruff format --check` (the file above, `CALL ='uvx`, `PAD ="C:`, final newline).
2. With the fix, in this shell as it was (`NO_COLOR=1`): 2 failed, 3770 passed, 39 skipped:
   `test_live_ready.py::test_the_interactive_screen_links_the_pr_and_colours_the_state_words`, both cases
   (the colour codes are absent).
3. With the fix and `NO_COLOR` removed from the environment: exit 0, 3772 passed, 39 skipped.

Not run by me: `just mod` (the rebased commit changes `hooks/`), `just eval-dry-run` (it changes `evals/kit/`),
the long gate. The earlier runs were at 12e930c.
