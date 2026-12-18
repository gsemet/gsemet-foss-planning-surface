# Verify CR-628 (PR 740), full pass

Result: VERIFIED. Rules-only delivery (A-38 / O-120): no removal, no R0/R1 run, no mutation figure claimed or needed.
Head: 3d5a93a948f410dff2ddb65230142388d208fac2
Failed claims: none
UNVERIFIED claims: none (the campaign's mutation figures do not exist and are not claimed; the PR body lists the local `unit` stall as UNVERIFIED, the forge checks at the head are green, claim 5)
open: none
Wording: 1, in this file (below)

## 1. The diff holds exactly the three edits and nothing else (head 3d5a93a)

Command: `git diff --stat origin/main...HEAD` (origin/main = 44acb957, the merge base; one commit 3d5a93a9)

```text
 CONTRIBUTING.md            | 9 +++++++++
 scripts/stryker.config.mjs | 3 +++
 2 files changed, 12 insertions(+)
```

`git diff origin/main...HEAD --name-only | grep -c '^src/\|^test/'` -> `0`. The three edits: (a) `dryRunTimeoutMinutes: 15` + comment in
`scripts/stryker.config.mjs`; (b) one line under "Mutation testing of src/core" in CONTRIBUTING.md (idle machine, 15 minutes);
(c) in "Rules of a pruning campaign", the Q4 paragraph and the timeouts paragraph. No `src/`, `test/`, `requirements/` or other file.
The A-38 scope (O-120 in `chantier log CR-628`: improvements 1, 2 and 5 only; 3, 4, 6 follow-ups) is respected: no coverage target, no reset target.

## 2. The Stryker config loads and reports 15 (head 3d5a93a)

Command: `node -e 'import("./scripts/stryker.config.mjs").then(m=>console.log("dryRunTimeoutMinutes", m.default.dryRunTimeoutMinutes, typeof ...))'` in the worktree.
Output: `dryRunTimeoutMinutes 15 number`.
Also `scripts/stryker.others.config.mjs` (imports and extends the core config): same command -> `others dryRunTimeoutMinutes 15`, so both phases inherit it.
The comment's claim "executes every `test/core` file, whatever the sample" matches the config: `nodeTest.include` is `out/test/core/**/*.test.js` and does not depend on the sample (only `mutate` does).

## 3. CONTRIBUTING wording matches plan section 8 items 1, 2 and 5 (`work/pruning-plan.md`, head 3d5a93a)

- Item 1 (config line + "otherwise idle machine" line): CONTRIBUTING line "Run `just mutation-core` on an otherwise idle machine: ... limit is 15 minutes (`dryRunTimeoutMinutes`)" + the config line. Matches.
- Item 2 (Q4, owner/CoS answer of 2026-12-15 in `02-answers.md`: judge in the sub-folder, then run the files of the other sub-folders the candidates reach before any removal): the new paragraph says exactly that, and adds "keep the candidate if it kills a mutant there". Matches the answer and the spec's recommended text.
- Item 5 (a test that reaches a timed-out mutant is kept): "A test that reaches a mutant the report counts as timed out stays: the timeout holds the score". Matches.
- Items 3, 4, 6 are not in the diff, as decided.
Note (not a fault): the Q4 paragraph names "test files ... that import the candidate's modules" and then passes `"<files>"` to `just mutation-core`, whose sample is source files; the parenthesis "(the source files those tests reach)" makes it readable.

## 4. pr-body.md claims match the diff and do not overclaim (head 3d5a93a)

Command: `gh pr view 740 --json title,isDraft,headRefOid,body`; the posted body saved under `work/scratch/pr740-body.md` is identical to `work/pr-body.md` (`diff` -> `body_identical`); `headRefOid` = 3d5a93a948f410dff2ddb65230142388d208fac2; draft: true.
- Summary, Deliverables table, Changes: each item is in the diff (claim 1) and nothing in the diff is left unmentioned.
- "It removes no test and runs no long measurement" and Known gaps (no removal, no before/after figure, follow-ups 3, 4, 6): true and matches A-38 / O-120.
- Test plan: "Local gates at 3d5a93a: just check ... every step passed except unit, which stalled" matches the Driver note `before first push at 3d5a93a9: just check: pass for every step except unit` (`chantier log CR-628`); "the Stryker config loads with the new option": proved in claim 2. The unfinished `unit` step is declared as `**UNVERIFIED:**` in Known gaps (CI covers it, claim 5).
- Review box unchecked, no approval claimed. No `STALE` mark, no invented decision, no `issue:` ticket needed (none in the CR).
- No image in the PR. Internal references are only in the Internal references section.

## 5. CI at the head (head 3d5a93a)

Command: `gh pr checks 740`: `checks` pass, `embed` pass, `security` pass, `static` pass, `static-windows` pass, `viewer-graph` pass, `visual-scope` pass; `pages`, `integration`, `acceptance`, `gallery`, `perf`, `release*`, `report`, `stress`, `tag-release`, `toc-loop`, `visual`..`visual-4` skipping (by scope). The CR changes no check's coverage.

## 6. `just check-markers` and `just format` (head 3d5a93a, worktree clean before and after)

- `just check-markers` -> `check-markers: 15 companion file(s), 617 in-force SwRS marked, 12 files on the marker baseline`, exit 0.
- `just format` rewrites the justfile (`just --unstable --fmt`); to avoid any write I ran `just --unstable --fmt --check`: no output, exit 0 (justfile already formatted). `git status --short`: empty afterwards.
- No background task started.

## Wording

Wording: Test plan: "- [ ] CI green" -> "- [x] CI green" (proof recorded in claim 5: `gh pr checks 740` at 3d5a93a)
