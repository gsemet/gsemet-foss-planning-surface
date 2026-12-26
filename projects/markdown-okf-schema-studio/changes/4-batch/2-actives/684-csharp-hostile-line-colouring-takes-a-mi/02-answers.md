# Answers

Short name: `csharp-line`

The owner (2026-12-25, Chief of Staff session): do this item in this batch.

- csharp-line-Q1, if the C# colouring rule cannot be fixed cleanly: lines that have the hostile shape
  stay plain text; the other lines keep their colours.

Routine points (Chief of Staff): no time-dependent cut (CR-678 removed it; colours never depend on the
load of the machine). A clean fix of the rule comes first, the plain-text fallback second. Measures of
the hostile line before and after. Ordinary C# keeps its colours.

Destination: running batch batch-16.

## Round 5 (2026-12-26)

Decided by the Chief of Staff (extra rounds and routine gaps are its call, on the owner's standing word): long non-Latin identifiers are outside evidence C2. A 3,000-character line with such a name takes 4.1 to 7.2 s, the same as with the published grammar, so it is not a regression. Round 5 corrects the CHANGELOG figure and the highlight.ts comment to say only what was measured, and names this limit in the pull request. No further speed work in this change.
