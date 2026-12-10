# Conflicts: CR-592 joins the stack on CR-591 (8a77129)

Rebase: `git rebase --onto chantier/batch-34/cr-591-stop-two-timing-flakes-in-the-surface-bo origin/main`
from 77aaf0b2; result b71091ae (05adeb3e, df85304e, b71091ae on 8a771292). Not pushed.

## skills/chantier/scripts/cli/tests/test_brief_bytes.py (commit dde8601f)

1. Docstring: CR-584's sentence (base) and CR-592's sentence (ours) were both added after
   CR-581's. Kept both, CR-584's first, then CR-592's.
2. `"griller"`: base 5_800 (CR-584), ours 5_700 (the old figure). Kept 5_800.
3. `"foreman"`: both raised 7_100 to 7_200, each alone. Together the Foreman's brief measures
   7,231 bytes, so the figure is now 7_300 (rounded up, the file's rule).

## Semantic conflict, not flagged by git: skills/chantier/scripts/cli/tests/test_reload_rules.py

CR-592's new test `test_a_foreman_is_given_the_command_that_reads_the_project_rules` read the
brief path from `out[-1]`; on the base, `brief` prints a start block after the `Read` line (last
line `effort: medium`), so it failed with FileNotFoundError. Fixed by using the base's
`brief_path` helper from `test_driver_prompt`, as CR-584 did in `test_brief_bytes.py`.
This edit is left UNCOMMITTED in the worktree (my card forbids committing): the Driver commits it
(a fixup of 05adeb3e, or its own commit).

## Fast gate

`just check-changed chantier/batch-34/cr-591-stop-two-timing-flakes-in-the-surface-bo`
- before the test_reload_rules fix: 1 failed, 365 passed
  (`FAILED .../test_reload_rules.py::test_a_foreman_is_given_the_command_that_reads_the_project_rules`,
  `FileNotFoundError: ... 'effort: medium'`)
- after it: 366 passed; release-notes check ok.
- `pytest test_brief_bytes.py -k foreman`: 2 passed (at 7_300; at 7_200 it failed with 7231).
