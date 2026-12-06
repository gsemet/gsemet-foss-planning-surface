## Summary

`src/session/features/blockEdits.ts` was 796 lines, 4 under the 800-line limit that `just check-limits` enforces on `src/`. The next change to the block editor would have failed that check. This pull request splits the file by responsibility, so the block edit controller has room to grow again. It changes no behaviour.

## Deliverables

`blockEdits.ts` held three responsibilities. Two move out; the controller keeps its public methods.

```mermaid
flowchart LR
  subgraph before["Before"]
    B["blockEdits.ts (796 lines): edit state, controller, waits"]
  end
  subgraph after["After"]
    C["blockEdits.ts (665): BlockEditController"]
    S["blockEditState.ts (85): EditState, createEditState"]
    W["editWaits.ts (109): EditWaits"]
    C --> W
    C -. types .-> S
  end
  B --> C
  B --> S
  B --> W
```

The seven wait methods stay on `BlockEditController` as one-line delegates to `EditWaits`, so no caller (in `src/` or in `test/`) changes:

```ts
public saveDocument(preview: PreviewSession): Promise<void> {
  return this.waits.saveDocument(preview);
}
```

## Changes

- The moved code is unchanged: `git diff --color-moved` shows it as moved lines (the state block, about 75 lines, and the seven wait methods, about 90 lines); the added lines are the new headers, the imports, the `waits` field and the seven delegates.
- New `src/session/features/blockEditState.ts`: `ActiveBlockEdit`, `EditState` and `createEditState`, moved as is.
- New `src/session/features/editWaits.ts`: class `EditWaits` with `deferWhileEditing`, `deferPageWork`, `watchPageEditor`, `trackPendingSave`, `settleHostEdits`, `saveDocument` and `flushPageEdits`, bodies moved unchanged.
- `src/session/features/blockEdits.ts`: keeps the controller, holds an `EditWaits` field and delegates the seven methods to it.
- `src/session/previewSession.ts`: one import line now points to `./features/blockEditState`.
- The `@implements_req` markers of `saveDocument` and `flushPageEdits` move with the code; `just requirements-update` regenerated the two requirement files, and `requirements/tiers/log.md` has a dated entry.

## Impacts

No visual or behavioural change. No test file is touched.

## Blast radius

Grade: **1**. The code is moved, not rewritten; a plain `git revert` restores the previous layout.

## Test plan

- [ ] New or changed tests (they fail on the previous code) — none: no behaviour change
- [x] Requirements: No behaviour change; the two markers moved with the code, `just requirements-update` and `just requirements-lint` pass
- [x] Changelog: No user-facing change
- [x] Local gates: `just dev`, `just requirements-update`, `just requirements-lint`, `just check` pass at the working tree of the first round
- [x] Review: inspector approved at 7b5f1c8b (working tree), committed as 18662d4; verified at 18662d4
- [x] CI green: every non-skipped job passes at 18662d4 (the heavy real-window jobs are skipped on a pull request by design)

🤖 Generated with [Claude Code](https://claude.com/claude-code)
