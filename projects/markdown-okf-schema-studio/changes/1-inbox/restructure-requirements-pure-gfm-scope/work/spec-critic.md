# Spec critic (Fable), run 1, applied by the writer's next run

Behaviour items (answered by the owner, see 02-answers.md Q20-Q23): 1 (where ticking a checkbox goes), 2 (parents of the split SwRS-GFM-016), 3 (fenced code blocks: gfm or myst), 10 (body structure of a requirement).

Fixes with no choice, to apply in the specification:
- 2 (also): remove the dangling "open question 2" at the split rule and make the line on parents of a split agree with the owner's Q21; StRS-GFM-002 gains only the task-list rendering.
- 4: the GFM conformance note says "deviations known today, not a complete list until the GFM examples CR", adds the single-tilde case (SwRS-GFM-008 S2 keeps a single `~x~` pair literal, GFM 0.29 strikes one or two tildes) and Evidence 6 lists each `gfm` requirement's deviation.
- 5: SwRS-GFM-009: name S9 among the scenarios whose rows are divided (its row covers any alert type, a bold marker or a titled alert); the coder checks S7 to S11 for the legacy form.
- 6: Evidence 2 proves every id occurrence in the maintained files is rewritten under the mapping (base against head), or states which occurrences it cannot prove and who reads them (the reused tokens make an unrewritten citation a valid new id; docs/security-evidence.md alone holds 43 ids).
- 7: the script rewrites every id occurrence in all tracked files except the history files (CHANGELOG.md, docs/releases-notes/, past entries of requirements/tiers/log.md), not only the three marker verbs; section 9 adds CONTRIBUTING.md (lines 538, 618, 658, 768) and the comment at .github/workflows/ci.yml:802; 8 non-marker lines in src/ and 105 in test/ (comments, test titles, strings); `examples` holds no marker.
- 8: the examples to follow in the guideline are texts that follow the rules at this CR's merge (the split parts written here, or examples written in the guideline), not SwRS-TABLE-055, SwRS-PALETTE-280, StRS-MYST-012 (they break the 60-word, no-first-person, system-name rules until the rewrite CR).
- 9: `requirements.guidelines.md` says "retire with supersede/archive, never delete a file; never delete without okfreq retire": the constitution line, the log entry and the "Identifiers" section name the deletion of the ~672 retired files as part of the same one-time exception.
