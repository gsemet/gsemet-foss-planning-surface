# CR-599 conflicts

Base e6191726 (CR-598 merged); old head b12d39d8, old base 170f3d3d. Head before this fix 16d38c1b,
after it ca8456cad79ac026a52d540903e61726cf1cc516. Not pushed.

## Hunks

- `requirements/tiers/log.md`, under `## 2026-12-11` (the `union` merge driver, no stop): both
  entries were whole, but the blank line between CR-598's last bullet and `### CR-599` was lost.
  Choice: keep both entries in the union's order and restore the blank line. Done by an `edit` stop
  on the commit that adds the entry (8dfe885d, now 73839589) and `git rebase --continue`; commit
  messages unchanged. The whole difference from 16d38c1b is that one blank line.

## Other silent merge defects

- `log.md` is the only file both sides changed since 170f3d3d. `range-diff` shows the four other
  commits identical, and CR-598 added, removed or renamed no file.

## Commit messages (not changed)

- The brief asked for a `Co-Authored-By` trailer; the project's git-commit-message guideline forbids
  it and ranks above a briefing. No new message was written: the amended commit keeps its
  `Assisted-by:` trailer.
- The tip commit (ca8456ca, was 16d38c1b) already carries `Co-Authored-By` and no `Assisted-by`,
  against that guideline. Left as it was.

## Fast gate

`just check` at ca8456ca: passed, exit 0, no failing line, tree clean after (log: `just-check.log`).
