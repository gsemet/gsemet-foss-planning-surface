## Summary

The approved requirement StRS-MDOKFSTUDIO-GFM-003 still said that "a single tilde pair and tildes in
code stay literal". That is no longer true: `~x~` strikes, and a single tilde between two letters or
digits (`5~10`) stays text. SwRS-MDOKFSTUDIO-GFM-014 already says so; this change brings the user
requirement in line with it.

## Deliverables

One option line of Path S1, step 2, of StRS-MDOKFSTUDIO-GFM-003, plus its approval stamp and a log
entry. No SwRS, code or test changes.

| | Option SwRS-MDOKFSTUDIO-GFM-014 (boundary) |
| --- | --- |
| Before | a single tilde pair and tildes in code stay literal |
| After | three or more tildes, a single tilde between letters or digits, and tildes in code stay literal |

`approved_at` of the requirement is now `2026-12-18T15:11:00+01:00`, and `verified.at` is regenerated
from it by `just requirements-update`. The log of `requirements/tiers/log.md` has a new entry under
2026-12-18.

## Approved requirements changed

- StRS-MDOKFSTUDIO-GFM-003 (`approved`, owner: the maintainer). The owner agreed on 2026-12-18 before
  the change started; the agreement is recorded in the entry of `requirements/tiers/log.md`. Old line: "a single
  tilde pair and tildes in code stay literal"; new line: "three or more tildes, a single tilde
  between letters or digits, and tildes in code stay literal". The owner opened this pull request,
  so GitHub cannot list them as a requested reviewer; their review is the one that counts.

## Blast radius

Grade: **1**. Two requirement files change, with no effect on code or tests; a plain `git revert`
restores the previous wording.

## Autonomous decisions

- `approved_at` is the time of the edit (`15:11+01:00`), as the project guideline "Approved
  requirements" asks.

## Known gaps

- A real e-mail address whose part after the `@` starts with a digit (`ana@163.com`) is no longer
  linked, by the rule of SwRS-MDOKFSTUDIO-GFM-013 that keeps version numbers such as `react@19.0.0-rc`
  as text. It is named in the log entry and not fixed here.
- `just preflight` did not finish in one piece on the author's Windows machine: its unit step fails on four site tests that need a built web host after the clean. The same tests pass once the host is built (7760 pass, 0 fail), the other check steps passed, and CI's static, security and embed jobs are green at the head.

## Test plan

- [x] New or changed tests (they fail on the previous code): none, requirements only
- [x] Requirements: No behaviour change
- [x] Changelog: No user-facing change
- [x] Local gates: `just requirements-update` (a second run leaves no diff) and `just requirements-lint` passed at 096f32b; unit tests 7760 pass, 0 fail at 096f32b
- [x] Review at 096f32b (carried from 64e322e)
- [x] CI green at 096f32b
