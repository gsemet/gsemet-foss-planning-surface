# Answers (owner, 2026-12-21)

The owner approved, in one answer ("Oui à tout"), the seven recommendations of the PR #747 report as put by the Chief of Staff, and
asked to run the CR tonight:

1. DELIV-001 S1: a "Known issue" in the SwRS. The okf-schema 0.20.1 request (line numbers and a highlighted marker line in code
   excerpts) is outside this CR; the Chief of Staff passes it on later, on the owner's word.
2. DELIV-001 S3 and DELIV-011 S2: reworded to "the build stops with the message … (exit 1)" ("The requirements chunks are
   missing…" / "this file is not an okfreq report manifest"). The clause "an unreadable marker file is left out" is checked: kept if
   true, removed if not.
3. DELIV-014 S3: accepted; the scenario's test marker goes on a test of the okfreq chunks step; Verification notes updated.
4. DELIV-036 S2: reworded: the "waived" badge exists only in the coverage mode `linked-swrs-and-acceptance-paths` (the project uses
   `linked-swrs-and-validation-test`); the variant without a trace file is tested.
5. DELIV-008 S4: reworded to "rounded to the pixel"; the S4 test marker comes back with the 85 % check and the 0.5 px tolerance; a
   test covers "no text overlaps" again.
6. The nine lost test markers (DELIV-001 S4, S6, S7, DELIV-008 S2, S3, DELIV-009 S3, S4, DELIV-010 S1, DELIV-014 S2): a test is
   restored for each where possible, otherwise the SwRS declares the gap.
7. The Verification notes of the eleven delivery SwRS that still name deleted viewer tests are updated in this CR.

One pull request, in the Studio repository.

## Chief of Staff decisions (2026-12-21)

These follow the owner's "yes to all" and the constitution: a requirement describes what the site does today.

- Q8: DELIV-001 S1's THEN describes today's output (plain code blocks). A Known issue next to it names the target, line numbers and a highlighted marker line, which depends on okf-schema 0.20.1.
- Q9: DELIV-036 S2's "without a trace file" becomes "a use case whose paths no marker names", if the badge behaviour holds for that case. Otherwise the clause is dropped. DELIV-001 S6 is reworded to today's behaviour if a test can show it; otherwise it is declared a gap. The PR body lists each of these as a wording change in the contract, with no product change.
- Q10: all thirteen delivery SwRS whose Verification notes name deleted test files are updated.
- Q11: DELIV-001's Normative behaviour and `description:` are reworded, so that they agree with the reworded S3.
- Q12: DELIV-001 S5, DELIV-009 S5 and DELIV-036 S1 still refer to `requirements-trace.json`. They get the same rewording as DELIV-036 S2 in this CR.

## After the spec-critic (Chief of Staff, 2026-12-21)

- Q13 (replaces the "declare the gap" branch of Q9 for DELIV-001 S6): if no test can show a reworded S6, S6 is removed. The PR body lists the removal as a change to the contract's wording.
- Q14 (refines Q8): the Known issue of DELIV-001 S1 names the gap: the okfreq chunks give no line numbers and no highlighted marker line. It names no okf-schema version. The request to okf-schema stays outside this CR, and the Chief of Staff passes it on, on the owner's word.
- Q15: this CR lands after CR-657, which edits `test/site/siteLayout.browser.test.ts` and `docs/how-we-test.md` too.

## Q16 (owner, 2026-12-22, during the batch): the restored overlap test fails

The restored DELIV-008 S4 overlap test fails on Linux CI (PR #774, head 3df3e5e, viewer-graph job): 4 labels overlap a
state circle (EDIT-015, PREVIEW-005, TABLE-001, TABLE-005) and 14 texts run past the map on 12 pages; on Windows,
1 overlap (EDIT-015, 1.2 px).

Owner's answer: "Overlap test out, Known issue". CR-660 ships without the restored overlap test. Everything else stays,
the 85 % width check included. The overlap clause of DELIV-008 S4 gets a Known issue that names the gap (no
okf-schema version) and lists no test for that clause. The 18 cases go into the okfreq/okf-schema request the Chief of
Staff prepares for the owner, outside this CR. The test comes back once okfreq is fixed.
