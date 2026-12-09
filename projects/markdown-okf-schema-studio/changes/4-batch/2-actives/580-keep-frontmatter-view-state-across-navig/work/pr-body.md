## Summary

When you hide the Description column of the frontmatter properties table, or fold the properties, and then move to another Markdown document in the same preview panel, the controls used to reset: the Description column took the new document's own start state and the properties always came back expanded. The panel now remembers the latest state of each control, independently, and shows it on every document you move to, including a document you saw before.

## Deliverables

The panel keeps the state the page shows when you leave a document and hands it to the next page as part of its boot context:

```mermaid
flowchart LR
  P1[Page of document A] -- previewState with both booleans --> V[ViewStateController: per-panel carried view]
  V -- carriedView in the boot context --> P2[Page of document B]
  P2 -- previewState --> V
```

Sketch of the new pieces:

```ts
// boot context (host to page)
carriedView?: { descriptionsCollapsed?: boolean; frontmatterCollapsed?: boolean }

// page state messages (page to host)
frontmatterCollapsed?: boolean;
viewToggle?: "descriptions" | "frontmatter"; // set only when the reader presses that toggle
```

## Changes

- The panel keeps the carried state of each control in memory, per preview panel; it survives a session replaced inside the same panel (another root, a trust change) and is not stored in the workspace, the settings or the saved panel state.
- A page starts with the carried state when there is one, before its saved state, the stored choice and the narrow-width default; automatic expansions (a jump to a property row, the issue badge) are carried too.
- The page reports the frontmatter fold state with its other state, and says when the reader pressed a toggle.
- A document's stored Description choice now changes only when the reader presses the Description toggle on it; arriving with a carried state, or a narrow start, no longer writes one.
- A document without frontmatter or schema in between loses neither state.
- Requirements and tests updated, including a real-window test.

## Impacts

Page states rendered by the page harness, before (main) and after (this head), for the same walk A (both controls collapsed) then B then back on A after expanding both on B:

| Step | Before | After |
| --- | --- | --- |
| B opened after A | Description column takes B's own start state, properties expanded | both stay collapsed |
| Back on A after expanding both on B | A's older per-document state | both expanded |

A jump to a property row still expands a folded table. No change to the controls' look or keyboard use. No window screenshot: the proof is the page-state renders and the tests.

## Blast radius

Grade: **1**. The change is limited to the preview's frontmatter display state and its page-to-host state message; a `git revert` restores the previous behaviour.

## Test plan

- [x] New or changed tests (they fail on the previous code: 12 of the 13 new tests fail on main; the 13th checks a type-only field)
- [x] Requirements: SwRS updated or added, markers in code and tests, `just requirements-update`
- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [x] Local gates: `just check` (15 steps, pass at b72c731), `just requirements-lint`, `just check-no-merge-commits`, `just requirements-ids-check`
- [x] Review: the change was reviewed and approved before the push, and checked again at 3315252
- [x] CI green: pull request checks at 3315252; the heavy run (real-window integration, acceptance, perf, stress) green after one rerun of `static`, whose 20,000-deep nesting test timed out once under load

## Known gaps

- No real-window screenshot; the real-window test of the new behaviour runs only in the heavy CI run, which passed.
- The new stakeholder user need is added to a proposed (not yet approved) stakeholder requirement; its review is the owner's.
- Windows local run covers the static and security stages; the other stages ran in CI.

## Autonomous decisions

- Reloading the same document (Refresh, a render that cannot be patched) also keeps the carried state.
- The new user need added to the proposed stakeholder requirement is listed for the owner's review.

## Internal references

CR-580; stacked with CR-579 (side-by-side mode carried across navigation).

🤖 Generated with [Claude Code](https://claude.com/claude-code)
