# Conflicts of CR-642, rebase onto origin/main c108dff8

- Rebase: done, 2 commits replayed (85bb89c4, 00df8164), tree clean, no merge commit.
- Fast gate: `just check` (full, in the worktree): all steps passed (format, compile, requirements-lint, release-tests, security, contracts, ...) except `unit`, 1 failure: `checkUseCaseDiagrams.test.js` "the diagrams the script extracts are the ones okfreq draws in the chunks". Cause: stale `out/requirements-chunks` (written before the rebase, lacking main's new StRS DELIV-005..007), not a conflict. After `just requirements-chunks` that file passes (8/8). The other 7719 unit tests passed; `just check` not re-run whole.
- open: none

## package.json (test:embed, test:viewer-graph, ~line 491)

- `test:embed`: kept origin/main's (runs `node scripts/copilot-canvas.mjs` between `package:embed` and `embed-sample.mjs`).
- `test:viewer-graph`: kept the branch's (without the two `requirementsViewer` tests; main had not changed that line).

## Auto-merged, checked

- `requirements/tiers/log.md`: both entries kept (the CR-642 entry and main's Copilot canvas entry), one blank line between entries, no markers left.
- CONTRIBUTING.md, docs/how-we-test.md, requirements/guidelines/project.guidelines.md: merged without conflict.
