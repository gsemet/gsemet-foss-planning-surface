## Summary

`src/page/features/pageRuntime.ts` was exactly 800 lines, the limit of the `src/` file-size ratchet, so
the next line added to it would have failed `just check-limits`. This change splits the file by
responsibility so each part has room to grow. It changes no behaviour.

## Deliverables

```text
src/page/features/
  pageRuntime.ts           ~270 lines  runtime core (PageRuntime, PageParts, state) + re-exports
  pageRuntimeEdits.ts      ~235 lines  state of the open editors and pending edits
  pageRuntimeFeatures.ts   ~385 lines  API of each feature
```

`pageRuntime.ts` re-exports every moved type, so no importer changes.

## Changes

- New `pageRuntimeEdits.ts`: the edit-state types, moved as is.
- New `pageRuntimeFeatures.ts`: the feature API types, moved as is.
- `pageRuntime.ts` keeps the runtime core and `MAPPINGS_SELECTOR`, and re-exports the moved types.

## Impacts

No visual change and no behaviour change; only types moved, which compilation erases.

## Blast radius

Grade: **1**. Type-only move in three files; a plain `git revert` restores the previous layout.

## Test plan

- [ ] New or changed tests (they fail on the previous code): none, no behaviour change
- [x] Requirements: No behaviour change (the file carries no marker)
- [x] Changelog: No user-facing change
- [x] Local gates: `just check` (all 15 steps pass) at the pushed head; the emitted JavaScript of base and head differs only in `pageRuntime.js` (header comment) and the two new type-only modules
- [x] Review: inspector approved round 1 at 439ecb2 (carried from 7078fc6)
- [ ] CI green
