## Summary

The requirements site showed no test walking any path of the editing use cases, and almost no acceptance in real VS Code. Every editing path now has both. Walking them found one bug, fixed here: in VS Code, one Undo gave back only the last autosaved part of a block you had typed in, not the block as it was before.

The use case about edit mode also said that a new preview opens in the mode last chosen. It opens in reading mode, and the text now says so.

## Deliverables

```mermaid
flowchart LR
  U["editing use case paths"] --> T["Tested by: walks on the in-memory bench"]
  U --> A["Accepted by: tests in real VS Code"]
  T --> P["built page + real session logic"]
  A --> V["VS Code window"]
```

| Editing use cases | Before | After |
| --- | --- | --- |
| Declared paths | 33 | 33 |
| Paths with a "Tested by" | 0 | 33 |
| Paths with an "Accepted by" | 4 | 33 |

The fix, one undo step per block editor session:

```mermaid
sequenceDiagram
  participant E as block editor
  participant S as session
  participant T as VS Code text editor
  E->>S: first autosave
  S->>T: write, undoGroup "start"
  E->>S: next autosave or Done
  S->>T: write, undoGroup "join"
  Note over T: one Undo restores the block
```

## Changes

- The walk bench (`test/walks/bench.ts`) gains undo, VS Code's edit keys, a second preview, changing settings, the file dialog and clipboard permissions.
- Walks in `test/walks/editing.test.ts` and `editing-palette.test.ts`; they run with `npm run test:walks` in the `visual-3` job.
- Acceptances: existing real VS Code tests completed, plus `block-editing` and `palette-slash` acceptance files and their CI shards.
- The fix: `ApplyEditOptions.undoGroup`, written through the text editor that shows the document.
- The acceptance job limit and test step limit are raised for the first heavy run.

## Impacts

No visual change: no rendering or interface is touched. In VS Code, one Undo now reverts everything typed during one block editor session.

## Blast radius

Grade: 2

The edit path of every block editor autosave goes through the changed write. A `git revert` restores the previous behaviour.

## Test plan

- [ ] New or changed tests (they fail on the previous code)
- [ ] Requirements: SwRS updated or added, markers in code and tests, `just requirements-update`
- [ ] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [ ] Local gates:
- [ ] Review
- [ ] CI green

## Known gaps

- With no text editor showing the document (opened with "Open With" only), each autosave is still its own undo step.
- On the walk bench, the merging of typed edits into one undo step is a model; the real VS Code tests are what prove it.
