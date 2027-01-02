## Summary

A preview opened for the first time can stay on a page that never updates. When the editor reported the unchanged file as changed, or the colour theme changed, before the first page was shown, a second full page was sent while the first was loading, and VS Code can keep that second page hidden. This is also the signature of the intermittent "Timed out waiting for the rendered Studio webview" failures of the real-window tests.

## Deliverables

```mermaid
sequenceDiagram
  participant E as File or theme event
  participant H as Preview host
  participant W as VS Code webview
  Note over H: first render in flight
  E->>H: same text, same revision
  Note over H: before: queued a second render, sent as a second full page (can stay hidden)
  Note over H: now: no second render while the first page is on its way
  H->>W: one page
```

If that first render fails, or its page cannot be shown, the event is kept and renders after all.

## Changes

- The preview host skips a render asked by an unchanged file or a theme change while the first page is queued, building or being shown.
- A host test holds the first render and sends those events.
- The acceptance tests now log, for each shown preview, how many pages were assigned and how many file and theme events arrived, so a CI run says which event happens.

## Impacts

No visual change: pages render as before; only a second render before the first page is shown is skipped.

## Blast radius

Grade: 2. Shared preview rendering code, limited to the time before the first page. A plain `git revert` restores the previous behaviour.

## Known gaps

- A colour theme change after the first page is sent and before it finished loading still sends a second full page.
- A real edit or a referenced file change while the first page loads is not covered.
- Which event triggers the failure in CI is unverified, and nothing was tried in a real VS Code window outside CI. The failure is intermittent, so green runs alone do not prove the fix.

## Test plan

- [x] New or changed tests (the cases for the fix fail on the previous code; most of those that bound the guard pass on it; the queued-render cases do not)
- [x] Requirements: SwRS updated, markers in code and tests, `just requirements-update`
- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [x] Local gates: `just check` pass (10144 unit tests, 0 failed), before the commit 0533429f4
- [x] Review (committed as 0533429f4)
- [x] CI green (pull request run 53229005539 and three runs with the real-window jobs, 53229054880, 53230078961, 53230081693, at 0533429f4)

## Internal references

CR-768 (batch-16).

🤖 Generated with [Claude Code](https://claude.com/claude-code)
