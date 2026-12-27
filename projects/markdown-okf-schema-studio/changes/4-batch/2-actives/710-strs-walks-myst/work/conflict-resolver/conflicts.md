# CR-710 rebase on origin/main (1b846272)
result: rebased, 2 commits (ec4f6295 fix, c85abb2a test), messages unchanged, tree clean, nothing pushed
gate: `just check` at c85abb2a: passed, exit 0 (unit 9041 tests, 0 fail, 29 skipped, 16 todo)
extra: `npm run bundle` then `npm run test:walks` (STUDIO_REQUIRE_CHROMIUM=1): 46 pass, 0 fail
not run: the real VS Code acceptance shards; the `myst` shard has no CI duration under main's 5/3 minute limits
open: none

## 1. CHANGELOG.md, Unreleased (commit 1)
Kept both: the five CR-710 lines above main's CR-703 line (newest first).

## 2. .github/workflows/ci.yml, job `acceptance` limits (commit 2)
Main's measured limits and comment win: job 5, test step 3. The branch's 30/20 and its comment are dropped.
The step's comment and `timeout-minutes: 20` had applied without a conflict marker (main did not touch those lines);
both are restored to main's text (5 minutes, 3).
Reference: `myst.acceptance` alone took 43 to 50 s locally (coder r1 to r3); the slowest shard main measured has an 89 s test step.

## 3. .github/workflows/ci.yml, matrix
`[rendering-core, myst, lifecycle-sync, trust-security]`, the order of test/shared/e2eGroups.ts.

## 4. docs/how-we-test.md, "Groups with acceptance files"
Same four groups in the same order. Both sides' paragraphs about their shard were merged by git and are kept.

## 5. requirements/guidelines/project.guidelines.md, shards with an acceptance file
Same four groups in the same order.

## Without conflict
- test/walks/bench.ts: main's pageServer.ts extraction and the branch's `saveFile`, `documentChanges` and
  diagnostics start/stop merged; main's bench offers no helper that doubles them.
- requirements/tiers/log.md: one `## 2026-12-27` heading; `just requirements-update` changed no file.
