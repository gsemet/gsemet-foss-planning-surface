# The C# colouring entry states a time that is not true

PR #819 (CR-684) was merged at 98d52a9f before its round 5 was pushed. On `main`, the CHANGELOG
says the slowest 3,000-character C# line "takes under a second and a half". The CR-684 Verifier
disproved it: with a very long name in a non-Latin script such a line takes 4.1 to 7.2 s, as with
the published grammar.

The correction is written and approved by the CR-684 Inspector in local commit `e07a25de`, on
`chantier/batch-16/cr-684-colour-every-c-line-in-a-fraction-of-a-s` (never pushed): CHANGELOG.md,
requirements/tiers/log.md, SwRS-MDOKFSTUDIO-GFM-007 (known issue) and a comment of
src/core/render/highlight.ts. Text only, no behaviour change: apply that commit's diff on `main`.

Filed by the Chief of Staff (2026-12-26): a routine correction of a delivered CR.
