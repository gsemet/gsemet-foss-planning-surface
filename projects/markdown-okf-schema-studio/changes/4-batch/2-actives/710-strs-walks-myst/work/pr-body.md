## Summary

The published requirements site showed no test under "Tested by" for 13 of the 16 paths of the ten MyST use cases, and none under "Accepted by" for 15 of them. Each path now has a test that walks all of its steps, once on the in-memory bench and once in real VS Code. Writing these tests found four rendering bugs, fixed here.

## Deliverables

```mermaid
flowchart LR
  F[one fixture per path] --> B[bench walk: real host logic, built page in Chromium]
  F --> V[acceptance: real VS Code window]
  B --> T["Tested by"]
  V --> A["Accepted by"]
```

| Paths of the MyST use cases | Before | After |
| --- | --- | --- |
| with "Tested by" | 3 | 16 |
| with "Accepted by" | 1 | 16 |

The steps of the path "Read a captioned listing" (StRS MYST-001 S1) are written: it had none.

## Changes

- `test/walks/myst.test.ts`: 16 bench walks; `test/walks/bench.ts` forwards a saved `conf.py` and counts document changes.
- `test/integration/acceptance/myst.acceptance.ts`: 14 acceptances; the two other paths are accepted by the completed `mystDiagnostics.test.ts` and by `mystBlocksWindow.ts`. The `acceptance` job runs the `myst` group.
- Tests and markers for the MyST scenarios that had none, and markers that named the wrong scenario moved.
- Four product fixes, each with a test:
  - a grid card shows its header above its title, as a card on its own does;
  - a GitHub alert between context tags with no blank line no longer hides the rest of the page;
  - a `{csv-table}` with no `:header:` and no `:header-rows:` has no header row;
  - context tags in a list item with no blank line are drawn as a panel.

## Impacts

The four fixes change how existing documents are drawn. The cards of a grid that have a header now show it first, and a `{csv-table}` with no header option loses its header row.

## Blast radius

The rendering fixes touch the MyST tables, alerts, context tags and grid cards; a plain `git revert` restores the previous rendering.

Grade: 2

## Known gaps

- One scenario (SwRS MYST-003 S2) has no test marker: it says an unregistered directive name gives a panel titled "Admonition", while the product shows the "not available outside a full build" block, as another requirement asks.
- Context tags inside an admonition or a grid card make no panel; directly after paragraph text they can stay literal or be dropped. Older than this change.
- With `:lineno-start:`, `:emphasize-lines:` counts the displayed numbers, where Sphinx counts from the start of the block. Unchanged here.

## Test plan

- [ ] New or changed tests (they fail on the previous code)
- [ ] Requirements: SwRS updated or added, markers in code and tests, `just requirements-update`
- [ ] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [ ] Local gates:
- [ ] Review
- [ ] CI green

## Internal references

CR-710 (walks-myst), batch-16.
