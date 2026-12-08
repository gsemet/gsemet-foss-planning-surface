# Cancel superseded pull request CI runs

## Goal

When a pull request branch gets a new push, the CI run of the previous head keeps running today:
`.github/workflows/ci.yml` has no `concurrency` block (only `.github/workflows/release.yml`, lines
25 to 27, has one). Every push to a pull request burns runner minutes and holds the queue for a
result nobody reads. After this change, a new push to a pull request cancels that pull request's
older CI run, and only that one. A push to `main`, a manual dispatch (heavy or not) and anything
that tags or releases always run to the end (ci.guidelines.md, rule 13: `main` and heavy runs must
always finish; rule 14: a version push is the only run that can tag its version).

Source: the owner-approved plan of 2026-12-06 (wave 1, CI speed), from the Fable analysis of the
backlog (run 47632307349); the Chief of Staff's answers of 2026-12-06 (`02-answers.md`). Budget:
1 round. This CR touches `ci.yml` first among the CI CRs of the stack, so it goes at the bottom of
the stack.

## What changes

### 1. `.github/workflows/ci.yml`: one workflow-level concurrency block

Add, at the top level between `permissions:` and `jobs:`, a block of this shape:

```yaml
# A new push to a pull request cancels the run of its older head. Every other run (a push to main,
# a dispatch, a re-run of either) has a group of its own, keyed by its run id, so it is never
# queued behind, nor cancelled by, another run (ci.guidelines.md, rule 13).
concurrency:
  group: ci-${{ github.event_name == 'pull_request' && format('pr-{0}', github.event.pull_request.number) || format('run-{0}', github.run_id) }}
  cancel-in-progress: ${{ github.event_name == 'pull_request' }}
```

Why a group per run outside pull requests, and not one shared group with `cancel-in-progress:
false`: GitHub keeps at most one pending run per concurrency group and cancels the older pending
one even when `cancel-in-progress` is false. A shared `main` group would therefore drop the run of
an intermediate push to `main` when three pushes land close together, and that push may be the
version push, the only one that can tag its version (rule 14, "Recovering from a red heavy job").
A group keyed by `github.run_id` holds exactly one run, so nothing is queued or cancelled. A re-run
of a `main` run keeps its run id and finds its own group free.

The group is keyed by the pull request number only, never by the head SHA (`02-answers.md`, answer
2): a SHA key would give each push its own group and stop cancelling superseded runs. Known limit,
accepted: "Re-run jobs" on the run of a superseded head joins `ci-pr-<n>` again and cancels the run
of the newest head if that run is still in progress. This limit is named in S13 (section 3) and in
rule 13 (section 4).

No job gets its own `concurrency` key. The reusable `.github/workflows/pages.yml` (called by the
`pages` job) has no `concurrency` block and must not get one that could match the caller's group.
`release.yml` keeps its block unchanged (`release-<tag>`, `cancel-in-progress: false`).

What a cancelled pull request run looks like: its jobs end `cancelled`; `checks` has `if:
${{ !cancelled() }}` and is skipped with the run, so the old head's required status reads
cancelled. The new head's run sets `checks` for the new head, the one branch protection reads.
No `if:` expression of `ci.yml` changes.

### 2. `test/build/test_workflows.py`: the block is guarded at the head under test

New tests (run by `just release-tests`, so by `just check` and `ci-static`), reading the shipped
`.github/workflows/ci.yml`, `pages.yml` and `release.yml` with `yaml.safe_load`, as `_ci_jobs()`
already does:

- `ci.yml` has a top-level `concurrency` whose `group` names `github.event.pull_request.number`
  under a `github.event_name == 'pull_request'` condition and `github.run_id` otherwise, and whose
  `cancel-in-progress` is exactly `${{ github.event_name == 'pull_request' }}` (never a literal
  `true`).
- The `group` expression does not read `github.sha` or `github.event.pull_request.head.sha`
  (answer 2: no head SHA in the group).
- No job of `ci.yml` declares its own `concurrency`.
- `pages.yml` declares no `concurrency` (so a called run can never share the caller's group), and
  `release.yml` keeps `cancel-in-progress: false`.

The group test evaluates the expression for the cases of the event table below with a small
substitution of the three context values the expression reads (`github.event_name`,
`github.event.pull_request.number`, `github.run_id`) and asserts the resulting group and
cancellation: the test fails if the expression is rewritten into a form it cannot evaluate, which
is the intent (a new form needs a new test). Each test carries
`# @tests_req SwRS-MDOKFSTUDIO-CORE-076#S13`.

### 3. Requirements: SwRS-MDOKFSTUDIO-CORE-076, new scenario S13

CORE-076 ("CI tags a version change only after a green heavy run of the commit", `proposed`)
already holds the CI workflow's behaviour; a CI behaviour change updates it (project.guidelines.md,
"During a change"). Add S13 (boundary) "Superseded pull request runs", a table of the event table
below, and one sentence to its normative text: "A new push to a pull request SHALL cancel the CI
run of its older head; a push to `main`, a dispatch and their re-runs SHALL never be cancelled or
queued by another CI run." S13 also names the known limit of answer 2, as a note under its table:
a re-run of a superseded pull request head's run cancels the newest head's run if it is still in
progress. Since CORE-076 is `proposed`, no approved requirement is touched. Run
`just requirements-update`, commit its generated files, and add a dated entry to
`requirements/tiers/log.md`.

### 4. `.agents/guidelines/ci.guidelines.md`, rule 13

Add at the end of the rule's first paragraph (line 83 onward): a new push to a pull request cancels
the CI run of its older head (the workflow's `concurrency` block, keyed by the pull request
number); a push to `main` and a dispatch each run in a group of their own and always finish. Known
limit: re-running the run of a superseded head cancels the newest head's run if it is still in
progress; re-run the newest head instead.

### 5. `docs/how-we-test.md` (rule 16)

No CI job, test folder, e2e group or acceptance group is added, removed or renamed, and every level
still runs on every pull request head, so the table and the diagram do not change. Per answer 1,
add one sentence to the "Every pull request" bullet (line 39 onward), after "`checks` accepts
that.": "A newer push to the pull request cancels the run of its older head." Nothing else on the
page changes.

### 6. Release notes

A CI-only change with no user-visible effect: no entry in `docs/releases-notes/` unless the
release in preparation lists CI changes (the Driver follows release-process.guidelines.md).

## Decisions

From the owner-approved request (no `01-intent.md`):

- D1: a concurrency group per pull request that cancels superseded runs (section 1).
- D2: never on `main`, never on a tag or a release; heavy runs always finish (section 1: a group
  per run outside pull requests; `release.yml` unchanged; `ci.yml` has no tag trigger).
- D3: `docs/how-we-test.md` changes only if the CI shape it describes changes (section 5).
- D4: one round; first CR of the CI stack.

From `02-answers.md` (Chief of Staff, 2026-12-06):

- A1: add one sentence to the "Every pull request" bullet of `docs/how-we-test.md`: "a newer push
  to the pull request cancels the run of its older head" (section 5).
- A2: the re-run of a superseded head's run is a known limit, named in S13 and in rule 13 of
  ci.guidelines.md; the head SHA is not added to the group (sections 1, 2, 3, 4).

## Out of scope

- Any change to the jobs, their `if:` conditions, timeouts, matrices or the `checks` aggregate.
- Concurrency for `release.yml` (already has one) and `pages.yml`.
- Cancelling superseded heavy dispatches on a branch (rule 13: heavy runs always finish).
- A guard against the re-run limit of A2 (accepted as is).
- The other CI CRs of the inbox (`integration-three-parts`, `visual-four-parts`,
  `static-windows-slim`, ...), which stack above this one.

## Evidence

Event table (S13 and the tests of section 2), one line per case:

| Event | Group | Cancels an older run of the group |
| --- | --- | --- |
| `pull_request` (opened, synchronize, reopened) for PR 42 | `ci-pr-42` | yes |
| a second push to PR 42 while its first run is in progress | `ci-pr-42` | yes: the first run ends `cancelled` |
| `pull_request` for PR 43 while PR 42 runs | `ci-pr-43` | PR 42's run is untouched |
| `push` to `main` (run id 100) | `ci-run-100` | no; a later push to `main` (`ci-run-101`) neither queues nor cancels it |
| `workflow_dispatch` (heavy or not) on any branch, run id 200 | `ci-run-200` | no; a pull request run of the same branch is not cancelled by it and does not cancel it |
| "Re-run failed jobs" of `main` run 100 | `ci-run-100` (same run id) | no |
| "Re-run jobs" of PR 42's superseded head run (known limit, A2) | `ci-pr-42` | yes: the newest head's run, if still in progress, ends `cancelled` |

Before the push (local, on the worktree after `just dev`):

- `just release-tests` (in `just check`) passes with the new tests of section 2; each new test
  fails on the current `main` `ci.yml` (no `concurrency`), shown by running it once before the
  workflow edit.
- `just requirements-lint` and `just requirements-update` pass; the okfreq check as CI runs it
  (`okfreq validate --check-links --project-root .`) passes.
- The diff of `docs/how-we-test.md` is the one sentence of section 5; the diff of
  `.agents/guidelines/ci.guidelines.md` is the addition to rule 13 of section 4.
- `just preflight` (on Windows: the static and security stages).

What only GitHub can prove (the first CI runs):

- On the CR's pull request: push a second commit while the first run is in progress; `gh run list
  --branch <branch> --workflow ci.yml --json databaseId,headSha,status,conclusion` shows the
  first head's run `cancelled` and the second head's run completing with `checks` green. The PR
  body's Test plan quotes both run ids.
- After merge: the push to `main` runs to the end (all jobs, heavy ones included); the next two
  pushes to `main` are observed by the Chief of Staff in the normal course, not by a test commit.

## Questions for the Chief of Staff

None: `02-answers.md` settles both questions of the previous draft.
