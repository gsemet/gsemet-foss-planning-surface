# Description pass, PR 563

Head: add0b037d023d832abdfdb4940dc1cac30ce20ef (gh pr view 563: headRefOid equal; draft, open)
Title: "docs: six retouches to the published site pages" (no internal reference).

Checked, ok:
- Sections follow .github/PULL_REQUEST_TEMPLATE.md: Summary, Deliverables (Mermaid flowchart beside its sentence), Changes, Impacts, Blast radius (Grade: 1, explained), Test plan (six boxes, all ticked), Autonomous decisions, Known gaps, Internal references (last; "CR-531 site, batch 11." only there).
- Impacts: 10 rows, 20 images as ![alt](https://github.com/user-attachments/assets/...). Each URL downloaded: HTTP 200 image/png, and its sha256 equals the matching file of work/verifier/evidence (S1, S2, S3, S4a, S4b, S5, S6, S7, S8, S9, before and after, in that row order); the row texts match before-after.md.
- Test plan, new tests / requirements / changelog / `just check`, `ci-viewer-graph`, `release-notes-check` at add0b03 / CI green: each matches verify.md (AC1/4/5, AC7, AC8, AC9, "7 pass; 5 fail at base; 33 tests, 10 fail at base").

Failed:
1. Internal reference in the body text: the Test plan "Review" box says "inspector approved the round at fb425d0 ..." (guideline: no agent roles, no round numbers outside "Internal references"). Say "review approved" with the SHAs, or move the roles to Internal references.
2. Known gaps says "None known." but verify.md (AC9) records `just preflight` as not run by the Verifier at the head, and the Test plan claims "`just preflight` ... passed at fb425d0": verify.md holds no proof of it (it relies on CI static / static-windows and `just check`). The gap (preflight not run at add0b03, only at fb425d0; heavy jobs integration / acceptance / stress not run on the PR) must be listed under Known gaps, or the Test plan line must cite only what verify.md proves.

Notes (not failed): the body names requirement ids and scenario ids (CORE-069 S5, S7, ...); they are repo requirement ids, kept. The body has no trailing Claude Code attribution line.
