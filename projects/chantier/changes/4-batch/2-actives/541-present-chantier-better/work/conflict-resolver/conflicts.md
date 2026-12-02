# CR-541 conflicts: rebase onto chantier/batch-33/cr-547-wake-the-steering-session-when-a-batch-p

Rebase: `git rebase --onto <cr-547 branch> 0c1d4ee8`, the CR's one commit a95bab6c, now 56705d56
on d67855b8. Tree clean after `rebase --continue`. Line endings: the index holds LF for all three
files on both sides (the worktree's CRLF is `core.autocrlf=true`'s checkout); no BOM before or after.

## README.md

1. Base (HEAD) kept the old "## The CR board" section before "## Install", with CR-543's edit
   (the pane opens with `/chantier-board` only, "or by loading the Chief of Staff" removed); the CR
   deleted that section, its content moved to the new "## Seeing it from outside".
   Choice: the CR's deletion (one section saying it, not two), and CR-543's intent carried into the
   new section: its pane bullet "`/chantier-board` (loading the Chief of Staff opens it too)" became
   "`/chantier-board`." (rewrapped). The CR's overview, its fixed Grill sentence and the base's
   `/chantier:configure` entry and table row and "five skills" (merged without conflict) all stay.

## docs/web-board.md

2. Configuration paragraph: base (CR-540) appended "The page does not show or edit a host's
   `fallback` list yet ([your agents and models](agents-and-models.md#fallbacks)); a save keeps it
   in the file and judges it with the rest." to the old one-tab paragraph; the CR replaced that
   paragraph with "The page has three tabs: Models, Timing, Limits" and moved the rows to an
   "On **Models**" paragraph (T3 Code, escalation model).
   Choice: the CR's three-tab text and Models paragraph, with the base's fallback sentence appended
   to the end of the Models paragraph (the anchor `## Fallbacks` exists in agents-and-models.md).

## skills/chantier/scripts/cli/tests/test_plugin_files.py

3. Base renamed the skills test to `test_five_skills_the_router_and_four_thin_ones_listed_by_copilot`
   with `configure` in its names; the CR added `DOC_PAGES` and friends and
   `test_doc_pages_name_only_registered_commands_and_shipped_skills` just before the old
   four-skills test.
   Choice: the CR's constants and new test, then the base's five-skills test (the CR's
   four-skills header dropped). The CR's imports (argparse, chantier.cli) merged without conflict.

## Fast gate

From `skills/chantier/scripts/cli` in the worktree, at 56705d56:

- `uv run --no-sync pytest -q tests/test_plugin_files.py`: 81 passed in 3.76s
- `uvx ruff@0.17.5 format --check tests/test_plugin_files.py`: 1 file already formatted
- `uvx ruff@0.17.5 check tests/test_plugin_files.py`: All checks passed!
