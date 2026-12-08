# Split the Windows and macOS CI checks into two shards each

## Goal

A PR's CI result arrives sooner. Today it waits for the Windows `just check` job (median 13.0 min
on PR heads of batches 32 and 33; macOS 11.6, ubuntu 3.3, the next longest job, the scenario, 7.7).
The Windows and macOS checks each run as two parallel jobs. They run the same tests on the same
systems: none is lost, none is added.

This is entry 2 of the program of CR-580 (`cr-dev-speed`, `experiments/04-program.md` and
`experiments/02-gates.md`). The study estimates that the longest job of a green PR run goes from
14.0 to about 8.2 min, 8 min off a CR's median time. That is an estimate (1.5 min of setup per
shard and even shards assumed), never tried.

## Decisions

- The user validated CR-580's program and wants its changes in batch-34 (2026-12-08,
  `02-answers.md` 1).
- CI as the pre-push gate (entry 4) is accepted: a red may be found after the PR exists instead of
  before (2026-12-08, `02-answers.md` 2). It is entry 4's own change: this CR builds none of it and
  changes no local gate.
- No spec critic: the pipeline file only. Destination: the running batch, batch-34.

## What changes

Facts below were read at main `076a3dce`.

### How the tests are split

- Add `pytest-split` to the `dev` group of `pyproject.toml` (`pytest-split>=0.11`; 0.11.0 resolves
  with the locked pytest 9.2.0 from wheels alone) and update `uv.lock` with `uv lock`. No version
  of chantier is edited.
- A shard is selected with
  `just test --splits 2 --group <1|2> --splitting-algorithm least_duration`. The `test` recipe
  already passes its arguments to pytest; it keeps `-n auto --dist worksteal`.
- No durations file is committed (no `.test_durations`, no `--store-durations`). pytest-split then
  gives every test the same weight, and `least_duration` deals them out between the two groups.
  There is nothing to keep up to date when tests are added. The note pytest-split prints about
  missing durations is expected.
- The coder proves the split rather than relying on this description: see Evidence 1.

### `.github/workflows/ci.yml`, job `check`

- Five jobs instead of three, listed as `matrix.include` entries:

  | job name | runner | shard |
  | --- | --- | --- |
  | `just check (ubuntu-latest)` | `ubuntu-latest` | none |
  | `just check (macos-latest, 1/2)` | `macos-15-intel` | 1 |
  | `just check (macos-latest, 2/2)` | `macos-15-intel` | 2 |
  | `just check (windows-latest, 1/2)` | `windows-latest` | 1 |
  | `just check (windows-latest, 2/2)` | `windows-latest` | 2 |

- Each name keeps the system's label: `references/topics/ci-beside-gate.md` and
  `ci-beside-gate-t3code.md` read the system from a job name. Neither card changes.
- Kept for every job: `fail-fast: false`, checkout, `setup-uv`, `setup-just`, the git identity
  step, and `just tools || just tools`. Both macOS shards keep `continue-on-error: true` (macOS
  still never fails the run) and the Intel runner.
- Work steps:
  - ubuntu (no shard): `just check`, as today.
  - shard 1 of macOS and of Windows: `just lint release-notes`, then the split `just test` of
    group 1.
  - shard 2: the split `just test` of group 2 only.

  So each system still runs lint, the release notes check and every test once.
- The comment `The name stays: main requires it.` goes or is rewritten to what is true: `main`'s
  protection has no required status check (read on 2026-12-08:
  `repos/gsemet/chantier/branches/main/protection/required_status_checks` answers 404 "Required
  status checks not enabled", and the branch has no ruleset). No repository setting is read again
  or changed by this CR's work.
- The jobs `scenario` and `eval-dry-run` are unchanged.

### `justfile`

A comment on `check` says that the macOS and Windows jobs of `ci.yml` run its parts one by one, so
a recipe added to `check` is added there too. It goes above the recipe's one-line description,
which stays the line just before the recipe (`just --list` shows it). No recipe changes: `just
check` locally is the same whole run.

### `CONTRIBUTING.md`

The line on the protected `main` (`just check` on Linux, macOS and Windows ...) says that the macOS
and Windows checks each run in two shards. `AGENTS.md` names only the `just scenario
(ubuntu-latest)` job, which does not change: it needs no edit.

## Out of scope

- The other entries of CR-580's program: `worker-dry-run`, `targeted-tests`, `ci-is-the-gate` (and
  its Windows dry-run job), `one-long-gate`, `dry-run-parallel`, `long-gate-in-ci`.
- Any local gate, card, agent file, CLI source or scenario unit.
- Sharding ubuntu, the scenario or the dry run; more than two shards.
- Changing, speeding up, skipping or removing any test; caching in CI; trimming `just tools`.
- The repository's branch protection and its settings.

## Evidence

1. **The split loses nothing** (local, at the head under test): the test ids that
   `--collect-only` lists for group 1 and for group 2 have no id in common, and together they are
   exactly the ids listed with no split. Use the same split arguments as `ci.yml`. Quote the three
   counts.
2. **The job's steps run cold before the push** (`CONTRIBUTING.md`, a CI job whose steps change):
   on the local Windows machine, each Windows shard's `run:` steps in the workflow's order
   (`just tools`, then its work steps), with `UV_CACHE_DIR` set to a new empty folder outside the
   repository, one folder for all the steps of one job's run. The git identity step is not
   repeated. The output goes to the Verifier's evidence (`work/verifier/evidence/`) and is quoted
   in the PR body. Quote each shard's pytest summary line and time. If one shard takes far longer
   than the other, say so with both figures.
3. `just check` is green in the worktree at the pushed head.
4. **The first CI run** at the PR's head, which alone proves what the local machine cannot:
   - the five check jobs appear under the names above, and each is green (a macOS red is judged by
     the project's rules as today, and said);
   - the macOS steps on `macos-15-intel`, and the Windows steps under the runner's shell and empty
     machine;
   - for Windows and for macOS, passed plus skipped of shard 1 and shard 2 add up to the total the
     unsharded job of that system reported on the last run of the base on `main` (any difference
     explained by tests the base gained since);
   - the duration of each of the five jobs, beside that last `main` run's, quoted in the PR body.
     These are reported, not a pass mark: the study's 8.2 min is an estimate.
5. Local gates beyond these: the change touches no file under the CLI's `src/` or `evals/kit/`, so
   `just eval-dry-run` is not owed; none under `hooks/` or `types/`, so no `just mod`.

No host or default matrix: nothing here depends on chantier's host or configuration.

## Risks

- Uneven shards: the gain is smaller. The CI durations show it.
- Two more jobs per push, one of them a second macOS Intel job. macOS runners can queue; the macOS
  jobs do not fail the run, but a watch on all checks waits for them, as today.
- A recipe added to `check` later and not to the shards would still run on ubuntu, not on macOS or
  Windows. The `justfile` comment is the guard.
- The precision guard of the program: same tests on the same systems; watch for red runs on `main`.
- `uv.lock` changes: after the merge, chantier's own checkout is synced at the moment the cards
  name.

## Open questions

None.
