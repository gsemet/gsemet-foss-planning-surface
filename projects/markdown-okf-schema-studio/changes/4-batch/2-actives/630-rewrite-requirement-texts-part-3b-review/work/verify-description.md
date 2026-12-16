# Verify CR-630 description pass

Head: 6dea2b484852c796ab23e0ad8aea46ee03edafbb

Body read from the forge (`gh pr view 721 --json body,headRefOid`: head 6dea2b484852c796ab23e0ad8aea46ee03edafbb, 53890 chars), saved as scratch/posted-body.md. Differs from work/pr-body.md only by a trailing newline.

Judged at 6dea2b48:
- Renders: sections, two tables, list-nested split table, three `<details>` folds with blank lines; no image; no username or home path (grep).
- Approved requirements changed: present; StRS 001, 002, 004, 005; every old and new title, description and user need is in the tables verbatim (verifier/cmp_desc.py: bad 0 against `git show 7531b8a5:` and the head files).
- Titles table and statements list: 89 files, every old/new title row and every new statement equals the file (verifier/cmp_all.py: 89, bad 0).
- Lists present: read for a split, uncovered scenarios (none), meaning corrected (007#S2 marker, matches verify.md claim 3; 079 S1 row dropped, covered by 015, claim 5), known issues (043, 044, 076 read at head, all kept), wrong scope with verdict per 051..054, wording-test case, split table (007 three, 015, 053, 054; matches verify.md claim 3).
- Facts: 145/269 warnings, 124 in review by rule, other scopes equal, 24 markers moved, one `@implements_req` each for 079/080/081, baseline unchanged, check-markers, ids-check, validate (verify.md claims 1, 3); outside requirements/ only markers, one comment, wording test (claim 4); perfKpi.test.ts not in `git diff 7531b8a5..HEAD --stat` (grep empty). "007 into three" now right.
- Review box: Driver notes "r2 approved at 6dea2b48, committed as 6dea2b48" matches "approved at 6dea2b4 (second pass)". Verified and CI boxes unchecked; no STALE; UNVERIFIED preflight stated openly; no invented decision, no `issue:` line.
- Test plan boxes: check passes (Driver note at 6dea2b48), ids-check and check-markers (verify.md claim 3), wording 0 (claim 1).
- Internal references only under Internal references; one mention "the specification's proposal" under Autonomous decisions (wording).

Wording: Decisions listed: "every SwRS with no SHALL or more than one,, plus 009 and 074" -> "every SwRS with no SHALL or more than one, plus 009 and 074"
Wording: Autonomous decisions: "(the specification's proposal)" -> "(as proposed before the rewrite)"

Verdict: VERIFIED
