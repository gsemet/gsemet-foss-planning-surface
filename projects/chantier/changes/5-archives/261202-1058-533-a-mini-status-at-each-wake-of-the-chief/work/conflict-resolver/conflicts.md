# CR-533 rebase onto chantier/batch-33/cr-521-group-chantier-help-and-list-each-role-s

The branch carried CR-534's old commit a11c696f under CR-533's cec51885; the base holds the same
patch as 9f87f438 (equal `git patch-id`), so the rebase was
`git rebase --onto <base> a11c696f`: only cec51885 replayed, now 4df615c8.

## Conflicted hunks

- `skills/chantier/references/chief-of-staff.md` (Direct mode paragraph): kept the base's
  paragraph (with CR-520's `$CHANTIER host own-session-id`) and put CR-533's mini-status line
  above it, as CR-533 placed it.
- `skills/chantier/references/topics/wakes.md` (two bullets): kept the base's wording (the host rows
  named as `$CHANTIER host heartbeat` / `$CHANTIER host run-watcher`, CR-520) and added CR-533's
  clause to the "Keep each turn short" bullet: "the Chief of Staff's wake ends with its mini status
  (`help wake-status`), the Foreman's with nothing more".
- `skills/chantier/scripts/cli/tests/test_brief_bytes.py` docstring: the base's CR-520 text, plus
  CR-533's clause (the Chief of Staff's figure raised by its mini-status line).
- `test_brief_bytes.py` figures: the base's lowered figures (CR-520); CR-533's raise reapplied on
  them: chief-of-staff 8,700 -> 8,900 (measured 8,831 after the rebase, rounded up; still under
  CR-520's 9,000). griller and foreman keep the base's 5,100 and 6,700.
- `skills/chantier/scripts/cli/tests/test_help_topics.py` (`test_for_lists_only_that_roles_topics`):
  kept the base's assertions (first line `commands: ...`, CR-521, topics from `out[1:]`) and added
  CR-533's wake-status assertion, reading `out[1:]`.

No BOM added (none of the four files had one); line endings unchanged.

## Fast gate

`just check` in the worktree at 4df615c8 (Windows, NO_COLOR unset): exit 0, 3165 passed,
39 skipped; log `conflict-resolver/just-check.log`.
