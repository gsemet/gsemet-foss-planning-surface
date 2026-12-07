# CR-553 verification, PR 633

Head: 9112ec49cc7cdb95682b97bc8cd81f288b830c30

Judged: diff `origin/main..9112ec4` (one commit, 18 files). PR head `9112ec49`, forge base `main`,
body as last updated 2026-12-07T07:05:09Z. Worktree clean; no code edited.

Result in one line: every behaviour claim of the specification is proved at the head, on both cells
of the host matrix. The posted PR description fails two checks (claims D1 and D2). Both are fixed by
editing the body only.

Paths below: `gates/`, `verifier/`, `scratch/` are under `work/`; `evidence/` is the CR folder's.
All claims are judged at `9112ec4` unless one says otherwise.

## Host matrix, cell 1: Linux CI (proof of record)

### L1. 30 consecutive green rounds in `stress (1)`, step green (9112ec4) - PROVED
Command: `gh run view 47766554913 --json headSha,conclusion,attempt,jobs`; `gh api --allow-escape-sequences
repos/.../actions/jobs/146452955771/logs` (saved in `scratch/artifacts-47766554913/verifier-stress1.log`);
`gh api .../actions/jobs/<id>` for the step results.
Output: `sha=9112ec49... completed/success event=workflow_dispatch attempt=1`; `stress (1) job=success:
Run the stress rounds=success`; PASS rounds in the log are exactly 1..30; last lines
`PASS reverse-migration round 30/30 (3774 ms)`, `ci-stress: passed (30 rounds, shard 1)`; no
`round k/30 failed`, `STEP failed`, `ci-stress: FAILED` or diagnostics line; 30 of 30 end-state lines
read `holds the end state | holds the end state`.

### L2. The evidence excerpt matches the forge log (9112ec4) - PROVED
Command: line comparison of `evidence/ci-47766554913-stress1-30-rounds.log` with the downloaded log.
Output: `excerpt lines 91 missing from forge log 0`; `excerpt == all matching forge lines: True`.

### L3. Default heavy run: `integration (3)` green with the reverse-migration launch (9112ec4) - PROVED
Command: job log 146452968759 of run 47766559054.
Output: `just ci-integration "3"` step success; `STEP start: reverse-migration-suite`,
`... holds the end state | holds the end state`, `STEP done: reverse-migration-suite (1627 ms)`.

### L4. Default heavy run: no reverse-migration round in either stress shard (9112ec4) - PROVED
Command: job logs 146452968707 and 146452968672 of run 47766559054.
Output: each has one line naming a round, `stress: no reverse-migration round was asked for in this job`,
then `ci-stress: passed (11 rounds, shard 1)` / `(11 rounds, shard 2)`. In the narrowed run,
`stress (2)` prints the same line (rounds stay in shard 1).

### L5. PR checks (9112ec4) - PROVED
Command: `gh run view 47766532759`, `gh pr checks 633`.
Output: `sha=9112ec49... completed/success event=pull_request`; `checks`, `static`, `static-windows`,
`security`, `viewer-graph`, `visual*`, `report` pass; the heavy jobs are skipped on a pull request.
`static` log: `check: requirements-lint passed`, `check: check-markers passed`, `ci-static: passed`.

## Host matrix, cell 2: Windows local, real flow

Built at the head (`npm run compile && npm run bundle`), `STUDIO_VSCODE_EXECUTABLE` = installed VS Code.

### W1. `run-tests.js --reverse-migration-only` passes (9112ec4) - PROVED
Command: `node out/test/integration/run-tests.js --reverse-migration-only`
(`verifier/local-reverse-migration-only.log`).
Output: `STEP done: reverse-migration-suite (2160 ms)`, `holds the end state | holds the end state`,
`Exit code: 0`, `exit 0`.

### W2. On-demand rounds pass, 15 (at least 11 asked), through the recipe (9112ec4) - PROVED
Command: `STUDIO_STRESS_SCENARIOS=reverse-migration just ci-stress 15 1`
(`verifier/local-ci-stress-15-rounds.log`).
Output: both other windows say `no scenario of the ... window was asked for`; `PASS reverse-migration
round 1/15` to `15/15`; 15 end-state lines hold the end state; `ci-stress: passed (15 rounds, shard 1)`,
`exit 0`.

## Specification section 2: the fix

### S1. No change in `src/` (9112ec4) - PROVED
Command: `git diff --name-only origin/main..9112ec4 -- src package.json package-lock.json docs/releases-notes`
Output: 0 files.

### S2. A partial or empty settings file never ends the wait; nor does a partial configuration (9112ec4) - PROVED
Command: the compiled, unedited suite run against a stand-in `vscode` module (inline `node -`), five
cases (`verifier/fakehost-wait-cases.log`).
Output:
- inspect at end state, workspace file empty: FAILED after the 30 s bound, `Timed out waiting for both
  files to parse and hold the association and no retired key` (failure at +30026 ms);
- same with a cut workspace file: same failure (+30072 ms);
- files complete, inspect lacks the workspace association: `Timed out waiting for VS Code to report the
  migrated settings in both scopes`;
- files complete, one retired workspace value left in inspect: same failure;
- inspect at end state, file empty then saved 700 ms later: `PASSED after 774 ms`.
Command: `node --test out/test/build/{stressPlan,runnerArgs,hangWatchdog,reverseMigrationFiles}.test.js`
Output: `tests 55, pass 51, fail 0, skipped 4`, including `an empty or cut settings file is never the end
state and never throws` (every cut length of both file shapes).

### S3. A failure prints both files and the inspect values (9112ec4) - PROVED, in a real window
Command: real launcher and real window, the run's seeded `.code-workspace` file made read-only before VS
Code writes it, no code edited (`verifier/local-forced-failure-readonly-workspace.log`).
Output: `diagnostics: failed at +30244 ms: Timed out waiting for VS Code to report the migrated settings
in both scopes.`; `at the failure, user settings file: ...`; `at the failure, workspace file: ...`;
`at the failure, inspect: {...}` with global and workspace values of the association and both retired
keys; `end state in inspect: not reached within 10000 ms; in both files: not reached`; extension log
`Could not restore the *.md editor association in the workspace settings`; runner exit 1, no run folder
left. The user half had migrated: that partial state did not end the wait.

## Specification section 3: the repetition

### R1. The name is accepted and listed on an unknown name (9112ec4) - PROVED
Command: `STUDIO_REAL_INPUT_SCENARIO=stress STUDIO_STRESS_SCENARIOS=reverse-migraton node
out/test/integration/run-tests.js --reverse-migration-only` (and `--trusted-only`).
Output: both `Unknown stress scenario(s) reverse-migraton; available: frontmatter-rename, ...,
preview-group-lock, reverse-migration`, exit 1, before any window. Accepted: W2 and L1.

### R2. Absent from the default plan; none in shard 2 (9112ec4) - PROVED
Command: same runner, no `STUDIO_STRESS_SCENARIOS`; then `reverse-migration` with shard 2.
Output: both `stress: no reverse-migration round was asked for in this job`, exit 0. CI: L4.

### R3. Rounds are named and the run stops at the first red one (9112ec4) - PROVED
Command: three rounds through the real launcher, second round's workspace file read-only
(`verifier/local-first-red-round-stops.log`).
Output: `PASS reverse-migration round 1/3`; `reverse-migration round 2/3`; diagnostics;
`Error: reverse-migration round 2/3 failed`; `runner exit 1, windows seeded 2` (no round 3).

### R4. No deadline, budget or timeout raised (9112ec4) - PROVED
Command: `git diff -U0 origin/main..9112ec4 -- .github justfile test` filtered for timeout, `_MS`, budget
and retry lines; `node -e` on the compiled `hangWatchdog.js`.
Output: no `timeout-minutes`, `continue-on-error` or retry line; `hangWatchdog.ts` has 0 removed lines;
the old 30 000 ms wait becomes `MIGRATION_TIMEOUT_MS = 30_000` (one shared bound); the only new duration
is the 10 000 ms look after a failure; `round deadline 900000 integration job deadline 900000 step budget
120000`.

### R5. CI file, docs, comment and requirement note (9112ec4) - PROVED
Command: `git diff origin/main..9112ec4`.
Output: `ci.yml` changes only the `stress_scenarios` description and the comment above `stress` (no new
job or step); the comment on `STRESS_ON_DEMAND_LAUNCHES` names run 47306965721 and the dispatch;
`docs/how-we-test.md` (section and table row), `CONTRIBUTING.md`, `ci.guidelines.md` rules 11 and 12,
`justfile`; LIFE-195 verification notes and a 2026-12-07 log entry, description and scenarios unchanged.

## Specification section 1: root cause

### C1. Red on the old wait before the fix (run on the round 1 tree over a6209bf, carried: it is the "before") - PROVED
Command: line comparison of `evidence/reverse-migration-red-round-r1.log` with
`gates/reverse-migration-rounds-old-wait-r1.log`, and a read of the excerpt.
Output: `excerpt lines not in raw: 0 of 49`; 28 PASS rounds then `round 29/30 failed`;
`workspace file: the association is written` (the old assertion, gone at the head); `at the failure,
workspace file: ""`; inspect still holds the retired workspace value and no workspace association;
`end state ... reached 727 ms after the failure; in both files: reached 604 ms`. Test reads mid-save
(path A, with B); the extension lost nothing in this red. I did not re-run the old suite.
That CI run 47306965721 had the same cause is not proved; the PR says so under Known gaps.

## Other gates

- Handoff (`chantier handoff CR-553`): no long gate is configured ("none in chantier.yaml"); I ran none.
- `just preflight` at the head (`gates/preflight-9112ec49.log`, line 200): `security-scan: passed for
  commit 9112ec49...`, `ci-static: passed`, `ci-security: passed`; Windows skips the other stages.
- Counts, `out/reports/check/` logs of that preflight (07:38 to 07:42): unit `pass 6030, fail 0,
  skipped 8`; security `116/116`; release tests `617 passed`.
- `just requirements-update` not re-run by me: `gates/requirements-update-r2.log` (`exit 0`) and
  `requirements-lint-r2.log` (`1258 requirements, 0 errors, 41 warnings`), on the tree later committed
  as 9112ec4.

## PR description

Proved as written: summary, mermaid and table content, Changes, "No change in src/", "No visual change",
the 30 of 30 and default-run statements (L1 to L5), preflight and the test counts, 60 of 60 rounds
(`gates/reverse-migration-rounds-r2.log`: 60 PASS, 0 failures), round 29 of 30 (C1), the stress timings
(`gh api` on main run 47705919515: `stress (1)=7m23s stress (2)=9m15s`; rounds 3.7 to 4.4 s on CI),
Known gaps. No image, no STALE mark, no internal reference. Headings, mermaid block and table are present
in the forge's HTML.

### D1. Proofs in the Test plan name their SHA - FAILED
Command: `gh pr view 633 --json body`.
Output: `Local gates:` (preflight, `just check`, 60 of 60 launches, the old wait's red), `New or changed
tests` and `Requirements` name no SHA. Only the Review and CI items name 9112ec4. The 60 rounds ran on
the uncommitted tree later committed as 9112ec4, and the red ran before the fix: the item must say so.

### D2. "was observed on Windows only" - FAILED
Command: body, Autonomous decisions, against L1 and L3.
Output: the body says the disk check may wait because files being saved before VS Code reports the change
"was observed on Windows only". At the head it is also observed on Linux CI (30 of 30 rounds and
`integration (3)`), as the same body's Test plan says. Suggested wording: "was observed (Windows, then 30
Linux CI launches at 9112ec4), not guaranteed by VS Code".

## Notes for the Driver

- My probes ran in the foreground and ended: none of my run folders (tags 1298a1a9, 4ae8b0b5, 7c245024,
  9ca6a74d, c409430d, ebccb9f6) or processes is left. I stopped no process.
- At 08:20 local time, VS Code test windows of the worktree `batch-12-CR-562` (run tag 32c067b1) were
  live. They are not mine and were left alone. The project's local-worktree rule says two changes never
  run app-window tests at the same time.
- A rebase onto the CR-558 branch is announced after this verdict: the head will move.

NOT VERIFIED
