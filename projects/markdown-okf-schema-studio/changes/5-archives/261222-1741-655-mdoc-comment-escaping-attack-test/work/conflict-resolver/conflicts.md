# Conflicts CR-655: restack on cr-658 (90b7ca9)

- rebase: done, `git rebase --onto 90b7ca9 ac904d2f`: 1676eb23 -> ac5b8bdb (906aae23 -> d7bfe87a), 2 commits, no merge commit, not pushed
- fast gate `just check` at ac5b8bdb: 16 steps passed (unit, requirements-lint, security, contracts, format, compile...), 1 failed: release-tests (10 failures in test/build/test_copilot_plugin_publish.py)
  - failing lines: "Cannot open shim file for read. Could not read shim file." (a scoop shim on this host, in a test of a file this CR does not touch); not proven on the base: not run there
- `uv run --no-sync python scripts/requirements_log.py --check requirements/tiers/log.md`: passed at ac5b8bdb (no repair needed)
- open: none

## CHANGELOG.md (commit 906aae23)
HEAD side: CR-656 line (Strikethrough). Ours: CR-655 line. Both lines kept, CR-656 first.

## requirements/tiers/swrs/preview/SwRS-MDOKFSTUDIO-PREVIEW-012.md (commit 906aae23)
Verification notes. HEAD side: new `disallowedHtml.test.ts` Method line (CR with container limit). Ours: the old `disallowedHtml.test.ts` Method line plus the new `mystCommentEscape` Method line.
Kept HEAD's `disallowedHtml` line (it supersedes the old one) and added ours `mystCommentEscape` line. Scenario S8 and the table rows auto-merged.

## CHANGELOG.md (commit 1676eb23)
HEAD side: CR-656 line plus the CR-655 line as resolved above. Ours: final CR-655 wording naming PR #770. Kept CR-656 line and the final CR-655 wording (one CR-655 line).
