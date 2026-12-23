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

## Known gaps

- The absence of a failure mark was examined with `@plantuml/core` 1.2026.9 and not repeated with the bundled 1.2026.10; the requirement says so.
- The cause of the pictures that differ from one draw to the next was not looked for.

## Human decisions

- This item is delivered as documentation only.

## Test plan

- [ ] New or changed tests: no behaviour change, so none
- [x] Requirements: SwRS updated at `2a1908b`, `just requirements-update` run
- [x] Changelog: no user-facing change
- [ ] Local gates: at `2a1908b`, `just check` ran 8227 unit tests with 5 failures, outside this change (4 on the CFM pages needed a bundle not yet built, 1 on frontmatter line breaks under load); those files pass when run alone after the bundle. Every other step passed. `just preflight`: not run yet
- [ ] Review: approved at `ea6babe` (diff reviewed before the commit `2a1908b`)
- [ ] CI green

## Internal references

CR-672 (`puml-verdict`), following the investigation of CR-525.
