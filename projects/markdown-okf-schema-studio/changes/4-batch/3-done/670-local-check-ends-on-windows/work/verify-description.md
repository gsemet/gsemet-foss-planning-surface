# CR-670 description pass

Result: VERIFIED
Head: 442adef502157718cfeaa793a861bbbbdf98b38b
open: none
Judged: the title and body posted on https://github.com/gsemet/markdown-okf-schema-studio/pull/789 (body equal to `work/pr-body.md`). 3 `Wording:` items at the end.

All claims judged at `442adef502157718cfeaa793a861bbbbdf98b38b` (`gh pr view 789`: `headRefOid` is that SHA, base `main`, draft, open).

## 1. Renders (442adef)

`gh api repos/gsemet/markdown-okf-schema-studio/pulls/789 -H "Accept: application/vnd.github.html+json" --jq .body_html`: the 9 sections are `h2` headings ("Test plan" too, without a blank line before it); the mermaid block is a mermaid render container with the posted source; the table and both code blocks render; the 6 Test plan boxes are checked task items. No image in the body, no fold.

## 2. Against the diff (442adef)

`git diff --stat origin/main...HEAD` (22 files) and the diff of code, guidelines and requirements. Every delivered change is named (runner and preload, CFM test, plugin publish test, `changelog_refs.py`, constitution and guidelines, forge rebase limit, requirements); none claimed is missing. No path under `src/`: "no product code is touched" holds.

## 3. Facts and boxes (442adef)

- Message of the limit, 30 minutes (1800 s), suites with a limit: `scripts/node-test.mjs` at the head.
- Changelog output, "12 line(s) updated", PR #758 line, `PR #760`, second run: `verifier/evidence/changelog-refs-run1.txt`, `changelog-refs.diff`, `changelog-refs-run2.txt`; the run at `ea6babe`: `evidence/changelog-refs-real.md`.
- 919 s, 18 steps: `scratch/check-final3.log`. 840 s and 1044 s: `evidence/check-windows.md`. 926 s: `coder/r1.md`.
- Requirement id check at the head: job `static` (`ci-job-158844791994.log`): `check_requirement_ids.py "origin/main"`, `check-requirement-ids: passed (1 ids added, 13 refs compared)`.
- Tests fail on the previous code: `verify.md` claims 1, 3b, 4; CFM test: `evidence/cfm-missing-bundle.md`.
- `just requirements-update`: `coder/r1.md` item 17, `coder/r2.md` item 2.
- Review: chantier log, `r2 inspector approved at ea6babe`, then `r2 approved at ea6babe, committed as 442adef`. "Unchanged": the sorted lines of the commit's diff and of `scratch/inspector-diff-2.patch` are the same ("same lines").
- CI green: `gh pr checks 789` now: all pass, the others skipped.
- Known gaps: the three known issues of `SwRS-MDOKFSTUDIO-DELIV-048`, and the two red `just check` runs of the chantier notes and `verify.md` claim 7. No `UNVERIFIED` claim, no `before-after.md`, no accepted failed claim.
- Decisions: the three Human ones are `02-answers.md` 1, 4, 5, 6; the two Autonomous ones are the specification's decisions 9 and 10. No `issue:` line, no ticket to name.

Wording: Changes: "a 30-minute limit per test\n  file for the suites `just check` runs" -> "a 30-minute limit per test\n  file for the Node suites `just check` runs"
Wording: Test plan: "`just requirements-ids-check` passed." -> "`just requirements-ids-check` passed (CI `static` job)."
Wording: Test plan: "on the same files but two test and\n      runner corrections" -> "on the same files but two test and\n      runner corrections and the requirement's known issues"
