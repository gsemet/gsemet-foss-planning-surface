# Lists for the pull request of CR-622 (part 3: editing)

Source: r1-A..D, scenario numbers re-checked on the head with `okfreq trace --json` and the SwRS files (a scenario "has no marker" when no `@tests_req` or `@accepts_req` names its fragment).

## Uncovered scenarios (no `@tests_req` marker)
Added by this change (no marker before, because the scenario is new):
- SwRS-EDIT-051 S7 (a block typed inside a quote or another container keeps its markers): tests exist, likely test/core/edits/blankRunContainerWrite.test.ts, test/core/mapping/blankRunContainer.test.ts, test/session/blankRunInContainerHost.test.ts.
- SwRS-EDIT-052 S5 (quote runs and the end of the text): tests exist (test/core/mapping/quoteBlankRuns.test.ts, blockRange.test.ts) without a marker.
Already without marker at the base, named in the part notes (numbers verified on the head): SwRS-EDIT-076 S1, S3, S4, S5 (S5 composition deduced from the code); 072 S4, S5, S8; 077 S7 (narrow pane); 080 S6; 083 S1, S3, S5 (S5 deduced from `insertCodeFence`); 090 S2, S4, S5; 102 S4; 105 S4, S6, S8, S9; 108 S1, S2, S6; 109 S4; 112 S2, S4, S5; 129 S2, S3, S8, S9. 211 scenarios of the scope have no marker at the head against 209 at the base; every scenario of the four new SwRS (134-137) has a marker.
Correction of a part note: 077 "scroll padding" is S6 in the notes but carries a marker; the open one is S7.

## Meaning corrected
- StRS-EDIT-002: the user need said "never offered editing in a preview that cannot change the file"; the Rationale and the code say a read-only file keeps its Edit button and the write is refused with a reason. Now the user need says that.
- StRS-EDIT-011: the description named three sets (strict Markdown, GFM, MyST); the body names four (Strict, GFM, MyST, Full). Now four.
- StRS-EDIT-012: description said "visible", the body "in reach": the body wins.
- StRS-EDIT-016: the user need omitted the URL paste and the file drop that the statement covers: added.
- SwRS-EDIT-004, 038, 039: scenario text cited retired ids (BLOCK-140, 156, 004, 014); replaced by EDIT-025, 027, 004, 005 (reference fix, no behaviour change).
- SwRS-EDIT-071: malformed scenario headings fixed. SwRS-EDIT-132: description and body now say the same (no number; the 750 ms is in the Verification notes).
- The four approved StRS needed no meaning correction (form only).

## Known issues
None added or removed. Kept: SwRS-EDIT-004 (CR 152), 018 (lone-CR frontmatter), 022 (CR-514, two issues), 032 (a content patch closes an open field editor and loses its typed text), and EDIT-056 (two limits moved from S2 to a Known issues section: a tight-list heading, a definition list with display math).

## Requirements in the wrong scope (left in place)
- SwRS-EDIT-019 S5 (first-block frame mark, margin of PREVIEW-018/019) and SwRS-EDIT-041 (card width layout): `preview`.
- The raw-copy group SwRS-EDIT-054 to 069 and StRS-EDIT-010 (copy of a selection as raw Markdown): `preview`.
- SwRS-EDIT-107, 108, 109, 110 (host-side label, citation, image requests): `workspace`.
- SwRS-EDIT-114 (pasted HTML never brings active content): `trust`. SwRS-EDIT-132 (page does not follow an editor scroll): `preview`. SwRS-EDIT-128 (slash menu reaches every syntax, coverage test against the writing skill): weak candidate for `delivery`.
- StRS-EDIT-011 keeps a second actor, "a maintainer", which the glossary reserves to `delivery`; the owner may prefer "a writer".

## Approved requirements changed (form only, same meaning)
StRS-EDIT-003, 006, 009 and 015: `approved_by` gaetan@xeberon.net, `approved_at` 2026-12-16T19:22:24+01:00; old and new title, description and user need are in r1-D.md ("Approved requirements changed"). Titles: EDIT-003, 006, 015 unchanged; EDIT-009 "Preview edits land exactly, in one undo step, keep line endings, or are refused with a reason" -> "A writer's preview edits land exactly or are refused with a reason". EDIT-006 statement went from two SHALL to one. The owner reviews each in the pull request.

## Splits (4 new SwRS)
EDIT-005 -> EDIT-134 (S10, S11); EDIT-031 -> EDIT-135 (S7, S8, S9, S11); EDIT-045 -> EDIT-136 (S3); EDIT-105 -> EDIT-137 (S1-S3). Details and markers in r1-E.md. A few stale `@tests_req` fragments of the originals (EDIT-005#S10, EDIT-045#S3) were retargeted to the scenario the test checks.

## Every SwRS read: split / one behaviour
Split: EDIT-005, 031, 045, 105.
One behaviour, with the reason in r1-A (001-045), r1-B (046-090), r1-C (091-133), checked again in r1-E ("Decisions"): 001-004, 006-030, 032-044, 046-104 (including the candidates 004, 015, 019, 024, 027, 068, 070, 072, 077, 079, 088 and 096, 104, 116, 129, 130), 106-133. The new SwRS 134-137 are one behaviour each.
