# Conflicts: rebase of the branch on origin/main (36f5a11c), 3 commits replayed

Merged without conflict, checked afterwards: ci.yml (concurrency block at line 63, jobs visual-3 and visual-4 present), justfile (test_ci_concurrency.py in release-tests), ci.guidelines.md (rule 13 sentence), how-we-test.md (superseded-run sentence).

## Commit "ci: cancel the CI run of a superseded pull request head"
1. requirements/tiers/log.md: both entries kept, the four-parts entry first (already on main), ours after it, both under 2026-12-06.
2. SwRS-CORE-076, normative text: main's text (four visual jobs) kept, our final sentence (new push cancels the older head; main, dispatch and re-runs never cancelled or queued) appended.
3. SwRS-CORE-076, Verification notes "Method": main's text (visual, visual-2, visual-3, visual-4 and a four-job parts sentence) kept, our S13 sentence (test_ci_concurrency.py) inserted before "For the parts of the visual stage". Our older "two jobs" wording was dropped.

## Commit "docs: name the right test file in the requirements log entry"
4. requirements/tiers/log.md: our commit had removed the CR id from the heading and the Reason. Kept main's four-parts entry as is, then our heading and body in their later form (no CR id, test_ci_concurrency.py named).

No generated field touched; no BOM; no merge commit.

## Gate
`just requirements-update`: 0 indexes and 0 projections updated, tree clean (only existing W2 broken cross-link warnings of other SwRS).
`just check`: passed (all steps, 167.9 s).
