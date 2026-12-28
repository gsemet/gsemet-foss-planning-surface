## Summary

The published requirements site showed no test under "Tested by" for any of the 11 paths of the seven frontmatter use cases, and a test under "Accepted by" for only one. Each path now has a test that walks all of its steps, once on the in-memory bench and once in real VS Code. Writing these tests found one bug, fixed here.

## Deliverables

```mermaid
flowchart LR
  D[documents and schemas of a path] --> B[bench walk: real host logic, built page in Chromium]
  D --> V[acceptance: real VS Code window]
  B --> T["Tested by"]
  V --> A["Accepted by"]
```

| Paths of the frontmatter use cases | Before | After |
| --- | --- | --- |
| with "Tested by" | 0 | 11 |
| with "Accepted by" | 1 | 11 |

Every one of the 245 scenarios of the frontmatter requirements now has a test marker; 63 had none.

## Changes

- `test/walks/frontmatter.test.ts`: 11 bench walks, plus tests of the generic table in Restricted Mode and of the box of an object field. `test/walks/bench.ts` reads schemas from a real folder through the product's own file system, tells watchers when a file changes, and records which document the host was asked to show.
- `test/integration/acceptance/frontmatter-schema.acceptance.ts`: 4 acceptances; six existing tests are completed to accept the other paths. The `acceptance` job runs the `frontmatter-schema` group.
- Product fix: after the properties table was replaced in place, the next partial update of the page failed and reloaded it.
- Three requirement rows that contradicted the product are corrected, the behaviour unchanged: fields stay editable in Restricted Mode (two rows), and a save in progress delays a navigation by at most 1 second.
- Markers that named the wrong scenario are moved, and the scenarios that had no test have one.

## Impacts

Editing the frontmatter of a document no longer reloads the preview at the next change of its text. No other visible change.

## Blast radius

Grade: 1. The only product change is how the page remembers a table it replaced in place; a `git revert` restores the previous behaviour.

## Test plan

- [ ] New or changed tests (the test of the product fix fails on the previous code)
- [ ] Requirements: SwRS updated, markers in tests, `just requirements-update`
- [ ] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [ ] Local gates: `just check`
- [ ] Review
- [ ] CI green
