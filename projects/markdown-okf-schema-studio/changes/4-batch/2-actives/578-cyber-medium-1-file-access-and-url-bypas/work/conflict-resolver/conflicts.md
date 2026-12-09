# CR-578 rebase on origin/main (6c96e251 -> c72b7a52)

## CHANGELOG.md (Unreleased)
One hunk: main added entries (CR-576, 573, 572, 574, 575, 577); the CR added its CR-578 entry. Kept both: main's entries in order, the CR-578 entry last.

## test/security/trustReq.pageBuild.requirements.test.ts
- Imports: kept main's `parse, serialize` from parse5 plus the CR's `statusMarkup`, `escapeHtml`, `PreviewDiagnostic`, `setPreviewStatus`; one merged import block.
- Tests: kept main's CR-576/577 helpers and tests (ParsedNode, findNodes, buildFromMarkdown, ...) and the CR's helpers and splice tests (builtFromMarkdown, ...), main's first, closed with their own `});`. Names do not collide.

## requirements/tiers/log.md
Auto-merged, but the CR-578 heading had no blank line before it. Added the blank line. This is an UNSTAGED, uncommitted edit in the worktree (I may not commit): the Driver must include it in the branch.

## Gate
Command: `just check` (in the worktree)
Result: passed (15 steps, 198 s), run with the log.md blank-line edit in place.
