# Stabilise the reverse-migration suite, proved by stress repetition

## Goal

The real-window test of the reverse migration (`test/integration/reverse-migration-suite.ts`, step
`reverse-migration-suite`) must pass every time. It failed once with no code change behind it, and
only a re-run turned it green. Per CI rules 9 and 12 of
[ci.guidelines.md](../../../../../../markdown-okf-schema-studio/.agents/guidelines/ci.guidelines.md),
a re-run is not a fix: find the cause, fix it there and prove the fix by repetition in the `stress`
job.

Inputs: `intake/request.md` (the owner-approved plan of 2026-12-06, wave 2, stability) gives D1 to
D3. `02-answers.md` (the Chief of Staff, 2026-12-06) gives D4 to D8.

## Decisions

- D1 (request). Find the cause of the reverse-migration-suite flake and fix it at that cause.
- D2 (request). Prove the fix by repetition in the `stress` job (CI rule 12, "Prove it with the
  stress mode"). Neither a re-run nor a raised timeout counts as a fix (rules 9, 11 and 12).
- D3 (request). Budget: 2 rounds.
- D4 (answer 1). This CR covers the reverse-migration suite alone. The `checkbox-toggle` red of run
  47280337900 belongs to the CR `integration-checkbox-toggle-render-timeout` (in `3-ready/`) and is
  not taken here.
- D5 (answer 2). The Coder chooses the fix once the cause is proved. The preferred fix is a test
  that waits on VS Code's configuration events and `inspect`, with no change in `src/`. `src/`
  changes only if the proof shows that the extension loses the association.
- D6 (answer 3). The proof is a series of fresh launches of the reverse-migration window in the
  `stress` job: 30 consecutive passing launches. It runs on demand, through a dispatch input, and
  not in every stress run. It runs in "the shard that already holds the reverse-migration launch
  after `integration-three-parts`". Which `stress` shard that means is question Q1.
- D7 (answer 4). `integration-three-parts` lands first. This CR is stacked after it and rebases onto
  its `ci.yml` and stress-step changes: the third integration part, which holds the
  reverse-migration launch, and the stress step's 25-minute `timeout-minutes` followed by
  `just ci-hang-dump`.
- D8 (answer 5). If the cause is in the extension, the CR adds a release-notes line, as the
  project's release-notes rules ask (`.agents/guidelines/release-process.guidelines.md`,
  `just release-notes-check`).

## Evidence collected (what the logs prove and what they do not)

Rule 12 asks for every failing run. Every red run of `ci.yml` since 2026-11-25 was checked:

| Run | Ref | Failed step on attempt 1 | Reverse-migration flake? |
|---|---|---|---|
| 47306965721 (heavy dispatch) | CR-545 branch at `e315377` | `integration (1)`: `STEP failed: reverse-migration-suite (1212 ms): workspace file: the association is written` | **yes, the only one** |
| 47280337900 (push) | `main` at `f2fb635` | `integration (1)`: `STEP failed: checkbox-toggle (10459 ms): Timed out waiting for the rendered Studio webview` | no (D4) |
| 46893033237 (push) | `main` at `635af78` | `visual` (then `checks`) | no |

- The request names 47280337900 and 46893033237. Their attempt-1 logs show other failures (above).
  The only red of this suite on record is 47306965721 attempt 1. Its log is archived as
  `5-archives/261204-2042-545-comments-on-images-and-links-and-the-com/work/gates/ci-47306965721-integration1.log`
  (from the line `STEP start: reverse-migration-suite`). The retro point in
  `4-batch/retro-points.md` (count 2) cites the same log.
- That log proves the following. The suite failed 1.2 s after its start. The wait "the retired
  settings to leave both files" had already returned. In the loop that follows, the user
  `settings.json` passed both assertions. Then the `.code-workspace` text held no retired key, and
  no `"workbench.editorAssociations"` either. The failure came before the `inspect` assertions, so
  the log says nothing about what VS Code itself held.
- The log does not show the file's content at the failure, the migration's outcome or logger
  output, or whether the write finished later.

### Code paths that can produce the observed state

Each one must be confirmed or dropped with evidence. They are a starting point, not a verdict.

- **A. The test reads the file in the middle of a write (leading theory, test side).** The readiness
  wait in `runReverseMigration` (`reverse-migration-suite.ts`, lines 52-53) is
  `!RETIRED.test(read(userSettings)) && !RETIRED.test(read(workspaceFile))`. An empty or truncated
  read also passes it: `read` returns `""` for a missing file, and a non-atomic save truncates the
  file before it writes. The migration writes the workspace file twice, once for the association and
  once for the removal (`restoreScope` in `src/session/associationMigration.ts`, through
  `createVscodeSettingScopes().write`, then `WorkspaceConfiguration.update` in
  `src/host-vscode/vscodeHost.ts`). A read during either save can end the wait. The next read
  (line 55), microseconds later, then sees a file with neither key. The wait watches files, not a
  state the product reports, against rule 12, "Fix with a deterministic readiness signal".
- **B. `activate()` resolves before the migration ends (test side, contributing).**
  `StudioActivation.start` (`src/host-vscode/activation.ts`, lines 107-113) runs
  `restoreEditorAssociation` through `fireAndForget`. The `await ...activate()` on line 51 of the
  suite says nothing about the migration; only the file wait stands for it.
- **C. The product loses the association (product side).** VS Code's configuration editing could
  remove the retired key from a stale copy of the `.code-workspace` file and drop the association
  written just before. That breaks SwRS-MDOKFSTUDIO-LIFE-195 ("write the association before it
  removes the retired setting"). It shows as an association that stays missing, both in the file and
  in `inspect().workspaceValue`. The one log does not tell C apart from A.

## What changes

### 1. Root cause, written down (round 1)

- Reproduce or instrument before the fix. Run the reverse-migration launch many times: locally
  (`node out/test/integration/run-tests.js --reverse-migration-only` with
  `STUDIO_VSCODE_EXECUTABLE`, as CR 477 did) and with the stress repetition of section 3. Record
  what each failure held, with the diagnostics of section 2.
- The round report names the path (A, B, C or another one), the evidence that proves it and the
  evidence that rules out the others. A theory that a later failure contradicts is dropped, not
  patched (rule 12).

### 2. The fix, at the cause (D5)

- **Cause in the test (A and/or B), the preferred fix:** in
  `test/integration/reverse-migration-suite.ts`, replace the file-text wait with a wait on VS Code's
  configuration, with no change in `src/`:
  - the wait listens to `vscode.workspace.onDidChangeConfiguration` and reads
    `getConfiguration(...).inspect`. It ends only on the full end state of SwRS LIFE-195 S1 in both
    scopes: `globalValue` and `workspaceValue` of `workbench.editorAssociations` both hold
    `"*.md": EDITOR_VIEW_TYPE`, and `markdownOkfSchemaStudio.open.markdownFilesInStudio` and
    `markdownOkfSchemaStudio.open.searchResultsInStudio` have neither a `globalValue` nor a
    `workspaceValue`. A partial or empty file never ends it;
  - after that wait, the suite still checks both files on disk (LIFE-195's verification method:
    "read back from those files"). It reads each file whole and parses it (JSONC for
    `settings.json`); the parsed object must hold the association and no retired key. If the proof
    shows that VS Code reports the end state before the file is fully saved, this disk check waits
    for a file that parses and holds the end state, inside the same 30 s bound; the report says
    which case the proof showed;
  - the assertions on the trigger tab and on the `next.md` Studio tab stay as they are;
  - no sleep, no "poll until it works" around an action, no retry, no raised budget. The 30 s bounds
    of the waits and the 2-minute step budget (`STEP_BUDGETS_MS["reverse-migration-suite"]` in
    `test/shared/hangWatchdog.ts`) stay unchanged.
- **Cause in the extension (C), only if the proof shows it:** fix
  `src/session/associationMigration.ts` or `src/host-vscode/vscodeHost.ts` so that the association
  is on disk and still there after the removal. The behaviour of SwRS LIFE-195 (proposed) does not
  change. Its unit tests in `test/session/associationMigration.test.ts` gain the case that
  reproduces the loss. The marker rules of `requirements.guidelines.md` apply (`@implements_req`
  moves with the code). The test-side wait above is still used. A release-notes line (D8) goes in
  the release notes of the next version (`docs/releases-notes/`), in the user's words: the Studio
  association could be lost from a `.code-workspace` file when the retired setting was migrated.
- **Failure messages carry diagnostics (rule 12), whatever the cause.** A failed wait or assertion
  in the suite prints:
  - the text of both files (the user `settings.json` and the `.code-workspace` file) at failure
    time;
  - the `inspect` values (global and workspace) of `workbench.editorAssociations` and of both
    retired keys.

  The next failure then explains itself.

### 3. Repetition in the `stress` job, on demand (D6, D7)

The stress job today repeats real-input scenarios inside one trusted window and one Restricted Mode
window (`test/shared/stressPlan.ts`). The reverse migration runs once per activation, in a window of
its own with seeded files (`runReverseMigrationScenario` in `test/integration/run-tests.ts`). It
cannot be one more round inside those windows. So:

- Each round is a fresh launch of `runReverseMigrationScenario`: a new user-data directory, a new
  seeded `settings.json` and a new `.code-workspace` file.
- The rounds are on demand (D6), never in the default stress run. A dispatch selects them through
  the existing `stress_scenarios` input with the name `reverse-migration`
  (`-f stress_scenarios=reverse-migration -f stress_repeat=30`), the way `STRESS_ON_DEMAND_SCENARIOS`
  are selected today. The name is accepted by `STUDIO_STRESS_SCENARIOS` and appears in the list of
  available names that an unknown name prints. A default run (empty `stress_scenarios`) does not run
  it. If the Coder finds that a new dispatch input is needed instead, the report says why.
- `just ci-stress [REPEAT] [SHARD]` (justfile line 588) runs the rounds, `REPEAT` times, in one
  shard (Q1). When the dispatch names only `reverse-migration`, the trusted and Restricted Mode
  windows behave as today when no scenario of theirs is asked for.
- Each launch keeps its own launch watchdog (`watchLaunch`): heartbeat, deadline and the hang dump
  (`out/reports/e2e/hang-dumps/`) on a timeout. Its deadline is the one the integration job gives
  this launch; it does not come from the stress formula of the other windows
  (`stressLaunchDeadlineMs`), and no threshold in `test/shared/hangWatchdog.ts` is raised.
- Logs name each round, `reverse-migration round k/N`, so a red round is found in the job log. The
  run stops at the first red round and prints its diagnostics; the proof is N consecutive green
  rounds.
- `test/build/` unit tests cover the new plan entry (selectable by name, absent from the default
  plan, its shard) and the runner arguments, in the style of `test/build/stressPlan.test.ts` and
  `test/build/runnerArgs.test.ts`. The comment on `STRESS_ON_DEMAND_SCENARIOS` (or the list that
  holds the name) names this CR's flake (run 47306965721) and how it is proved
  (`-f stress_scenarios=reverse-migration -f stress_repeat=30`).
- `.github/workflows/ci.yml`, job `stress` (as left by `integration-three-parts`, D7): no new job and
  no new step, because the rounds run inside `just ci-stress` (rule 1). The comment above the job
  says that the reverse-migration launches run on demand, in which shard. The `stress_scenarios`
  input description names `reverse-migration` as an on-demand name.
- `docs/how-we-test.md`, section "Stress" and its table row: the reverse-migration launch is
  repeated on demand, how and in which shard (rule 16).

### 4. Requirements

- SwRS-MDOKFSTUDIO-LIFE-195 (proposed): add the on-demand stress repetition to the verification
  notes. New files that carry `@tests_req SwRS-MDOKFSTUDIO-LIFE-195#S1`, if any, reach
  `tested_in_files` through `just requirements-update`. Its description and scenarios do not change.
  Under C, its unit-test note gains the new case.
- A dated entry in `requirements/tiers/log.md` when the verification note changes.

## Out of scope

- The `checkbox-toggle` red of 47280337900 (D4: CR `integration-checkbox-toggle-render-timeout`) and
  the `visual` red of 46893033237.
- The three integration parts, the stress step's `timeout-minutes` and its hang dump step: they come
  from `integration-three-parts` (D7); this CR only rebases onto them.
- Any change to the behaviour of the reverse migration (LIFE-195 stays as written), and to the other
  launches of `run-tests.ts`.
- The reverse-migration rounds in the default stress run (D6).
- Retries, `continue-on-error` changes, raised budgets, deadlines or timeouts.

## Evidence that proves it

- **Root cause:** the round report holds the cause, the logs or traces that prove it, and why the
  other paths are ruled out.
- **Before the fix, when it can be reproduced:** a red run of the repetition on the old suite, with
  its failure message showing the diagnostics of section 2. Without one, the report says so and
  what stands in for it.
- **Local, Windows (`STUDIO_VSCODE_EXECUTABLE`):** `node out/test/integration/run-tests.js
  --reverse-migration-only` passes, and the on-demand repetition passes locally
  (`STUDIO_STRESS_SCENARIOS=reverse-migration`, at least 11 rounds). Logs go in the CR's
  `work/gates/`.
- **CI, Linux (the host of the observed red), on the branch rebased onto `integration-three-parts`
  (D7):**
  - a narrowed dispatch, `gh workflow run ci.yml --ref <branch> -f heavy=true
    -f stress_scenarios=reverse-migration -f stress_repeat=30`: the shard that runs the rounds
    shows 30 consecutive green rounds (`reverse-migration round 30/30`) and the step is green (D6);
  - a heavy dispatch with the default inputs, `gh workflow run ci.yml --ref <branch> -f heavy=true`:
    the integration part that holds the reverse-migration launch is green, and the default stress
    run does not run the reverse-migration rounds;
  - the PR's test plan lists both run ids.
- **Static and unit:** `just check` passes, with the new `test/build/` tests; `just
  requirements-lint` and `just requirements-update` pass; under C, `just release-notes-check`
  passes; `just preflight` passes (on Windows the static and security stages; CI runs the rest).

Host matrix (the suite's behaviour depends on the host's file saves):

| Host | How it runs | What it proves |
|---|---|---|
| Linux CI, xvfb (`ubuntu-latest`) | narrowed `stress` dispatch (30 rounds) and the integration part with the reverse-migration launch | the host of the only red; the proof of record |
| Windows, local | `run-tests.js --reverse-migration-only` and the on-demand rounds with `STUDIO_VSCODE_EXECUTABLE` | the fix runs before the push; not proof of the Linux race |

## Questions for the Chief of Staff

- Q1. Answer 3 puts the rounds in "the shard that already holds the reverse-migration launch after
  `integration-three-parts`". No `stress` shard runs the reverse-migration launch today, and
  `integration-three-parts` leaves the stress sharding unchanged: it moves that launch to the
  integration job's part 3 (`integration (3)`), which is not a stress shard. Which `stress` shard
  runs the on-demand rounds: `stress (2)` (it already holds the Restricted Mode window), `stress
  (1)`, or both splitting the 30 rounds? Or did answer 3 mean the rounds run in `integration (3)`
  instead of the `stress` job?
- Q2. Time: 30 fresh VS Code launches in one shard must fit under the 25-minute stress step timeout
  that `integration-three-parts` sets (D7), with no timeout raised. If one launch takes more than
  about 45 s on CI, 30 rounds do not fit. Can the 30 rounds then be split over both shards (15 + 15)
  or over two narrowed dispatches, and still count as "30 consecutive passing launches"?
