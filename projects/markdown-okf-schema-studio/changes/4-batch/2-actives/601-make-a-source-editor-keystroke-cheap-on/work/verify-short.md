# Short pass CR-601 (PR 693)

Head: 8b9e5f7a4d44874a72696f78980bf9c7cdb9c477

Previous full pass: `work/verify.md`, VERIFIED at 6d6a8df34dfc5a1561a56c4020134d1d48651783 (E1, E3, E5, code claims carried: no code changed since). No real-host measure and no code experiment rerun, as asked.

## 1. The commit above 6d6a8df touches CHANGELOG.md alone (judged at 8b9e5f7a)

`git diff 6d6a8df 8b9e5f7 --stat` ->
```
 CHANGELOG.md | 1 file changed, 1 insertion(+), 1 deletion(-)
```
The one changed line (Unreleased, CR-601): `PR #TBD; figures to fill in ...: TBD ms before, TBD ms after` -> `PR #693; 500 kB: 874.6 ms before, 799.8 ms after; 2 MB: 2791.7 ms before, 2572.3 ms after`. `grep TBD CHANGELOG.md` at the head: no match. Worktree clean. The PR number matches `gh pr view 693` (headRefOid 8b9e5f7a4d44...). Result: PASS.

## 2. Changelog figures match the E5 evidence (judged at 8b9e5f7a)

`grep` on `work/verifier/evidence/` summaries (24 samples each, "keystroke in source editor to preview" row):
- 500 kB before 874.6: `summary-20261212-072224-dd673991.md:17`; after 799.8: `summary-r2-mixed-6d6a8df3.md:17`
- 2 MB before 2791.7: `summary-20261212-072224-dd673991.md:49`; after 2572.3: `summary-r2-mixed-6d6a8df3.md:49`
Same figures in `work/verify.md` E5 table (lines 16-17). Result: PASS.

## 3. The posted PR description (judged at 8b9e5f7a)

`gh pr view 693 --json body,headRefOid`: headRefOid 8b9e5f7a4d44874a72696f78980bf9c7cdb9c477 (draft, open).
- No `TBD`, no `STALE`, no `UNVERIFIED` in the body. Renders (headings, mermaid block, table, details fold).
- Figures: 874.6 -> 799.8 (500 kB), 2791.7 -> 2572.3 (2 MB), 1125.3 -> 970.7 (math), p95 1007.6/838.8, 2888.6/2842.2, 1230.0/1050.3: all equal to `verify.md` lines 16-18 and the summaries above. The changelog line of the body ("`#693` and the 500 kB and 2 MB medians") matches the diff above.
- Known gaps (frontmatter refresh parses, JAR engine, bare empty attributes, remaining parses) match `verify.md` (parse counts, 29 % profile, E1 byte equality) and none depends on the changelog; the changelog now carries the figures and PR number, so the old gap "changelog TBD" is gone and the body does not list it.
- Test plan boxes: "Local gates at 8b9e5f7: just check pass" = Driver note `r4 approved at 6d6a8df3, committed as 8b9e5f7a; just check pass (coder)`; Review box = notes `r4 inspector approved at 6d6a8df3 (uncommitted changelog diff on top)` and `committed as 8b9e5f7a` in `chantier log CR-601`; Verified at 6d6a8df, the commit above only changes CHANGELOG.md (claim 1); CI at 8b9e5f7: `gh pr checks 693` all pass (heavy jobs skipping on a PR), heavy run 48952827953 at 6d6a8df pass (note in the log).
- Decisions: Autonomous and Human decisions match the spec record carried in `verify.md`. Internal references: only in the section meant for them (CR-601, batch-14). No issue ticket expected.
Result: PASS.

Wording: 0.

VERIFIED
