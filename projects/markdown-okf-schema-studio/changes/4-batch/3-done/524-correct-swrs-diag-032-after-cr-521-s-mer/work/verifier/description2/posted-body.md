## Summary

The requirement that says when a failed PlantUML figure shows its source
(SwRS-MDOKFSTUDIO-DIAG-032, still proposed) does not match the page merged in #553 in two of its
statements: which characters before `@start` give the engine's error banner (four kinds of space and
the U+0000 character were described wrongly), and that a failed JSON, YAML or EBNF diagram reached
only through an include counts as drawn. This corrects the requirement documents; no code, test or
behaviour changes.

## Deliverables

What the requirement says, before and after. "Banner" is the error picture the PlantUML engine draws
for a source it cannot read; `error` is the state of a figure that failed.

| Case, before `@start` | Before | After |
| --- | --- | --- |
| Characters skipped to find the start line | U+0000 to U+0020 and no-break spaces | U+0001 to U+0020 and no-break spaces |
| U+2003, U+3000, U+FEFF or U+202F at the very start of the block | banner | trimmed off by the page: a valid diagram is drawn; JSON, YAML or EBNF that does not parse ends in `error`, source shown, under its own message |
| The same four characters under a comment | banner | banner |
| U+200B or U+0085, at the start of the block or under a comment | banner | banner |
| U+0000 typed in a fenced block | a start line is found | Markdown turns it into U+FFFD: banner |
| U+0000 in a `.puml` file | a start line is found | the page does not hold the character: JSON that does not parse ends in `error`, source shown, under its own message |

| Known issue on the diagram kind | Before | After |
| --- | --- | --- |
| A failed JSON, YAML or EBNF diagram reached only through an include | counts as drawn | statement removed |
| Start-line forms the row was checked against | "the start-line forms the verification lists" | "the start-line forms it names" |

## Changes

- `requirements/tiers/swrs/diagrams/SwRS-MDOKFSTUDIO-DIAG-032.md`: the scenario row on the start
  line is corrected, two scenario rows are added (the four trimmed characters; U+0000 in a `.puml`
  file), and the known issue on the diagram kind is shortened.
- `requirements/tiers/log.md`: a 2026-12-01 entry records the corrections; earlier entries are kept.

## Impacts

No visual change: requirement documents only; the extension behaves as before.

## Blast radius

- **1**: local and isolated; a plain `git revert` restores the previous behaviour.

Grade: 1. Two requirement documents; nothing that ships or runs changes.

## Test plan

- [ ] New or changed tests (they fail on the previous code): none, no behaviour change
- [x] Requirements: SwRS-MDOKFSTUDIO-DIAG-032 corrected, status unchanged (proposed); no marker moved
      or added. Its markers: source `src/page/modules/plantumlDiagram.ts` and
      `src/core/preview/styles/contentBlockStyles.markers.ts`; tests
      `test/page/modules/plantumlDiagram.test.ts`, `test/page/plantumlErrorPicture.test.ts`,
      `test/core/preview/diagReq.styles.requirements.test.ts` and
      `test/visual/scenarioDefinitions2.ts`. `just requirements-update` regenerated nothing at e9223d0
- [x] Changelog: no user-facing change
- [x] Local gates: `just preflight` at e9223d0 on Windows (static stage) passed: unit tests 5576
      passed, 0 failed, 8 skipped; Python tests 298 passed; requirements 1231, 0 errors.
      `okfreq validate --check-links --project-root .` and `okfreq update-coverage requirements --check`
      passed (0 errors, no file to change)
- [x] Review: independent review passed at e9223d0 (reviewed as the working tree on 011f0f5, then
      committed unchanged)
- [x] CI green: at e9223d0, `static`, `static-windows`, `visual`, `visual-2`, `viewer-graph`, `report`
      and `checks` passed; the real VS Code, performance, release and site jobs were skipped, as on
      any pull request

## Autonomous decisions

None

## Known gaps

- No automated test holds the cases of the two new scenario rows (U+2003, U+3000, U+FEFF or U+202F
  at the very start of a block; U+0000 in a `.puml` file). This change edits requirement documents
  only and adds no test.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

