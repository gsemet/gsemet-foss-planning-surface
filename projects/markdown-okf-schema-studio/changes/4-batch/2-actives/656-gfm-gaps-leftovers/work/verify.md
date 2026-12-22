# Verify CR-656 (repeat pass, restack e2a55ca -> 596125a)

Result: NOT VERIFIED. The restack broke `just requirements-lint` (log blank-line rule); the rest carries.
Head: 596125a2ef3ccad6b0f18aa1820c9dcfe769c961
FAILED: 7 Requirements (log): `requirements/tiers/log.md` line 20, the heading `### GFM gaps leftovers: ...` has no blank line before it.
Fix: restore one blank line after CR-657's `- Verification:` bullet (the rebase put the blank line after CR-656's entry only), or run `just requirements-update`.
open: the failed claim above.
Known gap carried from the PR: macOS Cmd+E is simulation-only (stated, accepted by spec).
Wording: 1 (carried, see end).

## Delta judged at 596125a
- `git range-diff e4516b2a..e2a55caf 9f83222..596125a`: commit 1 `b878a689 -> 37b676de` changed (only `requirements/tiers/log.md` context, now after CR-657's entry); commit 2 `e2a55caf = 596125a2`. Code, tests, other requirements files, docs: unchanged by the move (`git diff --stat 9f83222..HEAD`: 18 files, same set as before).
- `git merge-base --is-ancestor origin/main HEAD`: contains-main.
- `git diff 9f83222..HEAD -- requirements/tiers/log.md`: the added block starts at `### GFM gaps...` right after the line `- Verification: \`test/build/test_security_scan_summary.py\` ...` with no blank line; the old `+` blank line moved to after the block.
- Command: `just requirements-lint` at 596125a, last lines of the output:
  `requirements-log: line 20: a heading needs exactly one blank line before it; run just requirements-update`
  `requirements-log: FAILED` / `error: recipe requirements-lint failed on line 265 with exit code 1`.
  (The W2/W12 lines above it are warnings present on the base too.) The base 9f83222 log has the blank line, so the break comes from this restack. Run in the CR's worktree as the one case where the CR changes the file the check covers (requirements log); CI `static` runs the same step and is pending at the head (`gh pr checks 764`: static, static-windows, security, embed, viewer-graph, visual 1-4 pending).

## Carried (all from e2a55ca, same code and tests; judged by range-diff: untouched)
Sections 1 to 6 and 7 (changelog, PR body) of the earlier pass: carried from e2a55ca: the move changed no file but the log context.
- 1 Button: carried from e2a55ca: 111 targeted tests, 0 fail; before 3 pass 1 fail.
- 2 Renderer rows: carried from e2a55ca: strikethrough, cellInlineMarkdown, rawCopyTildes pass.
- 3 disallowedHtml: carried from e2a55ca: limit rows and svg blank-line row pass.
- 4 Ctrl+E: carried from e2a55ca: scenario table-cell-inline-code passed locally and in heavy run 51013709293 at e2a55ca (the heavy run covers the same code; no src/test change since).
- 5 CFM page: carried from e2a55ca: row has `ana@163.com`, `x@1password.com`; 0.1.json unchanged.
- 6 Requirements content: carried from e2a55ca (EDIT-129, GFM-014, PREVIEW-012, TABLE-012 files unchanged); the log entry text is unchanged, only its placement fails (see above).
- 7 Changelog line names PR #764: carried from e2a55ca.
- Wording (carried): Test plan: "Changelog: one `fix:` line under `## Unreleased` (its PR number is added once the PR exists)" -> "Changelog: one `fix:` line under `## Unreleased`, naming PR #764"
