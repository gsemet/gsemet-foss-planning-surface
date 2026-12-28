## Summary

The published requirements site showed no test under "Tested by" for any of the 11 paths of the seven frontmatter use cases, and a test under "Accepted by" for only one. Each path now has a test that walks all of its steps, once on the in-memory bench and once in real VS Code. Writing these tests found three bugs, fixed here.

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
- Product fixes, each with a test:
  - after the properties table was replaced in place, the next partial update of the page failed and reloaded it;
  - an update of the properties table dropped the keyboard focus from a frontmatter link, so its tooltip closed for good;
  - moving the keyboard focus to a link out of view scrolled the page and closed its tooltip at once.
- Three requirement rows that contradicted the product are corrected, the behaviour unchanged: fields stay editable in Restricted Mode (two rows), and a save in progress delays a navigation by at most 1 second.
- Markers that named the wrong scenario are moved, and the scenarios that had no test have one.

## Impacts

Editing the frontmatter of a document no longer reloads the preview at the next change of its text. A frontmatter link reached with the keyboard keeps the focus and its tooltip when the preview updates, and shows its tooltip when it was out of view. A tooltip closed with Escape stays closed, unless the mouse pointer rests on the link, which shows it again as any hover does.

## Blast radius

Grade: 1. The product changes are confined to the properties table of the page: how a table replaced in place is remembered, and the focus and tooltip of its links; a `git revert` restores the previous behaviour.

## Test plan

- [ ] New or changed tests (the test of the product fix fails on the previous code)
- [ ] Requirements: SwRS updated, markers in tests, `just requirements-update`
- [ ] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [ ] Local gates: `just check`
- [ ] Review
- [ ] CI green
