Head: 76c8ac94583e5c15829303aed0d1ec077a0d1ade

# CR-573 description pass: posted body of PR 650 (`gh pr view 650 --json body`)

Judged at 76c8ac94583e5c15829303aed0d1ec077a0d1ade, against the diff (git diff base..HEAD, 10 files), verify.md (VERIFIED at this head), `log CR-573`, pr-images.

- Renders: sections, table, mermaid, two images. Both raw URLs (commit cf26da2...) return 200 image/png; `cmp` of the hosted after image with `verifier/evidence/after-auto-head-d2d83472.png` -> identical.
- Changes vs diff: widthMode.ts, LAYOUT-023 + layout-width index, five test files (incl. pngFixture), CHANGELOG line, requirements log entry: all in the diff; nothing delivered unmentioned except pngFixture helper and log entry (minor).
- Proof: 6 of 64 unit and 2 of 3 browser failures on base: verify.md sections 1, 2. Deliverables table values: verify.md (S10, section 5/6). Screenshots carried from d2d8347 (code unchanged, 0-byte diff, verify.md section 8).
- Review box: log has `r4 approved at 7449e85, committed as 76c8ac94` and `verdict VERIFIED head=76c8ac94`: matches.
- CI line: verify.md section 8 (gh pr checks 650 at head).
- Images opened: both show made-up content only (striped boxes, page toolbar), no username, no home folder, no path.
- No UNVERIFIED claim, no issue: line, no failed claim accepted.
- Local gate count: `work/check-r4.log` has 15 `check: <step> passed (` lines (first line `check: format passed (0.9 s)`, `check: passed`); the body says 13.

Wording: Test plan: "`just check` at 76c8ac94 (13 steps, pass)" -> "`just check` at 76c8ac94 (15 steps, pass)"

VERIFIED
