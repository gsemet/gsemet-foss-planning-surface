# CR-548 conflicts: rebase of 0cfc3968 onto c04d0681 (CR-541's head)

Result: cf72b793, same patch otherwise (61 files, +1034 -133, as 0cfc3968). One conflicted file, `docs/web-board.md`; every other file applied cleanly.

## docs/web-board.md, hunk 1 (PRs section, "The signal" bullet)

- Base (CR-541): `config@1` written "for each key whose effective value a save changes (a role's agent, model or escalation, `specifying.parallel`, `batch.slots`)", then "for the slots `status` prints ...".
- CR-548: same sentence limited to the limits, adding `context.autocompact`, `context.maximum` and the context limit's `status` line.
- Choice: kept the base's sentence (role keys included, "for the slots") and added the two context keys to its list and CR-548's context-limit `status` line (`config changed on the board: context.maximum <old> -> <new>; applies from each Driver's next take; tell the user, act on nothing`) before "and the watcher wakes on it".

## docs/web-board.md, hunk 2 (Configuration section)

- Base: the page now has three tabs (Models, Timing, Limits), with a Models paragraph, a Timing paragraph and "The **Limits** tab holds the two numbers of a project: ...".
- CR-548: rewrote the old "A second tab, **Limits**, holds the numbers ..." paragraph with the two context settings, their help text, the warnings and the "applies from each Driver's next `take`" sentence.
- Choice: kept the base's tabs line, Models and Timing paragraphs as they are; the Limits paragraph is CR-548's text, opened as "The **Limits** tab holds the numbers of a project" (the base's opening, "two" dropped since there are now four) and with the base's pointer "in the signal (the PRs section above)" instead of CR-548's "in the signal below".

## Fast gate

`just check` in C:\Users\gaeta\Projets\chantier.worktrees\batch-33-CR-548 at cf72b793: pass (3228 passed, 39 skipped; release-notes check ok). Log: work/scratch/cr-check.log.
