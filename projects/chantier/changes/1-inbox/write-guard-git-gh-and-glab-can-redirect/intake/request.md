# Write guard: git, gh and glab can redirect outside the write folders

## Origin

From the batch-11 retro of the markdown-okf-schema-studio project on this surface (batch of 2026-11-27 to 2026-12-01, `projects/markdown-okf-schema-studio/changes/4-batch/retro.md` and `events.jsonl`). Filed on the owner's word of 2026-12-01, given in that project's Chief of Staff thread: « Euh du transfert lui les cr quand même ». The owner will grill it with chantier's Chief of Staff. Not grilled.

Priority asked at filing: the highest of this series (point 8).

## What happened

- CR-523 of that batch: a Verifier wrote `/tmp/head.diff`, outside its write folders; the guard then refused its removal (`refused: a shell write to /tmp/head.diff is outside the folders this agent may write in`), so the file stayed (events, 2026-11-27T13:13:57Z).
- CR-522: a second Verifier created an empty file in the user's temp folder, outside its write folders, and removed it at once (events, 2026-11-27T15:14:30Z). Its cause is not known.

## Read in the code (2026-12-01, `b600ec4f`; not run)

- `hooks/register.tsx`, `judgeShell` (about line 822): a segment whose command is `git`, `gh` or `glab` is skipped before its written paths are read, redirections included. So `git diff > /tmp/head.diff` passes while `rm /tmp/head.diff` is refused. The exact command the Verifier ran was not seen.
- `hooks/register.test.tsx`, the test of the commands that pass by `git`, `gh` and the CLI, only redirects into allowed folders.
- A target holding a variable or `~` is not judged: the call passes with a note.

## Wanted

The guard refuses the outside write itself, a redirection of those commands included.

## Related, not merged

A kept point of the batch-31 retro in `2-backlog/P1/card-inventory-open-rows`: enforce write folders by the write guard and a CLI rail, not card lines.