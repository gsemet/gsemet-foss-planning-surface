# CR-621 verify

Head: 96448e326f09291e750d35e9b0345c9b9dc2930d

Base: 230f888f (merge-base with origin/main). All judged at 96448e32 unless a claim says carried. Worktree is the CR worktree, clean. The previous round (NOT VERIFIED at 4e20706) is superseded.

## Previous findings (re-checked at 96448e32)
1. StRS-GFM-003 path keeps its three states: FIXED. `git show <rev>:requirements/tiers/strs/gfm/StRS-MDOKFSTUDIO-GFM-003.md`, headings and numbered steps of Main paths:
   base 230f888f: Path S1 steps 1,2,3; Path S2 steps 1,2,3. Head: Path S1 steps 1,2,3; Path S2 steps 1,2,3 (GFM-019, GFM-020 are cited under state 2 of S1 as sub-lines, not as states). The PR body now says "Its path S1 keeps its three states ... No state is added or removed", and lists the S2 step 1 text change and the scenario S2 title change. Matches the diff (`git diff 230f888f...HEAD -- .../StRS-MDOKFSTUDIO-GFM-003.md`).
2. Body count claim: FIXED. PR body now says "23 StRS and 93 SwRS read; 104 SwRS after the splits". Proof: file counts without `index.md` at base (`git ls-tree`) and head (`ls`): StRS 3+2+10+8 = 23 both sides; SwRS base 17+6+26+44 = 93, head 20+6+30+48 = 104; 11 files added under requirements/tiers/swrs (GFM-018..020, MYST-027..030, DIAG-045..048) by `git diff --diff-filter=A --name-only 230f888f...HEAD -- requirements`.
3. Review box cite: FIXED. `chantier log CR-621`: "r4 approved at 59ecfe6, committed as 96448e32", "r3 approved at 4e20706, committed as 59ecfe6", "r2 inspector approved at 0428c499...". The box reads "approved at 96448e3 (round 4, committed as 96448e3; the earlier passes at 4e20706)", consistent with the record.

## Evidence 1: wording script (judged 96448e32)
`uv run --no-sync --group requirements python scripts/check_requirement_wording.py requirements`: exit 0, "682 requirements checked, 598 warnings (advisory)"; `grep -cE 'tiers/(strs|swrs)/(gfm|markdown-extensions|myst|diagrams)/'` of its output: 0.
Base output (carried from 4e20706, base tree unchanged: work/scratch/wording-base.txt): "671 requirements checked, 683 warnings", 85 lines in the four scopes. `diff` of base and head outputs after removing the four scopes and the summary line: identical (598 outside lines both sides). PR claim "0 against 85, 598 lines at the head, identical outside" PROVEN.

## Evidence 2: requirements checks (judged 96448e32)
- `just requirements-lint`: "use case diagrams: 102 StRS checked, all parse (Mermaid 12.4.1)", exit 0.
- `just check-markers`: "15 companion file(s), 576 in-force SwRS marked, 12 files on the marker baseline"; scripts/marker-baseline.json not in `git diff --name-only 230f888f...HEAD`.
- `okfreq validate requirements --check-links --project-root .`: "682 requirements, 0 errors, 41 warnings" (41 W2 broken-link warnings, same count as at base, carried from 4e20706).
- `just requirements-ids-check`: "check-requirement-ids: passed (11 ids added, 68 refs compared)".
- `uv run --no-sync python -m pytest test/build/test_workflows.py -q`: 132 passed (includes the 15 to 20 assertion).
All PASS.

## Evidence 3: trace and markers (carried from 4e207067: reason below)
Carried claims: trace before/after (validation_tests and accepted identical; implemented/tested differ only on the 8 split originals and the 11 new ids; 4701 scenario markers both sides; split scenario markers followed to the new ids; marker lines retargeted or dropped only where the PR names them). Reason: `git diff --stat 4e207067..HEAD` touches only StRS-GFM-003.md (round 3), ci.yml, test_workflows.py and ci.guidelines.md (round 4): no marker line, no src, no other requirement file, so the trace is unchanged.

## Evidence 4: no behaviour change (judged 96448e32)
`git diff -U0 230f888f...HEAD -- src test docs scripts skills .agents package.json justfile .github`, `@implements_req|@tests_req` lines removed: what is left is the 4 `timeout-minutes` 15 -> 20 in ci.yml, rule 11 text in ci.guidelines.md, `assert job["timeout-minutes"] == 20` in test_workflows.py, docs/security-evidence.md citation DIAG-016 -> DIAG-048 (2 lines), 4 JSDoc/test-header comment lines (DIAG-001 S8/S9 -> DIAG-045 S1/S2). No runtime code, assertion (apart from the timeout one), test title or script changed. PR claim "no runtime code change" PROVEN. Only the 4 `visual` jobs changed in ci.yml (lines 203, 270, 324, 378); the others keep their value (diff of 59ecfe6b..HEAD, 3 files, 6+/6-).

## Evidence 5: approved StRS and splits
- GFM-003, MDEXT-001, DIAG-001, DIAG-002 old/new texts in the PR: compared to the diff of GFM-003 (title, description, scenario S2 title, Main path S1/S2, derived_by) and read earlier for the three others (carried from 4e207067; those files unchanged since: `git diff 4e207067..HEAD --stat` lists only GFM-003 among requirements). The path S2 step 1 text change and the S2 title change are both in the PR. PROVEN.
- 8 splits, 11 new SwRS, table of the PR matches the diff (carried 4e207067; no change since).

## Evidence 6: CI (judged 96448e32)
`gh pr checks 715`: checks, embed, report, security, static, static-windows, viewer-graph, visual, visual-2 (11m26s), visual-3 (9m44s), visual-4 (15m8s), visual-scope all pass; perf, integration, acceptance, stress, pages, gallery, release* skipping (draft PR, heavy jobs not run). Driver note: "before push at 96448e3: pytest test/build workflow, visual_scope, ci_parts: pass (235)". No long gate configured; PR drafted with `off=[no long gate passed at 96448e3]`.
CI timeout bullet: PR says visual-4 was cancelled at 15 min in two attempts with no failing test and a healthy run takes 12 to 13.5 min: matches the log notes. visual-4 then passed in 15m8s at the new head (the 20 min was needed).
Note for the Driver, not a fail: rule 11 of ci.guidelines.md says "Never raise a timeout to make a slow or flaky run pass: find what waits". The raise follows CoS O-66/O-67 and a measured healthy run (15m8s at head, 12 to 13.5 min on main); the PR states it openly. The rule 11 text now reads "15 for the others except the four `visual` jobs (20, ...)". The owner may judge it at review.

## PR body claims
- Counts, 0 vs 85, 598 lines, table, splits, new ids, citations, markers, timeout bullet, the approved-StRS list: PROVEN above.
- Renders: sections, table, fold (`<details>`), no images.
- Review box: PROVEN (finding 3). Ticket: no `issue:` line.
- Unchecked boxes `- [ ] Verified at <sha7>` and `- [ ] CI green at <sha7>`: CI green at 96448e3 is recorded (Evidence 6): wording fault (below). "Verified" box is for after the verdict.
- No `**UNVERIFIED:**`, no `STALE` mark.

## Wording
Wording: Details / Test plan: "- [ ] CI green at `<sha7>`" -> "- [x] CI green at `96448e3`"
Wording: Details / Test plan: "- [ ] Verified at `<sha7>`" -> "- [x] Verified at `96448e3`"
Wording: Details / Test plan: "- [x] Review: approved at `96448e3` (round 4, committed as `96448e3`; the earlier passes at `4e20706`)" -> "- [x] Review: approved at `96448e3`"
Wording: Details / Test plan: "(carried to `59ecfe6`: only the requirement GFM-003 changed after it, no marker)" -> "(carried to `96448e3`: after it only the requirement GFM-003 and the CI timeout files changed, no marker)"

VERIFIED
