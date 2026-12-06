# Stabilise the reverse-migration suite, proved by stress repetition

## Goal

The real-window test of the reverse migration (`test/integration/reverse-migration-suite.ts`, step
`reverse-migration-suite`) must pass every time. It failed once with no code change behind it, and
only a re-run turned it green. Per CI rules 9 and 12 of
[ci.guidelines.md](../../../../../../markdown-okf-schema-studio/.agents/guidelines/ci.guidelines.md),
a re-run is not a fix: find the cause, fix it there and prove the fix by repetition in the `stress`
job. Budget: 2 rounds.

Inputs: `intake/request.md` (the owner-approved plan of 2026-12-06, wave 2, stability). This CR
has no `01-intent.md` and no `02-answers.md`. The decisions below therefore come from the request
and from the project's rules only; everything they leave open is listed in "Questions for the Chief
of Staff".

## Decisions taken from the request

1. Find the cause of the reverse-migration-suite flake and fix it at that cause.
2. Prove the fix by repetition in the `stress` job (CI rule 12, "Prove it with the stress mode").
   Neither a re-run nor a raised timeout counts as a fix (rules 9, 11 and 12).
3. Budget: 2 rounds.

## Evidence collected (what the logs prove and what they do not)

Rule 12 asks for every failing run. Everything that failed in `ci.yml` since 2026-11-25 was checked:

| Run | Ref | Failed step on attempt 1 | Reverse-migration flake? |
|---|---|---|---|
| 47306965721 (heavy dispatch) | CR-545 branch at `e315377` | `integration (1)`: `STEP failed: reverse-migration-suite (1212 ms): workspace file: the association is written` | **yes, the only one** |
| 47280337900 (push) | `main` at `f2fb635` | `integration (1)`: `STEP failed: checkbox-toggle (10459 ms): Timed out waiting for the rendered Studio webview` | no |
| 46893033237 (push) | `main` at `635af78` | `visual` (then `checks`) | no |

- The request names 47280337900 and 46893033237 as reverse-migration flakes. Their attempt-1 logs
  show other failures, listed above. The only red of this suite on record is 47306965721 attempt 1.
  Its log is archived as
  `5-archives/261204-2042-545-comments-on-images-and-links-and-the-com/work/gates/ci-47306965721-integration1.log`
  (lines with `STEP start: reverse-migration-suite` onwards). The retro point in `4-batch/retro-points.md`
  (count 2) cites the same log.
- That log proves the following. The suite failed 1.2 s after its start. The wait "the retired
  settings to leave both files" had already returned. In the loop that follows, the
  `.code-workspace` file text held no retired key, and it held no `"workbench.editorAssociations"`
  either. The user `settings.json` passed both of those assertions before it. The failure came
  before the `inspect` assertions, so the log says nothing about what VS Code itself held.
- The log does not show the file's content when the assertion failed, the migration's outcome or
  logger output, or whether the write finished later.

### Code paths that can produce the observed state

Each of these must be confirmed or dropped with evidence. They are a starting point, not a
verdict.

- **A. The test reads the file in the middle of a write (leading theory, test side).** The
  readiness wait in `runReverseMigration` (`reverse-migration-suite.ts` lines 52-53) is
  `!RETIRED.test(read(userSettings)) && !RETIRED.test(read(workspaceFile))`. An empty or truncated
  read also passes it: `read` returns `""` for a missing file, and a non-atomic save truncates the
  file before it writes. The migration writes the workspace file twice, once for the association
  and once for the removal (`restoreScope` in `src/session/associationMigration.ts`, through
  `createVscodeSettingScopes().write` → `WorkspaceConfiguration.update` in
  `src/host-vscode/vscodeHost.ts`). A read made during either save can therefore end the wait.
  The next read (line 55), a few microseconds later, then sees a file with neither key. The wait
  watches the files, not a state the product reports, which goes against rule 12, "Fix with a
  deterministic readiness signal".
- **B. `activate()` resolves before the migration ends (test side, contributing).**
  `StudioActivation.start` (`src/host-vscode/activation.ts` lines 107-113) runs
  `restoreEditorAssociation` through `fireAndForget`. The `await ...activate()` on line 51 of the
  suite therefore says nothing about the migration. Only the file wait stands for it.
- **C. The product loses the association (product side).** VS Code's configuration editing could
  remove the retired key from a stale copy of the `.code-workspace` file and drop the association
  written just before. That would break SwRS-MDOKFSTUDIO-LIFE-195 ("write the association before it
  removes the retired setting"). It would show up as a missing association that stays missing,
  both in the file and in `inspect().workspaceValue`. Nothing in the one log tells C apart from A.

## What changes

### 1. Root cause, written down (round 1)

- Reproduce or instrument before the fix. Run the reverse-migration launch many times, locally
  (`node out/test/integration/run-tests.js --reverse-migration-only` with
  `STUDIO_VSCODE_EXECUTABLE`, as CR 477 did) and in the stress repetition of section 3. Record
  what each failure held.
- Write the conclusion in the round report. Name the path (A, B, C or another one), the evidence
  that proves it and the evidence that rules out the others. A theory that a later failure
  contradicts is dropped, not patched (rule 12).

### 2. The fix, at the cause

- **When the cause is in the test (A and/or B):** in `test/integration/reverse-migration-suite.ts`,
  replace the file-text wait with a deterministic readiness signal the product reports (rule 12).
  - The wait ends only on the full end state of SwRS LIFE-195 S1 in both scopes: the association
  names the Studio editor and no retired value is left. A partial or empty file never ends it.
  - Candidate signals (which one to use is a question below):
    - **(i)** VS Code's own configuration. Wait on `vscode.workspace.onDidChangeConfiguration` /
      `getConfiguration(...).inspect` until `globalValue` and `workspaceValue` of
      `workbench.editorAssociations` both hold `"*.md": EDITOR_VIEW_TYPE`, and
      `markdownOkfSchemaStudio.open.markdownFilesInStudio` and `open.searchResultsInStudio` have
      neither a `globalValue` nor a `workspaceValue`.
    - **(ii)** A test hook that hands the suite the migration's own promise. It would be a
      `...ForTests` export in `src/host-vscode/testHooks.ts`, re-exported by `src/extension.ts` and
      `test/integration/extensionApi.ts`. With it, the suite awaits the end of
      `restoreEditorAssociation` (and its result, `["user", "workspace"]`) instead of watching
      files.
  - After the signal, the suite still checks both files on disk (SwRS LIFE-195's verification
    method: "read back from those files"). It reads each file whole and parses it as JSON (JSONC
    for `settings.json`). The parsed object must hold the association and no retired key. The
    assertions on the trigger tab and on the `next.md` Studio tab stay as they are.
  - No sleep, no "poll until it works" around an action, no retry, no raised budget. The 30 s
    bounds of the waits and the 2 min step budget (`STEP_BUDGETS_MS["reverse-migration-suite"]`
    in `test/shared/hangWatchdog.ts`) stay unchanged.
- **When the cause is in the product (C):** fix `src/session/associationMigration.ts` or
  `src/host-vscode/vscodeHost.ts` so that the association is on disk and still there after the
  removal. The behaviour of SwRS LIFE-195 (proposed) does not change, and its unit tests in
  `test/session/associationMigration.test.ts` gain the case that reproduces the loss. The marker
  rules of `requirements.guidelines.md` apply (`@implements_req` moves with the code).
- **Failure messages carry diagnostics (rule 12), whatever the cause.** A failed wait or assertion
  in the suite prints:
  - the text of both files (the user `settings.json` and the `.code-workspace` file) at failure
    time;
  - the `inspect` values (global and workspace) of `workbench.editorAssociations` and of both
    retired keys;
  - the migration's result when the signal gives it.

  The next failure then explains itself.

### 3. Repetition in the `stress` job

The stress job today repeats steps of the real-input suite inside one window
(`test/shared/stressPlan.ts`, `STRESS_SCENARIOS_BY_HOST`). The reverse migration runs once per
activation, in a window of its own with seeded files (`runReverseMigrationScenario` in
`test/integration/run-tests.ts`). It cannot be one more round in that window. The stress job must
still repeat it (decision 2):

- Each round is a fresh launch of `runReverseMigrationScenario`, with a new user-data directory,
  a new seeded `settings.json` and a new `.code-workspace` file.
- `just ci-stress [REPEAT] [SHARD]` (justfile line 588) runs those rounds after its trusted and
  untrusted windows, `REPEAT` times, in one shard. Which shard is a question below.
- `STUDIO_STRESS_SCENARIOS` can select it by a name. The proposed name is `reverse-migration`,
  shown in the error list of unknown names. Selecting other scenarios alone skips it, like the
  other names.
- Each launch keeps its own launch deadline and heartbeat (`watchLaunch`), and the hang dump
  (`out/reports/e2e/hang-dumps/`) on a timeout. The trusted-window deadline formula in
  `test/shared/hangWatchdog.ts` is not raised to make room.
- Logs name each round (`reverse-migration round k/N`), so a red round is found in the job log.
- Tests: `test/build/` unit tests for the new plan entries and the runner arguments (in the style
  of `test/build/runnerArgs.test.ts` and the stress plan tests). The comment on
  `STRESS_SCENARIOS_BY_HOST` names this CR's flake (run 47306965721).
- `.github/workflows/ci.yml` (job `stress`, lines 494-538): no new job and no new step is expected,
  because the rounds run inside `just ci-stress` (rule 1). The comment above the job, which
  describes what the shards run, is updated. The `stress_scenarios` input description lists the new
  name if it is selectable.
- `docs/how-we-test.md`, section "Stress" and the table row: says the reverse-migration launch is
  repeated, how and in which shard (rule 16).

### 4. Requirements

- SwRS-MDOKFSTUDIO-LIFE-195 (proposed): add the stress repetition to the verification notes. Add
  the new files that carry `@tests_req SwRS-MDOKFSTUDIO-LIFE-195#S1`, if any, to `tested_in_files`
  through `just requirements-update`. Its description and scenarios do not change. Under C, its
  unit-test note gains the new case.
- A dated entry in `requirements/tiers/log.md` if the verification note changes.

## Out of scope

- The `checkbox-toggle` red of 47280337900 and the `visual` red of 46893033237. Both are other
  flakes (see the evidence table). `checkbox-toggle` is already in the stress plan.
- The move of the reverse-migration launch into a third integration part, and the stress step's
  own `timeout-minutes` and hang dump. Both belong to the inbox CR `integration-three-parts`.
- Any change to the behaviour of the reverse migration (LIFE-195 stays as written), and any change
  to the other launches of `run-tests.ts`.
- Retries, `continue-on-error` changes, raised budgets or deadlines.

## Evidence that proves it

- **Root cause:** the round report holds the cause, the logs or traces that prove it, and why the
  other paths are ruled out.
- **Local, Windows (`STUDIO_VSCODE_EXECUTABLE`):**
  - `node out/test/integration/run-tests.js --reverse-migration-only` passes;
  - the new stress repetition of the reverse migration passes locally with at least the default
    11 rounds;
  - logs go in the CR's `work/gates/`.
- **Before the fix, when it can be reproduced:** a red run of the repetition on the old suite,
  with its failure message showing the diagnostics of section 2. Without such a run, the report
  says so, and says what stands in for it.
- **CI, Linux (the host of the observed red):** heavy dispatches on the CR branch,
  `gh workflow run ci.yml --ref <branch> -f heavy=true`, plus a narrowed one with
  `-f stress_scenarios=reverse-migration -f stress_repeat=<N>`:
  - the stress shard that holds the reverse migration is green on every round;
  - `integration (1)` is green;
  - only these first CI runs can prove the Linux and xvfb behaviour of the `.code-workspace`
    save.
- **Static and unit:**
  - `just check` passes, including the new `test/build/` tests;
  - `just requirements-lint` and `just requirements-update` pass;
  - `just preflight` passes (on Windows: the static and security stages; CI runs the rest).

Host matrix (the suite's behaviour depends on the host's file saves):

| Host | How it runs | What it proves |
|---|---|---|
| Linux CI, xvfb (`ubuntu-latest`) | `stress` and `integration (1)` jobs | the host of the only red; the proof of record |
| Windows, local | `run-tests.js --reverse-migration-only` and the stress rounds with `STUDIO_VSCODE_EXECUTABLE` | the fix runs before the push; not proof of the Linux race |

## Questions for the Chief of Staff

1. The request cites 47280337900 and 46893033237 as reverse-migration flakes, but their attempt-1
   logs show `checkbox-toggle` and `visual`. The only reverse-migration red is 47306965721 attempt 1
   (CR-545 branch). Is this CR's scope still the reverse-migration suite alone? Should the
   `checkbox-toggle` red on `main` (47280337900) get a CR of its own?
2. Readiness signal: VS Code's configuration events and `inspect` (i, no product change), or a test
   hook that returns the migration's promise (ii, a `...ForTests` export in `src/`)? Or does the
   coder pick after the root cause?
3. Stress repetition: is a series of fresh launches of the reverse-migration window inside
   `just ci-stress` the right shape? Which shard runs it (shard 2 already holds the untrusted
   window)? Does it run in every default stress run, or only on demand
   (`STRESS_ON_DEMAND_SCENARIOS`, like `diff-preview-scroll`)? How many rounds count as proof
   (default 11, or a narrowed dispatch with more)?
4. Order with the inbox CR `integration-three-parts`: both touch the stress step's surroundings in
   `ci.yml` and the reverse-migration launch's place. Which lands first, or do they go in one
   stack?
5. If the cause is in the product (path C), it is a user-facing fix: the association could be lost
   in a workspace file. Does it get a release-notes line?
