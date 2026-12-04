# CR-576 rebase onto CR-577 (1e2d4754)

Commit 70095db3 became 54dd7ab8. Rebase finished, worktree clean, nothing pushed.

## Conflicted hunk

`skills/chantier/references/foreman.md`, "Starting Drivers": kept CR-577's `gate <cr> --first --epoch <n>` and CR-576's "agent, model and effort". No BOM before or after.

## Auto-merged files checked, both intents present

- `AGENTS.md`: CR-577's `help` paragraph (several topics, `--batch` ignored) and CR-576's Griller "(and its effort, when one is set)".
- `stack-driver.md`: CR-577's `next stack --lease <n>` and shorter rare-cases line; CR-576's effort on the worker-start line.
- `commands/brief.py`: CR-577's `closing(role.name)`; CR-576's `team_lines(d)` (two calls).
- `commands/facts.py`: CR-577's `_archive_rule` in `cr_facts`; CR-576's `team_lines(d)` in `unit_facts`.
- 400-line cap: no changed `.py` file is above 400 (`playbook/edit.py` is at 400, `commands/brief.py` at 399).

## Fast gate

`just check` (run after the rebase, at 54dd7ab8): FAILED in `test`, 3 failed, 3793 passed, 39 skipped; lint passed before it. `release-notes` was then not reached; `just release-notes` run alone: ok.

- `test_help_topics.py::test_every_topic_stays_within_its_figure` (printed bytes / figure):
  cr-workers 3313/3242, retro 4597/4589, retro-critic 2611/2603, grill-specify 1939/1931,
  grill-critic-steps 1666/1658, config 3281/3171, retro-route 2506/2498, demo 1472/1464
- `test_brief_bytes.py` stack-driver: 7865 > 7800 (65 over)
- `test_brief_bytes.py` chief-of-staff: 9539 > 9500 (39 over)

foreman and cr-driver briefs are within their figures.

## Cause and what is left

Not a textual conflict: CR-577 added the topic figures and lowered the brief figures after CR-576 was written; CR-576 adds effort text to those pages. Nothing was changed for it here (the resolver does not commit).
Left to the Driver: either trim CR-576's added text, or raise the figures in this PR (the topic test's own message says "set it in this PR"; for the briefs, with a docstring sentence as earlier CRs did).
