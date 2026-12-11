# CR-593 conflict resolution

Base `origin/main` e6191726. Head before 78a16aefbd86451c216d8c09eb79de56770586cf (pushed), head
after 8809b0677f5eef8beee7aa74fefa1506272c8503 (not pushed).

## Hunks

Git reported no conflict. One automatic merge was wrong:

- `requirements/tiers/log.md` (`merge=union`), under `## 2026-12-11`: the blank line between the
  last line of the CR-598 entry and `### CR-593` was lost. Choice: keep both entries, CR-598 first,
  and restore the line (`just requirements-update`: "1 blank lines"). The two entries have all
  their lines.

It is the only file both sides changed since the old base 170f3d3d.

## How it entered the branch

`git rebase -i` onto the same base e6191726, stopped (`edit`) at 2e242bc9, repair staged,
`git rebase --continue`. Commits: 2e242bc9 -> 36e965cb, 78a16aef -> 8809b067. `git range-diff`:
only that blank line differs.

## Checks at 8809b067

- `just requirements-update`: exit 0, log unchanged, 0 files, 0 indexes updated, no diff.
- `just requirements-ids-check`: **FAILED**, one line: "SwRS-MDOKFSTUDIO-CORE-101 is also added by
  origin/chantier/batch-14/cr-593-keep-the-performance-report-and-tools-in (2e242bc9)". That ref is
  this branch's own pushed head, holding the commit the repair replaced. No other ref is reported.
  Expected to pass once the branch is pushed with `--force-with-lease` (the ref is then in HEAD's
  history and skipped); not run in that state. `ci-static`, so `just preflight`, runs this check:
  push before the long gate.

## Fast gate

`just check` at 8809b067: exit 0, "check: passed" (all steps, requirements-lint and release-tests
included), worktree clean after. Log: `check-8809b067.log`.
