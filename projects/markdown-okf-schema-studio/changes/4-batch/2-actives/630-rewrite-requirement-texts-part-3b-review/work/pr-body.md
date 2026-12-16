## Summary

The requirements of the scope `review` (comment threads, TODO notes, change bars, diffs, picture frames) are reworded under the requirements guidelines: a short third-person title, one statement with one SHALL and "Markdown OKF Studio" as its subject, a third-person user need, typed scenarios, and implementation details in the Verification notes. Four SwRS that carried two behaviours become two each. Nothing the extension or the review skill does changes.

## Deliverables

- All 8 StRS and 76 SwRS of `review` reworded; the wording check reports zero warnings in the scope.
- Splits (original keeps its id; `relates_to` both ways): SwRS-REVIEW-007 into 007 and 077 and 078; 015 into 015 and 079; 053 into 053 and 080; 054 into 054 and 081. Markers follow the moved scenarios.
- The performance "Rationale" of the old SwRS 231 (now SwRS-REVIEW-051) is in its Verification notes.
- The wording test expects the four former imperative titles through prepared texts instead of the shipped bundle.

## Changes

- `requirements/tiers/strs/review/`, `requirements/tiers/swrs/review/`, generated indexes and Links, `requirements/tiers/log.md`.
- Marker lines, comments and test titles that cite a split id (source, tests, `skills/review/`).
- `test/build/test_check_requirement_wording.py`: the imperative-title case moves to prepared texts.

## Impacts

No behaviour change and no visual change.

## Blast radius

Grade: **1**. Texts and markers only; a plain `git revert` restores the previous state.

## Test plan

- [ ] New or changed tests: wording test adjusted; no behaviour change
- [x] Requirements: SwRS updated, markers moved with the code, `just requirements-update`
- [x] Changelog: No user-facing change
- [ ] Local gates:
- [ ] Review
- [ ] CI green

## Known gaps

- **UNVERIFIED:** marker trace equality between the base and the head.

<details>
<summary>Internal references</summary>

CR-630, part 3b of the requirement-texts rewrite.

</details>
