# For the Foreman
## Product fixes (7)
- EDIT-024: move shortcut in a table cell editor reached VS Code; consumed.
- EDIT-027: unanswered block move left its insert bar marked pending; cleared.
- EDIT-038: keyboard navigation entered an included block inside a container; passes over it.
- EDIT-047: GitHub alert in a lone-CR document did not render.
- EDIT-049: blank lines in a code or math directive showed as blank-line blocks (line marker placement adjusted with it).
- EDIT-113: rich paste lost blank lines inside code blocks.
- EDIT-129: Inline code beside a lone backtick wrote a broken run; now no edit.
## Rows corrected
One line each in requirements/tiers/log.md, 2026-12-28: EDIT-009, 014, 015, 031, 034, 049, 067, 071, 072, 073, 084, 094, 096, 104, 110, 113, 116, 118, 121, 129, 137.
## Needs one more round
- CHANGELOG.md has no line for the 7 fixes (release-process step 2).
- Optional in the same round: two assertions in test/page/runtimeRawCopy.test.ts (current side, no HTML) cannot fail.
## Questions (behaviour, left as is)
- EDIT-094: a sample inserted with the caret inside a paragraph splits it. Keep, or insert after the paragraph.
- EDIT-134: 10 px above a rule, left edge of the column, the click deletes the block above. Keep, or narrow the button.
- EDIT-137: unreachable branch in openFigureEditor. Keep, or remove.
## Found on main, not from this CR (CR-719 area)
- src/page/features/rawCopy.ts:38: copy inside the current side of a side-by-side card gives shown text, and a selection starting or ending there drops that block from the Markdown. Confirmed by the inspector on the fake page tree. Fix here or file apart.
## Edge case left
- In a tab with two code directives, the first ending blank, a marker on a line of the first can mark a line of the second.

Rounds 4 and 5: the CHANGELOG lines are in (8 fixes: the 8th, SwRS EDIT-055, a copy inside, from or into the current side of a side-by-side change card now holds the Markdown). Head 5d02648, verifier VERIFIED.
