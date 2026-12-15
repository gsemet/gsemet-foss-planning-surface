## Description

`okf-schema index` and `okfkb update` now rebuild every entry of the index zone from the bundle at each run. A concept entry shows the `description` of its frontmatter on one line (no description part when it has none). A subdirectory entry shows the schema summary, else the introduction of its `index.md`, else the generic sentence. The text already in the zone is no longer read, so changing a description or an introduction reaches the index without deleting the old line first.

In return, text edited by hand inside the zone is overwritten. Own words go outside the zone, where `index` changes nothing.

## Type of Change

- [ ] Bug fix
- [ ] New feature
- [x] Breaking change
- [x] Documentation update
- [ ] Refactoring

## Deliverables

- Concept entries use the frontmatter `description`, collapsed to one line, whatever its length.
- Subdirectory entries are always recomputed; a schema with neither `x-okf-summary` nor `description` now falls back to the introduction instead of an empty summary.
- The code that read written descriptions and detected damaged or generic summaries is removed.
- CLI help, reference docs, migration how-to, agent skills, requirement `SwRS-OKFSCHEMA-CORE-004` (new scenario) and the feature map describe the new rule.
- The "index keeps the old description" known gap of the public specification is removed with its test.

## Blast radius

Grade: 2. Shared index code and its public behaviour change; text written by hand in generated entries is lost on the next run. Revert restores the old behaviour.

## Known gaps

- The installed-product acceptance test is skipped on Windows hosts and CI does not run on this stacked PR; it first runs once the stack reaches `main`.

<details>
<summary>Details</summary>

## Breaking change

Before the first run of this version, move text written by hand in an index entry to the `description` of the concept, to the introduction of `<dir>/index.md` (or the schema `x-okf-summary`), or to a section of your own outside the zone.

## Test plan

- [x] New or changed tests (they fail on the previous code)
- [x] Local gates at `5823bda`: `just preflight` pass (2017 passed, 14 skipped)
- [ ] Evidence: before at `<sha7>`, after at `<sha7>`
- [x] Review: approved at `7bd09d3`
- [ ] Verified at `<sha7>`
- [x] No CI: no check listed at `5823bda` (CI runs on pull requests to `main` only; this PR is stacked)

</details>

## Related Issues

None.

## Internal references

CR-114, batch-02, stacked on CR-113.
