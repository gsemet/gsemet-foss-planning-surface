ci: stop requirements log conflicts and catch id collisions early
## Summary

Changes that run in parallel each add an entry to the requirements log, so every rebase of one change on another stopped on a conflict in `requirements/tiers/log.md`. Two branches also created the same requirement id, and the collision showed only at the rebase, after which one requirement had to be renumbered through 16 files. This change removes the log conflict and finds an id collision before any rebase.

## Deliverables

A rebase of two branches that each add a log entry no longer stops; `just requirements-update` then puts the log back in shape:

```text
git rebase            -> no conflict in requirements/tiers/log.md   (merge=union)
just requirements-update -> repeated dates merged, dates newest first, blank lines restored
just requirements-lint   -> scripts/requirements_log.py --check, then okfreq lint --check
```

A new check, run by `just ci-static` right after the merge-commit check, compares the requirement ids the branch adds with those added by `origin/main` and every `origin/chantier/*` branch:

```text
check-requirement-ids: SwRS-MDOKFSTUDIO-DIAG-138 is also added by origin/chantier/b/y (abc1234); renumber one side with okfreq new and follow its markers
check-requirement-ids: FAILED
```

## Changes

- `.gitattributes`: `requirements/tiers/log.md merge=union`, so a rebase takes both sides' added lines without a conflict (limits under Known gaps).
- `scripts/requirements_log.py`: merges repeated `## YYYY-MM-DD` sections, orders them newest first, restores one blank line before each `##` and `###` heading; `--check` writes nothing and names the first line it would change. A log with Windows line endings (as `okfreq retire` leaves it) is handled and keeps them.
- `justfile`: `requirements-update` runs the normaliser first; `requirements-lint` runs it with `--check`; new target `requirements-ids-check`, run by `ci-static` after `check-no-merge-commits` (not by `just check`); `release-tests` lists the two new test files.
- `scripts/check_requirement_ids.py`: Git only, reads local refs (as fresh as the last `git fetch`); skips refs already in the branch's history and commits copied from it.
- `test/build/test_requirements_log.py`, `test/build/test_check_requirement_ids.py`: scratch repositories, a real `git rebase`, the repository's own `.gitattributes` and log.
- Guidelines: "Log headings" of the requirements project guidelines, the stacked-PR guideline and `AGENTS.md` say how it works.
- `docs/how-we-test.md` names the log check among the commands of `just requirements-lint`; `test/build/test_check_runner.py` stubs `requirements-ids-check` in its scratch project and asserts it runs right after the merge-commit check.
- First run of the normaliser on the shipped log: one change, a missing blank line before `### Restricted Mode shows images` in `requirements/tiers/log.md`.

## Impacts

No visual change: only development tooling and guidelines change, nothing in the extension. Developers: a rebase no longer conflicts on the log, and an id collision fails `just ci-static` before the rebase.

## Blast radius

Grade: 1. Development tooling only: one attribute line, two scripts, justfile targets and guidelines; a plain `git revert` restores the previous behaviour.

Known gaps:

- A line both branches edited keeps both versions after the rebase (union) and is fixed by hand; the guideline says so.
- A branch stacked on an earlier version of this one, whose copied commits were since changed, is not recognised as a copy and is reported as a collision; the fix is to restack the upper branch. The requirements guideline does not name this limit yet.
- GitHub's own merge need not honour `merge=union`; local rebases do.
- Union can also keep only one copy of identical lines that two entries add at the same place (for example the same last line), with no message: after a rebase, the new log entries are read against both branches.

## Autonomous decisions

- Mechanism: Git's `merge=union` on the log plus a normaliser; GitHub's own merge need not honour it.
- The collision check reads `origin/main` and every `origin/chantier/*` branch from local refs, and runs in `just ci-static`, not in `just check`.
- No requirement (SwRS) for these checks: they guard the development process, not a behaviour of the extension.
- A line edited on both branches is documented as a limit, not detected.
- A stacked branch whose copied commits were since changed may be reported as a collision: accepted, rather than comparing file contents.

## Test plan

- [x] New or changed tests (they fail on the previous code): `test/build/test_requirements_log.py`, `test/build/test_check_requirement_ids.py`, and the `ci-static` step order in `test/build/test_check_runner.py`
- [x] Requirements: No behaviour change (these checks guard the development process; no SwRS)
- [x] Changelog: No user-facing change
- [x] Local gates (Windows, at cf6b9e6): `just preflight` (static and security stages; 596 release tests passed, 6008 unit tests passed, 8 skipped), `just requirements-ids-check` (passed, 0 ids added, 22 refs compared), `just requirements-update` (log unchanged)
- [x] Review at cf6b9e6
- [ ] CI green (the first run proves `requirements-ids-check` in the Linux and Windows static jobs)

🤖 Generated with [Claude Code](https://claude.com/claude-code)

