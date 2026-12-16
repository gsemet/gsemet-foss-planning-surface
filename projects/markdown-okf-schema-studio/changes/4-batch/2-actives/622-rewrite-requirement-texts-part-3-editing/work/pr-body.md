## Summary

Rewrites the requirement texts of the `editing` scope (19 StRS, 133 SwRS, and four new SwRS) under the requirements guidelines: a short third-person title, one statement with one SHALL and "Markdown OKF Studio" as its subject, a third-person user need, the cases of a behaviour as typed scenarios, and the implementation details (message names, setting keys, pixels, milliseconds) in the verification notes. Nothing the extension does changes: only requirement texts, and the marker, comment and test-title lines that follow four splits.

## Deliverables

- Wording check on the scope: 141 warnings at the base, 0 at the head (`description-length` 70, `title-length` 43, `one-shall` 20, `implementation-detail` 8, all gone). Whole bundle: 409 warnings at the base, 268 at the head; no other scope's count grows.
- Four SwRS that carried two behaviours are split, the original keeping its id:
  - SwRS-EDIT-005 (opening the editor) and new SwRS-EDIT-134 (the hit area of a horizontal rule);
  - SwRS-EDIT-031 (the host lock of an open block edit) and new SwRS-EDIT-135 (an outside change ends the edit);
  - SwRS-EDIT-045 (moving a list item) and new SwRS-EDIT-136 (the move handle beside each item);
  - SwRS-EDIT-105 (the Edit figure button) and new SwRS-EDIT-137 (the figure form).
  Each pair `relates_to` each other; markers, Main paths and Related requirements follow the moved scenarios. `scripts/marker-baseline.json` does not grow.
- The owner decision of SwRS-EDIT-011 (a window blur commits and closes the open editor, by design) moves from its Rationale section to the Rationale and constraints of StRS-EDIT-004. SwRS no longer carry a Rationale section.
- Every SwRS has its Verification notes filled from the tests it cites and placed before Known issues and Related requirements; every scenario has a kind.
- One dated entry in `requirements/tiers/log.md`.

### Approved requirements changed (owner review requested before the merge)

Form only, same meaning: StRS-EDIT-003, 006, 009 and 015. `approved_by` and `approved_at` are set at this change. Titles of 003, 006 and 015 are unchanged; StRS-EDIT-006 went from two SHALL to one; StRS-EDIT-009 is retitled "A writer's preview edits land exactly or are refused with a reason". The old and new title, description and user need of each are listed in the review comment.

### Lists

- **Uncovered scenarios** (no `@tests_req` marker; no test written, by design): SwRS-EDIT-051 S7 and SwRS-EDIT-052 S5 (new scenarios whose tests exist without a marker); already without marker at the base: 076 S1, S3, S4, S5; 072 S4, S5, S8; 077 S7; 080 S6; 083 S1, S3, S5; 090 S2, S4, S5; 102 S4; 105 S4, S6, S8, S9; 108 S1, S2, S6; 109 S4; 112 S2, S4, S5; 129 S2, S3, S8, S9. All scenarios of the four new SwRS carry a marker.
- **Meaning corrected** (text found wrong against the code): StRS-EDIT-002 (a read-only file keeps its Edit button and the write is refused with a reason), StRS-EDIT-011 (four sets, not three), StRS-EDIT-012 ("in reach", not "visible"), StRS-EDIT-016 (URL paste and file drop added to the user need), reference fixes to retired ids in SwRS-EDIT-004, 038, 039, scenario headings of SwRS-EDIT-071, SwRS-EDIT-132 (description and body agree). No approved StRS had a meaning correction.
- **Known issues**: none added; kept SwRS-EDIT-004, 018, 022, 032 and, as a Known issues section, two limits of SwRS-EDIT-056.
- **Requirements in the wrong scope** (left in place): SwRS-EDIT-019 S5, 041 and the raw-copy group SwRS-EDIT-054..069 with StRS-EDIT-010 (`preview`); SwRS-EDIT-107..110 (`workspace`); SwRS-EDIT-114 (`trust`); SwRS-EDIT-132 (`preview`); SwRS-EDIT-128 (weakly `delivery`). StRS-EDIT-011 keeps "a maintainer" as a second actor, which the glossary reserves to `delivery`.
- **Every SwRS read for a split**: split: 005, 031, 045, 105. One behaviour, clauses made scenarios: all the others, including the candidates 004, 015, 019, 024, 027, 068, 070, 072, 077, 079, 088, 096, 104, 116, 129, 130.

## Blast radius

Grade: 1. Requirement texts only; the source and test files change by marker, comment or test-title lines. A plain `git revert` restores the previous texts.

## Autonomous decisions

- Splits decided by the rule "two observable behaviours make two SwRS; refusals, boundaries and failures stay scenarios": four splits, the rest one behaviour.
- A few stale `@tests_req` fragments of the originals (EDIT-005#S10, EDIT-045#S3) pointed at a scenario the test does not check; each test was read and the fragment retargeted to the scenario it checks.
- The `title-imperative` warnings on other scopes are untouched.

## Known gaps

- The wrong-scope requirements above stay in `editing`; moving them is a later decision.
- The scenarios listed as uncovered have no marker; no test is added here.

<details>
<summary>Details</summary>

## Changes

- `requirements/tiers/strs/editing/`, `requirements/tiers/swrs/editing/`: all texts; new SwRS-EDIT-134..137.
- Generated fields, Links blocks and indexes of the bundle (`just requirements-update`); Main paths, `depends_on`, `relates_to` and Related requirements of other scopes that cite a split id.
- Marker, comment and test-title lines in `src/` and `test/` (27 files, 53 insertions, 51 deletions).
- `requirements/tiers/log.md`: the dated entry.
- The wording script and its test are untouched: no `editing` requirement was pinned by the test.

## Human decisions

The approved StRS are reworded in form only, meaning kept, as agreed with the owner; their stamps are set at this change.

## Impacts

Readers of the requirements find shorter, uniform texts; no behaviour changes.

## Test plan

- [ ] No behaviour change
- [ ] Local gates at `<sha7>`: <!-- filled before posting -->
- [ ] Evidence: <!-- filled before posting -->
- [ ] Review: approved at `<sha7>`
- [ ] Verified at `<sha7>`

</details>
