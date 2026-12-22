# Verify CR-656 (repeat pass, 596125a -> ebe3b5e)

Result: VERIFIED. The one blank line fixes the log; nothing else moved.
Head: ebe3b5ec422051986314b3e18c0be5f503f07d1e
open: none
Known gap carried from the PR: macOS Cmd+E is simulation-only (stated, accepted by spec).
Wording: 1 (carried, see end).

## Delta judged at ebe3b5e
- `git diff 596125a2 ebe3b5ec --stat`: 1 file, `requirements/tiers/log.md`, 1 insertion: a blank line before `### GFM gaps leftovers: ...`.
- `git range-diff 9f832223..596125a2 9f832223..ebe3b5ec`: commits 1 (37b676de) and 2 (596125a2) `=` identical; commit 3 `ebe3b5ec` new (the blank line). The CR's own commits are unchanged in substance.
- Previous failed claim (7 Requirements log, line 20) fixed: `just requirements-lint` at ebe3b5e (run in the CR worktree: the CR changes the file this check covers): output line `requirements-log: passed`, exit 0.
- Forge at ebe3b5e: `gh pr checks 764`: static, static-windows, security, embed, viewer-graph, visual 1-4, checks, report, visual-scope all pass; the rest skipping (heavy jobs).
- Heavy run 51024611777: headSha ebe3b5ec422051986314b3e18c0be5f503f07d1e, conclusion success: integration 1-3, acceptance, perf, stress 1-2, static, static-windows, security, embed, visual 1-3, viewer-graph success; release-check and toc-loop skipped. It covers the integration scenario table-cell-inline-code.
- The six targeted test files were not re-run: no src or test file changed since e2a55ca (range-diff above); CI at ebe3b5e is the proof.

## Carried (from e2a55ca, same code and tests; range-diff: untouched)
- 1 Button: carried from e2a55ca: 111 targeted tests, 0 fail; before 3 pass 1 fail.
- 2 Renderer rows: carried from e2a55ca: strikethrough, cellInlineMarkdown, rawCopyTildes pass.
- 3 disallowedHtml: carried from e2a55ca: limit rows and svg blank-line row pass.
- 4 Ctrl+E: carried from e2a55ca: scenario table-cell-inline-code passed; also in heavy run 51024611777 at ebe3b5e.
- 5 CFM page: carried from e2a55ca: row has `ana@163.com`, `x@1password.com`; 0.1.json unchanged.
- 6 Requirements content: carried from e2a55ca; the log placement now passes lint (above).
- 7 Changelog line names PR #764: carried from e2a55ca.
- Wording (carried): Test plan: "Changelog: one `fix:` line under `## Unreleased` (its PR number is added once the PR exists)" -> "Changelog: one `fix:` line under `## Unreleased`, naming PR #764"
