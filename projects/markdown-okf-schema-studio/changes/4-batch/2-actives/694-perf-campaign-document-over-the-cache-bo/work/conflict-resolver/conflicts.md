# CR-694 rebase conflicts

- Result: rebased onto origin/main (89eb0426), one commit, new head defc8a0122648b276c5ff67d6e55ed030b3d11f6; worktree clean.
- Fast gate: `just check` not run at defc8a01, on the order to keep the machine idle for the timed runs; no test or build run.
- Light check: `just requirements-ids-check origin/main`: passed (0 ids added, 29 refs compared).
- open: none

## CHANGELOG.md, `## Unreleased`

- Conflict: main had added the CR-693 long-line-scans line where this commit adds its "Test-only:" CR-694 line.
- Choice: kept both sides. The CR-694 line is first, then main's lines in their order. Commit message unchanged.

## Not verified

- `src/core/render/incrementalRender.ts` merged without conflict (main changed it too); this commit's part is still only the `export` of `MAX_CACHED_CHUNKS`. The test that counts the chunks of the `chunks` document was not run on this head.
