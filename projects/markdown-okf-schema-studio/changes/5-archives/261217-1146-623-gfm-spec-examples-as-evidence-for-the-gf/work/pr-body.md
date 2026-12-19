## Summary

The `gfm` scope claims to render GitHub Flavored Markdown as GitHub does, but no test compared the Studio's output with the GFM spec: the claim rested on trust in the parser. This adds the evidence: a hand-picked set of examples from the five extension sections of GFM spec 0.29-gfm is rendered and compared, by structure, with the HTML the spec expects. Each example matches or is a listed deviation with its reason. The conformance note and the requirements site now say "checked against representative examples, known deviations listed" instead of "presumed conformant", and link to the list.

No rendering behaviour changes.

## Deliverables

- `test/core/render/gfm-spec-examples/examples.json`: examples written for this project after GFM 0.29-gfm, each citing the spec example it follows; no spec text is copied.
- `test/core/render/gfmSpecExamples.test.ts`: one test per example, plus a test that every entry has its test and every deviation names an existing example.
- `test/core/render/gfm-spec-examples/deviations.json`: the only source of the known deviations, with the structure the Studio renders instead and the requirement that specifies it, or "no requirement". The test fails on an unlisted mismatch, when a listed deviation now matches, and when a listed deviation changes.
- The GFM conformance note and the `gfm` area sentence of the requirements site say the parser is checked against the examples; the `gfm` area page links to the list on GitHub at the commit the site is built from.

## Blast radius

Grade: 1. Tests, requirement notes and one link on a site page; nothing under `src/`. A plain `git revert` restores the previous state.

## Autonomous decisions

- A different link target counts as a deviation (the `www.` links), and so does the `<p>` the Studio puts around task item content, as the specification recommends.
- Examples with no existing scenario carry no `@tests_req` marker; no scenario was picked by guess.

## Known gaps

- Deviations are listed, not fixed; each would need its own change.
- The local `just preflight` static stage reports id collisions with another open branch, not caused by this change; CI `static` passes.

<details>
<summary>Details</summary>

## Changes

- Examples, deviation list, comparison helper and tests as above.
- `Verification notes` of the marked requirements name the test file.
- `scopes.ts`, the Scopes table and the conformance note of the project guidelines agree on the new sentence; `areaPage` adds the link for the `gfm` area only.
- A site test checks the sentence, the link and that the linked file exists.

## Impacts

No visual change except the link on the `gfm` area page (No screenshot: the forge CLI cannot attach images). No user-facing change.

## Test plan

- [x] New or changed tests: `gfmSpecExamples.test.ts` (19 tests) and `gfmEvidence.test.ts`, run at `5c7ea8f` (carried from `5ead340`, same tree)
- [x] Requirements: SwRS verification notes updated, markers in tests, `just requirements-update` run
- [x] Changelog: No user-facing change
- [x] Local gates at `5c7ea8f` (carried from `5ead340`, same tree): `just check` passes; `just requirements-lint` and `just check-markers` pass
- [x] Review: approved at `d6d48aa` (committed as `5ead340`, carried to `5c7ea8f`)
- [x] Verified at `5c7ea8f` (carried from `5ead340`, same tree)
- [x] CI green at `5c7ea8f`

</details>
