# CI: macOS jobs never hold or fail the build

Source: `intake/request.md` (the owner's order of 2026-12-24). There is no `02-answers.md`: what the
request leaves open is written here as a proposal and asked at the end.

## Goal

GitHub is short of macOS runners, probably until February 2027. Until then, a macOS job that fails,
or never gets a runner, neither fails nor holds a build. macOS checks still run when a runner exists.

## Today

- `.github/workflows/ci.yml`, job `check`: two of the five matrix entries are macOS
  (`just check (macos-latest, 1/2)` and `2/2`, on `macos-15-intel`). `continue-on-error` keeps their
  failure from failing the run, but the run does not end while one is queued.
- No check is required on `main`. What waits is chantier's own flow, which reads the PR's whole
  check list, whatever the workflow: `gh pr checks <pr> --watch` (`help ci`) returns only when every
  check has ended, and the board calls a PR ready only when the overall state is green
  (`board/prs.py`, from `statusCheckRollup` in `connectors/github.py`).
- Seen on PR 712 on 2026-12-24: seven checks green, `just check (macos-latest, 2/2)` still running;
  `gh pr checks` exits 8 (pending) and the PR's merge state is `UNSTABLE`.

So a separate workflow that still runs on `pull_request` would free the CI run but not the PR.

## What changes

1. **`.github/workflows/ci.yml`**: remove the two macOS entries and the `continue-on-error` line,
   which then has no use. Correct the comments that name macOS (the shards are Windows only).
   The names and steps of all other jobs stay as they are.
2. **`.github/workflows/macos.yml`** (new, workflow name `macOS`): the two shards, with the same job
   names, runner (`macos-15-intel`), permissions and steps as today.
   - Triggers: `push` to `main`, and `workflow_dispatch`. No `pull_request` (question 1).
   - The jobs are not marked `continue-on-error`: nothing depends on this workflow, so a real
     macOS failure shows as red there.
   - A comment at the top says why it is apart (the runner shortage, expected to end in
     February 2027) and that its jobs go back into `ci.yml` afterwards.
3. **`justfile`**, comment above `check`: the Windows jobs of `ci.yml` and the macOS jobs of
   `macos.yml` run the parts of `check` one by one; a recipe added to `check` is added in both files.
4. **`CONTRIBUTING.md`**, the "`main` is protected" bullet: CI is `just check` on Linux and Windows
   (Windows in two shards), `just scenario` on Linux and `just eval-dry-run` on both. macOS runs
   apart, after the merge or on demand, and is not waited for.
5. **`AGENTS.md`**, the "pre-push gate" bullet: the jobs that stand in are every `just check` job of
   Linux and Windows, shards included, and `just eval-dry-run` on both. The parenthesis on macOS
   becomes: macOS runs in its own workflow, after the merge or on demand, and is never waited for.

"Must pass on Linux, macOS and Windows" (`AGENTS.md`, first bullet) and the portability rules stay:
macOS is still supported, only its check no longer blocks.

## Delivery

- The PR is based on `main`, at the very bottom of batch-37's stack, under CR-661 (PR 697).
- A PR above gets the new `ci.yml` only once restacked on this one. The restack may conflict in
  `justfile` and `CONTRIBUTING.md`, which other CRs of the batch also change: keep both intents.

## Out of scope

- The CLI, the cards and the board: how chantier reads a check list does not change.
- The number of shards, the runner type, the other jobs, the protection of `main`.
- Moving the jobs back when the shortage ends: a later CR.

## Evidence

1. At the PR's pushed head, `gh pr checks <pr>` lists exactly six checks and no macOS one:
   `just check` on ubuntu and on Windows 1/2 and 2/2, `just scenario (ubuntu-latest)`,
   `just eval-dry-run` on ubuntu and on Windows. All green, and the CI run is `completed`.
2. Both workflow files at that head parse as YAML. The steps that `macos.yml` runs for each shard
   are the same as those `ci.yml` ran on `main` before the change, shown by a comparison.
3. `git grep -niE "macos" -- .github justfile CONTRIBUTING.md AGENTS.md` at that head: every line
   left is true.
4. The first PR above, once restacked, lists no macOS check either.

The steps are moved unchanged, so the empty-cache run of `CONTRIBUTING.md` ("Daily work") is not
owed ("a change that touches no CI job's steps"). If a step changes, it is.

Provable only after the merge, to be said in the PR body: `macos.yml` first runs on the push to
`main`, and GitHub offers `workflow_dispatch` only once the file is on the default branch.

## Questions for the Chief of Staff

1. **When does macOS run?** Proposed, and written above: after a merge to `main` and on demand, not
   on pull requests. The cost: a macOS-only bug is seen after the merge. The alternative, keeping
   `pull_request` in `macos.yml`, shows macOS on each PR, but a queued job keeps the PR pending for
   `gh pr checks --watch` and the board, and a red one marks the PR as failing.
2. **Restack now?** The 14 open PRs of the batch lose their macOS checks only when restacked on this
   one, and each restack runs their CI again. Proposed: restack the whole stack once, as soon as
   this PR is green.
