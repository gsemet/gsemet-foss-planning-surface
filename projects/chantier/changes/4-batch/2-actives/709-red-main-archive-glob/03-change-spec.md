# Fix the time-dependent test that turns main red

## Goal

`main` is red because of a test that depends on the time of day. Repair that test so that `main`, and the PRs of CR-706, CR-707 and CR-708, cannot go red on it again. It stands before release 0.21.0. One round, test code only.

## Cause (confirmed)

The test is `test_close_refuses_a_claude_batch_it_cannot_price_and_unpriced_closes_it_unknown` in `skills/chantier/scripts/cli/tests/test_open_empty_batch.py`.

- Line 268 finds the archived folders of CR-101 and CR-102 with `next((changes(repo) / "5-archives").glob(f"*{n}-*"))`.
- `archive_name` (`src/chantier/lifecycle/stages.py`, under the same CLI folder) names an archive `<yymmdd>-<hhmm>-<number>-<slug>`. The test's CRs have no recorded merge time, so the time is the one of the close (`clock.stamp()`, UTC).
- At 11:02 UTC, CR-101's folder is `261231-1102-101-held`. `*102-*` matches it as well as CR-102's folder, and `next` may take the wrong one. The assertion at line 274 then reads CR-101's page.
- Seen in the CI run https://github.com/gsemet/chantier/actions/runs/52952270733, job `just check (ubuntu-latest)`, on dfb40f9f: both cases fail at line 274, and the text shown is `# CR-101 Held`.
- Reproduced on Windows at dfb40f9f with chantier's clock pinned: at 11:02 both cases fail at line 274; at 11:01 and 11:03 both pass.
- The window is each time ending in `102` (01:02, 11:02, 21:02 UTC). Times ending in `101` have the same ambiguity for `*101-*`; there the result depends on the order in which the file system lists the folders, so a pass at 11:01 on Windows proves nothing for Linux.

The product code is not at fault.

## What changes

One file: `skills/chantier/scripts/cli/tests/test_open_empty_batch.py`, in the test named above.

1. **The lookup.** Each CR's archive is found by its number as a whole part of the name, `*-{n}-*`, the form `test_demo_driver.py` line 249 already uses. The four-digit time cannot match `-101-` or `-102-`. The lookup requires exactly one match per number (unpacking, as in `test_demo_driver.py`) instead of the first one, so an ambiguous pattern fails at the lookup, whatever the listing order.
2. **The clock.** The test pins chantier's clock to `2026-12-31T11:02:00Z`, before `open_batch`, with the form the other tests use: `monkeypatch.setattr(clock, "_fixed", [])`, then `clock.fix(...)` (`chantier.core.clock`). The failing time is then tested on every run, with no new test and no added run time. A short comment says why this time.

Every existing assertion of the test stays as it is.

## The other lookups of this kind

Searched at dfb40f9f: the CLI's tests, `scenario/run_scenario.py` and `evals/kit/`. No other lookup has the defect, so no other file changes:

- `test_demo_driver.py:249` and `run_scenario.py:13232` use `*-<number>-*`; `run_scenario.py:6785` uses `<yymmdd>-*-10[1245]-*`; `evals/kit/audit.py:1400` uses `??????-????-<number>-*`: the number is a whole part.
- `test_no_pr.py:133` and `:207`, `test_study.py:386`, `run_scenario.py:6782`, `:13494`, `:13513`, `:14102` and `:14134` match on the item's name or slug at the end of the folder's name.
- `test_brief_step.py:139` uses `*101*`, but in `4-batch/2-actives`, where a folder's name is `<number>-<slug>` with no time.

The Coder repeats the search at the branch's base, since CRs may have landed since. A lookup found with the same defect is fixed the same way.

## Out of scope

- Any product code, the archive's name included.
- Other tests' lookups that are not ambiguous, a shared helper for them, and other kinds of time dependence.

## Evidence

- **C1**: with the clock pinned at 11:02 in the test and the old pattern `*{n}-*` with `next` still in place, both cases fail. This is run before the lookup is changed and its output is kept.
- **C2**: with the new lookup, both cases pass with the clock pinned at `2026-12-31T11:02:00Z`, as committed.
- **C3**: both cases also pass with the pinned time changed, for the check only, to `2026-12-31T11:01:00Z` and to an ordinary time such as `2026-12-31T15:30:00Z`.
- **C4**: the diff touches no product file, and removes or loosens no assertion of the test.
- **C5**: the repeated search for archive lookups by number is reported: the command, and each hit with why it is safe or how it was fixed.
- **C6**: `just check-changed <base>` passes locally, and the PR's `just check` jobs on Linux and Windows are green at its head.

## Questions for the Chief of Staff

1. Does this PR owe the local Windows `scenario` gate? `AGENTS.md` asks it for a change to the CLI, the cards or the scenario, and exempts only docs and the eval kit; a change to a CLI test alone is not named. The scenario does not run this test. This does not hold up the coding.
