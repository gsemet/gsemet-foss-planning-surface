# Verify CR-660
Result: VERIFIED (delta pass after rebase onto CR-653, judged at 14e07836)
Head: 14e07836c31b3fde51415d547447b857c501b1c7
open: none

## Delta claims (judged at 14e07836)
- Interdiff: `git range-diff 9f83222..c21476f a7574a5..14e0783`: commits 1-3 differ only by 1-9 context lines (justfile/package.json test lists from CR-653, a log.md blank line); one new commit 4 adds one blank line in requirements/tiers/log.md.
- `python scripts/requirements_log.py --check requirements/tiers/log.md`: `requirements-log: passed`, rc=0.
- `okfreq validate`: rc=0 (warnings only in old fixtures MYST-001, PREVIEW-056, REVIEW-046).
- DELIV-008 S4: Known issues section present (lines 94-97 of the SwRS); the only `DELIV-008#S4` marker in test/ is test/site/siteLayout.browser.test.ts:384 on the width test; no `overlap` check in that file (grep empty); `MAP_KEEPS = 0.85` and the 85 % check still at lines 375-398.
- CI: `gh pr checks 774` at 14e0783: static, static-windows, security, embed, viewer-graph, visual 1-4, checks, report, visual-scope pass; heavy jobs skipped by design.

## Claims carried from c21476f (judged earlier, unchanged by the range-diff)

- CI at head: `gh pr checks 774`: viewer-graph, static, static-windows, security, embed, visual, visual-2/3/4, checks, report, visual-scope all pass; heavy jobs skipped by design.
- DELIV-008 S4 width test: viewer-graph log (run 51065182605) shows pass on Linux at 1280 px (68 s) and 800 px (65 s), plus the S1 test; `ci-viewer-graph: passed`.
- No overlap check remains: `grep overlap test/site/siteLayout.browser.test.ts` returns nothing; the S4 marker `@tests_req SwRS-MDOKFSTUDIO-DELIV-008#S4` is carried by the width test at both widths.
- DELIV-008 SwRS: Known issues section names the gap (okfreq does not check overlap; 4 labels + 14 texts, 12 pages), says "no okf-schema version fixes it"; verification notes say no test covers the overlap clause; S4 THEN keeps the overlap wording (contract) as Q16 asked.
- `okfreq validate`: exit 0, 0 errors, no delivery warning (warnings are old fixtures). `just check-markers`: exit 0. `just requirements-lint`: diagrams parse, no error.
- work/overlap-cases.md lists 4 + 14 = 18 cases; the PR body Known gaps/Deliverables match the diff (13 SwRS, tests, CI comments).
- Local differences (not CR's): Windows just check red outside this change; Chromium site test judged by Linux CI.
