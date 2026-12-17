Head: d6d48aaefaa0bcf4729543adc232d3d73342cd73

Description pass on the posted body of PR #727 (`gh pr view 727 --json body,headRefOid`: head d6d48aaefaa0bcf4729543adc232d3d73342cd73).

Claims (judged at d6d48aae):
- Renders: sections, table and details fold well-formed (read as posted).
- Wording script at head: `check_requirement_wording.py requirements` -> "720 requirements checked, 2 warnings", both title-length (EDIT-139, EDIT-140); `--strict` exit 0.
- Wording script at base (`git archive origin/main requirements`, same script): one-shall 59, description-length 38, implementation-detail 7, title-imperative 1, title-length 44. Table matches.
- `justfile` line 267 runs the script with `--strict`; `scripts/requirement-wording-exceptions.txt` has comment lines only (empty list).
- Ten new SwRS from splits (WORK-056..062, EMBED-025, DELIV-035, DELIV-036) and DELIV-037 are the only added requirement files (`git diff --diff-filter=A`). Scenario-marker counts: WORK-056 S2, WORK-058 S2, DELIV-030 S3 and S4 have 0 markers; the other listed scenarios have at least 1. Matches the "Uncovered" table.
- Changes list: docs/how-we-test.md, project.guidelines.md, justfile, test/build/test_check_requirement_wording.py in the diff; src changes are 6 files, 6 lines each side (markers and comments).
- All changed StRS of the three scopes are `req_lifecycle: proposed` at base and head; the PREVIEW-005 change is one generated Links line. "Approved requirements changed: None" holds.
- Review and gates: `chantier log CR-624`: "r4 approved at 5a9c030, committed as d6d48aae", "just check: pass" at d6d48aa, "CI green at d6d48aa", verdict VERIFIED at d6d48aae. Preflight at 5a9c030 is not claimed for d6d48aa. No UNVERIFIED claim, no STALE mark, no image, no issue line.

Verdict: VERIFIED (description).

Wording: Test plan: "Review: inspector approved the last round at 5a9c030 (committed as d6d48aa); Verifier VERIFIED at d6d48aa" -> "Review: the last round was approved at 5a9c030 (committed as d6d48aa) and verified at d6d48aa"
Wording: Details: "### Splits (section 3): every SwRS read" -> "### Splits: every SwRS read"
Wording: Details: "The list is `work/scratch/uncovered.txt` (script `scratch/uncovered.py`)." -> ""
Wording: Approved requirements changed: "None." -> "" (remove the section)
Wording: Wording exceptions: "None: the exception list has no entry." -> "" (remove the section; the Summary says the list is empty)
