## Summary

The Pruning driver role now exists, but the pages that list the Drivers and the two full diagrams still named only the CR, stack, QA, study and release Drivers. This PR names it where the Drivers are counted or listed, with short notes and no redrawn diagram.

## Deliverables

- `docs/how-chantier-works.svg` and `docs/cr-lifecycle.svg`: a sentence in each description saying what the Pruning driver (mutation testing) does and that it opens a PR like the CR driver; the same text in the intro of `docs/how-chantier-works-texts.md` and `docs/cr-lifecycle-texts.md`. No shape or text of the drawings changes, so no screenshot.
- `docs/agents-and-models.md`: "pruning" in the Drivers' context limits and in the Effort paragraph (six Drivers), and a `Pruning driver (mutation testing)` row in the models table, read from `config/chantier.defaults.yml`.
- `CONTRIBUTING.md`: `pruning-driver.md` in the list of role cards.

## Blast radius

Grade: 1. Docs only; a plain `git revert` restores the previous pages.

<details>
<summary>Details</summary>

## Changes

Six documentation files; no code, card or default is touched.

## Human decisions

- The name is written "Pruning driver (mutation testing)" where a list or table presents it, so a request for mutation testing leads to the role.
- A note in each diagram description is enough: no box is drawn.

## Impacts

Readers of the docs find the Pruning driver next to the other Drivers.

## Test plan

- [x] No behaviour change
- [ ] Local gates at `1bee9da`: not run; the PR's CI is the pre-push gate
- [ ] Evidence: no screenshot, the drawings are unchanged
- [x] Review: approved (committed as `1bee9da`)
- [x] Verified at `1bee9da`
- [x] CI green at `1bee9da`

</details>

## Internal references

CR-633
