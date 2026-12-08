# CR-553 verification, PR 633

Head: 080168c22aa4146d45d2cd9e6657125cf99a811e

Judged: diff `origin/main` (0577cefc) `..080168c` (one commit, 18 files). PR 633 head `080168c`,
forge base `main`, draft, mergeable, body last updated 2026-12-08T00:46:37Z. Worktree clean; no code
edited. Previous judgment: 9112ec4, NOT VERIFIED on the PR body only (D1, D2).

Move judged: 9112ec4..080168c, a rebase from a6209bf6 to 0577cefc with a resolved conflict.
`git range-diff a6209bf6..9112ec4 0577cefc..080168c`: only context lines differ (justfile, log.md,
hangWatchdog.test.ts imports, run-tests.ts imports). `git diff --quiet 9112ec4 080168c` on the suite,
the diagnostics, `reverseMigrationFiles`, `stressPlan`, `trustedParts`, `hangWatchdog.ts` and two of
their build tests: exit 0 (unchanged).

Paths below: `gates/`, `verifier/`, `scratch/` are under `work/`; `evidence/` is the CR folder's.
All claims are judged at `080168c` unless one says otherwise.

## Host matrix, cell 1: Linux CI (proof of record)

Job logs fetched from the forge with `gh api repos/.../actions/jobs/<id>/logs` into
`scratch/verifier-r080168c/`, judged by `verifier/judge-ci-logs-080168c.py`.

### L1. 30 consecutive green rounds in `stress (1)`, step green (080168c) - PROVED
Command: `gh run view 47953100897 --json headSha,conclusion,attempt,jobs`; job 147096052027.
Output: `sha=080168c2... completed/success event=workflow_dispatch attempt=1`; step `Run the stress
rounds=success (194s)`; `STUDIO_STRESS_REPEAT: 30`, `STUDIO_STRESS_SCENARIOS: reverse-migration`,
`STUDIO_STRESS_SHARD: 1`; PASS rounds are exactly 1..30 (5204 to 6284 ms); 30 end-state lines `holds
the end state | holds the end state`; 0 failure lines; `ci-stress: passed (30 rounds, shard 1)`.
Job 147096052592 (`stress (2)`): `stress: no reverse-migration round was asked for in this job`.

### L2. The evidence excerpt matches the forge log (080168c) - PROVED
Command: line comparison of `evidence/ci-47953100897-stress1-30-rounds.log` with that job log.
Output: `excerpt lines 91 not in forge log 0`.

### L3. Default heavy run: `integration (3)` green with the reverse-migration launch (080168c) - PROVED
Command: run 47953114833 (`sha=080168c2... success attempt=1`), job 147096099324.
Output: `just ci-integration "3"=success`; `STEP start: reverse-migration-suite`, `... holds the end
state | holds the end state`, `STEP done: reverse-migration-suite (1767 ms)`, `ci-integration: passed`.

### L4. Default heavy run: no reverse-migration round in either stress shard (080168c) - PROVED
Command: jobs 147096099119 and 147096099159.
Output: `STUDIO_STRESS_SCENARIOS:` empty; `grep -c 'reverse-migration round [0-9]'` = 0 in both; each
prints `stress: no reverse-migration round was asked for in this job`, then `ci-stress: passed (11
rounds, shard 1)` / `(11 rounds, shard 2)`.

### L5. PR checks (080168c) - PROVED
Command: `gh pr checks 633`, `gh run view 47953068411`.
Output: `sha=080168c2... completed/success event=pull_request`; `checks`, `static`, `static-windows`,
`security`, `viewer-graph`, `visual*`, `report` pass; heavy jobs skipped on a pull request. `static`
and `static-windows` logs end `ci-static: passed`.

## Host matrix, cell 2: Windows local, real flow

Built at the head (`npm run compile`, `npm run bundle`), `STUDIO_VSCODE_EXECUTABLE` = installed VS Code.

### W1. `run-tests.js --reverse-migration-only` passes (080168c) - PROVED
Command: `node out/test/integration/run-tests.js --reverse-migration-only`
(`verifier/local-reverse-migration-only-080168c.log`, 01:50:29 to 01:50:34).
Output: `... holds the end state | holds the end state`, `STEP done: reverse-migration-suite (948 ms)`,
`Exit code: 0`, `exit 0`. This run overlapped another change's window (see Notes).

### W2. On-demand rounds through the recipe, 15 (at least 11 asked) (080168c) - PROVED
Command: `STUDIO_STRESS_SCENARIOS=reverse-migration just ci-stress 15 1`
(`verifier/local-ci-stress-15-rounds-080168c.log`, 01:56:15 to 01:57:27, no other runner at the start).
Output: `no scenario of the trusted window was asked for`, same for untrusted; 15 PASS rounds, 1/15 to
15/15; 15 end-state lines hold the end state; `ci-stress: passed (15 rounds, shard 1)`, `exit 0`.

## The conflict: both intents kept

### M1. The CR's additions and main's changes are both there (080168c) - PROVED
Command: `git diff 0577cefc..080168c` on run-tests.ts, justfile, the two build tests, log.md,
CONTRIBUTING.md, docs/how-we-test.md; `git grep` for conflict markers and `needsPs`.
Output: the only lines removed from main are the ones the CR replaces; main's `fixtureRoot`,
`trustedWorkspaceDefinition`, `vscodeCachePath` stay in the runner; no marker; no `needsPs` left
(main removed it); log.md holds the CR-560 and CR-553 entries under 2026-12-07.

### M2. The build tests of both sides pass (080168c) - PROVED
Command: `node --test out/test/build/{stressPlan,runnerArgs,hangWatchdog,reverseMigrationFiles}.test.js
out/test/site/runIsolation.test.js`
Output: `tests 69, pass 69, fail 0, skipped 0`.

### M3. The runner options and recipes main has still work (080168c) - PROVED
Command: `node -e` calling `parseRunnerArgs` for each option; `just --list`; `just --dry-run perf-kpi`.
Output: all, `--trusted-only`, `--untrusted-only`, `--scroll-only`, `--reload-only`,
`--reverse-migration-only`, `--part 3`, `--acceptance-only`, `--perf-only --launch 2` parse to their
mode; `perf-kpi` listed and runs `just ci-perf compare`. On Linux CI at 080168c, runs 47953100897 and
47953114833: `integration (1..3)`, `acceptance (trust-security)`, `perf`, `stress (1..2)` success.
I opened no trusted, perf or acceptance window on Windows.

## The specification at this head

### S1. No change in `src/`, no release note (080168c) - PROVED
Command: `git diff --name-only 0577cefc..080168c -- src package.json package-lock.json docs/releases-notes`
Output: 0 files. `CHANGELOG.md`: 0 files.

### R1. The name is accepted and listed on an unknown name (080168c) - PROVED
Command: runner with `STUDIO_STRESS_SCENARIOS=reverse-migraton`, `--reverse-migration-only` and
`--trusted-only`. Output: both `Unknown stress scenario(s) reverse-migraton; available: ...,
preview-group-lock, reverse-migration`, exit 1.

### R2. Absent from the default plan; none in shard 2 (080168c) - PROVED
Command: same runner, no scenario named, shard 1; then `reverse-migration`, shard 2.
Output: both `stress: no reverse-migration round was asked for in this job`, exit 0.

### R4. No deadline, budget or timeout raised (080168c) - PROVED
Command: `git diff -U0 0577cefc..080168c -- .github justfile test` filtered for timeout, `_MS`, budget
and retry lines. Output: no `timeout-minutes`, `continue-on-error` or retry line; `hangWatchdog.ts` has
0 removed lines; `MIGRATION_TIMEOUT_MS = 30_000`, `LATE_STATE_WATCH_MS = 10_000` as before.

### R5. CI file, CI guidelines and requirement note (080168c) - PROVED
Command: `git diff 0577cefc..080168c` on ci.yml, ci.guidelines.md, LIFE-195.
Output: ci.yml changes only the `stress_scenarios` description and the comment above `stress`; the two
exceptions in the guidelines; verification notes only in LIFE-195.

### S2. A partial or empty file, or a partial configuration, never ends the wait
carried from 9112ec4: the suite and its shared files are byte-identical at 080168c, and the base move
changes nothing the stand-in host proof runs (`verifier/fakehost-wait-cases.log`). Its build test
(every cut length) passes again at 080168c (M2). PROVED.

### S3. A failure prints both files and the inspect values
carried from 9112ec4: suite and diagnostics unchanged
(`verifier/local-forced-failure-readonly-workspace.log`). PROVED.

### R3. Rounds are named and the run stops at the first red one
carried from 9112ec4: `runReverseMigrationRound` and the launch list are unchanged
(`verifier/local-first-red-round-stops.log`: 2/3 failed, no round 3). Naming seen again in L1, W2. PROVED.

### C1. Red on the old wait before the fix
carried from 9112ec4: it is the "before", run on the round 1 tree over a6209bf6
(`evidence/reverse-migration-red-round-r1.log`). Rechecked count in
`gates/reverse-migration-rounds-old-wait-r1.log`: 28 PASS, `round 29/30 failed`. PROVED.

## Gates

- `chantier handoff CR-553`: no long gate configured ("none in chantier.yaml"); I ran none.
- `just preflight` at the head (`gates/preflight-080168c2.log`; its first line is the `rm -rf` of
  `clean`, line 200 names the SHA): `security-scan: passed for commit 080168c2...`, `check: passed`,
  `ci-static: passed`, `ci-security: passed`; Windows skips the other stages.
- Counts, worktree `out/reports/check/`: unit `pass 6044, fail 0, skipped 4`; security `pass 116`;
  release tests `622 passed`.
- `conflict-resolver/check-080168c2.log` ends `unit FAILED` with `unit.log: No such file`: its output
  folder was removed under it (same minute as preflight's `clean`; inferred). Unit passes in the
  preflight and in CI at this head. The PR claims nothing from that log.

## PR description

Command: `gh pr view 633 --json body` (equals `work/pr-body.md` but for a final newline); the forge's
HTML. Output: Summary, Deliverables, Changes, Impacts, Blast radius, Test plan, Autonomous decisions,
Known gaps present; mermaid block and table render; no image, no STALE or UNVERIFIED mark, no internal
reference. Project template order kept; no Human decisions (the answers are not the owner's own).

Statements checked: summary, mermaid, table and Changes against the diff (M1, S1, R5); "No visual
change" (no `src/`); preflight counts (Gates); `requirements-lint` at 080168c (preflight); CI items
(L1, L3, L4, L5); "in all 30 the files already held the end state" (L1); review at 080168c
(`chantier log CR-553`: `move 9112ec4..080168c (conflict) inspector approved at 080168c2...`);
approval before the rebase (log: `r2 approved at a6209bf6..., committed as 9112ec4`); 60 of 60
(`gates/reverse-migration-rounds-r2.log`: 60 PASS, 0 failures, 60 end-state lines); round 29 of 30
(C1); headroom figures (carried from 9112ec4: main run 47705919515; at 080168c 423 s against 486 s,
launches 5 to 6 s); Known gaps (C1: the CI red holds no file text).

### D1. Proofs in the Test plan name their SHA or say they are from before - PROVED
Gates, build tests, lint, review of the resolution and CI name 080168c. The older proofs say so:
`requirements-update` and the 60 launches "before the rebase", the old wait's red "Before the fix",
the first approval "before the rebase". Those four name no SHA: the three runs were on uncommitted
trees, and the commit made from them (9112ec4) is no longer in the branch. None is presented as
holding at the head; the behaviour they support is proved again at 080168c (L1, W2).

### D2. Where "files saved before VS Code reports" was observed - PROVED
Body: "is what was observed, on Windows and in Linux CI, not something VS Code guarantees". Matches L1,
L3 (Linux), W1, W2 and the 60 launches (Windows).

## Notes for the Driver

- Overlap of test windows, against the project's local-worktree rule: the CR-562 verification was
  running a series of `--trusted-only` windows (worktree `verify-562-head`). I saw none at 01:50:17 and
  started W1 at 01:50:29; theirs (tag 8feae4c9) had started at 01:50:18. Its log
  (`verify-white.log`, ended 01:50:45) shows `Exit code: 0`. I then waited until no runner had been
  seen for 90 s (01:54:38 to 01:56:09) before W2; none was live at 01:57:32. Steering may want to
  serialise window tests across the batch.
- I stopped no process and started no background task. None of my test processes or temp run folders
  (tags 12de8879, 4f22f3b1, b5ce199b, ffda7aaa) is left.

VERIFIED

---

## Description pass (080168c22aa4146d45d2cd9e6657125cf99a811e)

Only the posted description was judged. No test and no app window was run; the proofs above are
unchanged and are the ones this pass relies on.

### P1. The body judged is the one the full judgment read (080168c) - PROVED
Command: `gh api graphql` (pullRequest 633: lastEditedAt, headRefOid); `git rev-parse HEAD`.
Output: `lastEditedAt 2026-12-08T00:46:37Z` (before the verdict of 00:59:56Z), `headRefOid` and worktree
HEAD both `080168c22aa4...`.

### P2. It renders (080168c) - PROVED
Command: `gh api repos/gsemet/markdown-okf-schema-studio/pulls/633 -H "Accept: application/vnd.github.html+json"`.
Output: eight `h2` sections, a mermaid container, one table, six checked boxes, commit links on
`080168c`; no image. The diagram was read as source, not looked at drawn. Cosmetic, not failing: under
"CI green" the three runs show as lines starting with a literal "- ", not as a nested list.

### P3. It matches the diff and the rules (080168c) - PROVED
Command: `git diff --stat 0577cefc..080168c`; `.github/PULL_REQUEST_TEMPLATE.md`;
`pull-request.guidelines.md`; `chantier log CR-553`.
Output: 18 files, none under `src/`, covered by Changes, Impacts and Test plan. The project template's
six sections are in order (no fold asked), then Autonomous decisions and Known gaps. No `issue:` line,
no STALE or UNVERIFIED mark, no internal reference, no role as doer. No `before-after.md`, so no
uncaptured pair to list. Review box: log has `move 9112ec4..080168c (conflict) inspector approved at
080168c22aa4...` and `r2 approved at a6209bf6..., committed as 9112ec4`.

### P4. Proofs name their SHA (080168c) - PROVED
Each Test plan item that offers a proof for the head names `080168c`. The history inside them ("before
the rebase", "Before the fix") names no SHA and is not offered as holding at the head (D1 above).
`gh pr checks 633`: every check pass or skipping, run 47953068411.

VERIFIED
