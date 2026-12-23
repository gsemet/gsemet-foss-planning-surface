## Summary

The built-in PlantUML engine answers a source it cannot draw with a picture of its own error, and the Studio recognises that picture by the words it writes. A search for a more reliable signal in the engine's SVG found none, but the requirement did not say so, so the same search could be started again. One of its known issues also said that some failing diagrams count as drawn while the Studio reports them as failed.

## Deliverables

The requirement on the built-in engine's refusals (`SwRS-MDOKFSTUDIO-DIAG-008`), section "Known issues":

| Known issue | Change |
| --- | --- |
| The engine writes no mark in its SVG that tells an error picture from a drawn diagram (examined with `@plantuml/core` 1.2026.9) | added |
| The engine's picture of one source can differ from one draw to the next: 84 of 2842 renders (1.2026.9) | added |
| "A failed diagram counts as drawn when its source also writes its message": some of the forms that still end in the state error are now named | narrowed |

## Changes

- `requirements/tiers/swrs/diagrams/SwRS-MDOKFSTUDIO-DIAG-008.md`: the three known issues above.
- `requirements/tiers/log.md`: the dated entry.

## Impacts

No visual change and no behaviour change: the change is requirement text only.

## Blast radius

- **1**: local and isolated; a plain `git revert` restores the previous behaviour.

Grade: 1, documentation in one requirement and the requirements log.

## Autonomous decisions

- The list of forms that still end in the state error is introduced by "Among them", because more forms than the listed ones were measured ending in that state.
- The requirement counts "1421 cases, one source each", because some of those source texts are identical.
- The code comment in `src/page/modules/plantumlDiagram.ts` still names this requirement by its former number (`DIAG-032`). It is left for the next change to that file, because this change is requirement text only.
- The record of the earlier investigation, kept outside this repository, is not corrected.

## Known gaps

- The absence of a failure mark was examined with `@plantuml/core` 1.2026.9 and not repeated with the bundled 1.2026.10, as the requirement says.
- The cause of the pictures that differ from one draw to the next was not looked for.
- `just preflight` did not exit successfully on Windows at `2a1908b`. It starts by deleting the built bundles that the CFM page tests need, so those 4 tests failed, in files this change does not touch. With the bundles built, each of 2 runs of `just ci-static` had 1 test fail (comment restyling, then a draw.io page), and each file passed when run alone. `just ci-security` passed, and the CI jobs `static`, `static-windows` and `security` are green.

## Human decisions

- This item is delivered as documentation only.

## Test plan

- [x] New or changed tests: no behaviour change, so none
- [x] Requirements: SwRS updated at `2a1908b`, `just requirements-update` run
- [x] Changelog: no user-facing change
- [ ] Local gates at `2a1908b`: `just preflight` not passed (see Known gaps). `just ci-security`, `just audit`, `just sphinx-check`, `just requirements-report` and every `just check` step but the unit tests passed. Unit tests with the bundles built, in each of 2 runs: 8308 of 8361 passed, 1 failed, and its file passed when run alone
- [x] Review: approved at `ea6babe`, committed as `2a1908b`
- [x] Verified at `2a1908b`
- [x] CI green at `2a1908b`

## Internal references

CR-672 (`puml-verdict`), following the investigation of CR-525.

