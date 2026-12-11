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

## Rebase onto 12fa1adb (CR-599 merged, #681)

Head before 8809b0677f5eef8beee7aa74fefa1506272c8503 (pushed), head after
c09fbf1fa6d6c79b376f358b43f037a11214cc54 (not pushed). Commits: 36e965cb -> 440f0c23,
8809b067 -> c09fbf1f.

### Hunks

- `CHANGELOG.md`, commit 1/2, top of `## Unreleased`: both lines added at the same place. Both kept,
  CR-593 above CR-599.
- `CHANGELOG.md`, commit 2/2: the commit adds ", PR #680" to the CR-593 line, next to the CR-599 line.
  Kept the new CR-593 text and the CR-599 line below it.
- `requirements/tiers/log.md` (`merge=union`, no conflict reported): mis-merged again, the blank line
  between the CR-599 entry and `### CR-593` was lost. Restored in commit 1/2. Order under
  `## 2026-12-11`: CR-598, CR-599, CR-593, then CR-591; every line of the entries is there.

### Checks at c09fbf1f

- `just requirements-update` at c09fbf1f: no diff (0 indexes, 0 projections updated; its W2
  cross-link warnings are in PALETTE and REVIEW
  files this branch does not change).
- `just package`: exit 0, 263 files, "package secret scan: no finding", "package content check: 263
  entries checked, all on the allowlist". `.vscodeignore` excludes `docs/performance/**` and the
  allowlist has no pattern for it; the branch adds no shipped file.
- `just check-no-merge-commits`: passed (2 commits, no merge commit).
- `just requirements-ids-check` (not a step of `just check`): **FAILED**, one line:
  "SwRS-MDOKFSTUDIO-CORE-101 is also added by
  origin/chantier/batch-14/cr-593-keep-the-performance-report-and-tools-in (36e965cb)". That is this
  branch's own pushed head, replaced by the rebase; no other ref is reported. Expected to pass after
  the push with `--force-with-lease`; not run in that state.

### Fast gate

`just check` at c09fbf1f: exit 0, "check: passed" (all 15 steps), worktree clean after. Log:
`check-c09fbf1f.log`.
