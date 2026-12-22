# Verify CR-660
Result: VERIFIED (full pass, scoped to the head and Q16 of 02-answers.md)
Head: c21476f6c8a586918f2fc8db55fecc9d6e364fb9
open: none

## Claims (judged at c21476f6)
- CI at head: `gh pr checks 774`: viewer-graph, static, static-windows, security, embed, visual, visual-2/3/4, checks, report, visual-scope all pass; heavy jobs skipped by design.
- DELIV-008 S4 width test: viewer-graph log (run 51065182605) shows pass on Linux at 1280 px (68 s) and 800 px (65 s), plus the S1 test; `ci-viewer-graph: passed`.
- No overlap check remains: `grep overlap test/site/siteLayout.browser.test.ts` returns nothing; the S4 marker `@tests_req SwRS-MDOKFSTUDIO-DELIV-008#S4` is carried by the width test at both widths.
- DELIV-008 SwRS: Known issues section names the gap (okfreq does not check overlap; 4 labels + 14 texts, 12 pages), says "no okf-schema version fixes it"; verification notes say no test covers the overlap clause; S4 THEN keeps the overlap wording (contract) as Q16 asked.
- `okfreq validate`: exit 0, 0 errors, no delivery warning (warnings are old fixtures). `just check-markers`: exit 0. `just requirements-lint`: diagrams parse, no error.
- work/overlap-cases.md lists 4 + 14 = 18 cases; the PR body Known gaps/Deliverables match the diff (13 SwRS, tests, CI comments).
- Local differences (not CR's): Windows just check red outside this change; Chromium site test judged by Linux CI.
