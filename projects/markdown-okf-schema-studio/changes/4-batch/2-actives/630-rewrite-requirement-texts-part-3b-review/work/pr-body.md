## Summary

The requirements of the scope `review` (comment threads, TODO notes, change bars, diffs, picture frames) are reworded under the requirements guidelines: a short third-person title, one statement with one SHALL and "Markdown OKF Studio" as its subject, a third-person user need, typed scenarios, and implementation details in the Verification notes. Four SwRS that carried two behaviours become two each. Nothing the extension or the review skill does changes.

## Deliverables

- All 8 StRS and 76 SwRS of `review` reworded. The wording check reports zero warnings in the scope; for the whole bundle it went from 269 to 145 warnings, and the other scopes' counts did not change.
- Four splits (the original keeps its id, the two parts `relates_to` each other both ways; ids are the current `review` ids):

  | Original | New SwRS | Scenarios that moved |
  | --- | --- | --- |
  | SwRS-REVIEW-007 | 077, 078 | 007#S5, S6 become 077#S1, S2; 007#S7, S8 become 078#S1, S2 |
  | SwRS-REVIEW-015 | 079 | 015#S3, S4, S6 become 079#S1, S2, S3 |
  | SwRS-REVIEW-053 | 080 | 053#S3, S4, S5 become 080#S1, S2, S3 |
  | SwRS-REVIEW-054 | 081 | one new scenario 081#S1 (the skill chooses a wait), cut from 054#S1 |

  The other SwRS read for a split (including 003, 005, 006, 009, 013, 017, 074) are one behaviour each: their extra clauses became scenarios or Verification notes.
- The performance "Rationale" of SwRS-REVIEW-051 (maximum times on a large document) is whole in its Verification notes; its scenarios S1 and S2 and their "at most <n> ms" figures are unchanged, and `perfKpi.test.ts` passes untouched.
- The skill, comment-command and watcher requirements (StRS-REVIEW-008, SwRS-REVIEW-052 to 054, 080, 081) take "Markdown OKF Studio" as subject, with the skill, command or watcher named in the rest of the sentence.
- `test/build/test_check_requirement_wording.py`: the four former imperative titles are checked as prepared texts, since the shipped bundle no longer holds them; the shipped bundle still expects StRS-EMBED-001.
- Four approved StRS (REVIEW-001, 002, 004, 005) are reworded with their meaning kept, and re-stamped as approved by the owner at the date of the change.

## Changes

- `requirements/tiers/strs/review/`, `requirements/tiers/swrs/review/` (five new SwRS: 077 to 081), generated indexes and Links, one dated entry in `requirements/tiers/log.md`.
- Marker lines, comments and test titles that cite a split id in `src/`, `test/` and `skills/review/`; one `@implements_req` is added for each of 079, 080 and 081, and `scripts/marker-baseline.json` is unchanged.
- No behaviour, setting, UI or test assertion changes.

## Impacts

No behaviour change and no visual change.

## Blast radius

Grade: **1**. Requirement texts and marker comments only; a plain `git revert` restores the previous state.

## Autonomous decisions

- The subject of the review-skill requirements is "Markdown OKF Studio" (the specification's proposal), a form-only change in StRS-REVIEW-008.
- Requirements that may belong to another scope stay where they are: SwRS-REVIEW-051 (preview performance, seems `preview`), 052 to 054 (watcher, comment command, review skill, could be `delivery`).

## Known gaps

- Texts were checked against the scenarios and spot-checked against the code, not code-verified one by one.
- **UNVERIFIED:** `just preflight` has not run on this head (static stage only on Windows); CI is the judge of the heavy stages.

<details>
<summary>Details</summary>

## Test plan

- [x] New or changed tests: the wording test is adjusted; no behaviour change
- [x] Requirements: SwRS updated or added, markers in code and tests, `just requirements-update`
- [x] Changelog: No user-facing change
- [x] Local gates at `6dea2b4`: `just check` passes (unit: 7253 pass, 0 fail, 15 todo); `just requirements-ids-check` passes; `just check-markers` passes; wording script: 0 warnings in the scope
- [x] Review: approved at `6dea2b4` (second pass)
- [ ] Verified at `<sha7>`
- [ ] CI green at `<sha7>`

</details>

## Internal references

CR-630, part 3b of the requirement-texts rewrite; its base is the editing part (CR-622).
