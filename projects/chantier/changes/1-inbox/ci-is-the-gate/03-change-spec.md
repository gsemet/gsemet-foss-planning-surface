# Let CI be the pre-push gate, with a Windows dry-run job

## Goal

A CR's pull request opens sooner. Its Driver no longer runs the whole checks on this machine before
the first push: the pull request's CI is that gate. CI gains one Windows job for the eval dry run,
so the dry run is still run on Windows.

The user accepts the price (answer 2, 2026-12-08): a red may be found after the PR exists instead of
before. It then costs a round and one more CI run.

## Source

Entry 4 of the program of CR-580 (`cr-dev-speed`): `experiments/04-program.md`, with its figures in
`experiments/02-gates.md` (c). Estimates, none tried:

- about 15 min off the median go-to-ready of batch-33;
- 7 of the 64 CRs of batches 32 and 33 left a red that would now be found by CI, about 1.7 min per CR
  on average, not taken off the 15;
- in the records read, the only red local runs CI could not have met came from the machine's
  `NO_COLOR` (CR-515, CR-567), no defect of the product, provided the Windows dry-run job exists;
- precision guard: red `main`, inspection rounds per CR.

## Decisions

1. The user validates the program and wants its changes in batch-34 (answer 1).
2. CI is the pre-push gate (entry 4): a red may be found after the PR exists instead of before
   (answer 2).

## Order

After `worker-dry-run` and `targeted-tests` (`depends.json`). Both edit the same rules and cards.
The texts quoted below are those of main `076a3dce`; read each at the head under work and keep what
those two CRs changed. This CR changes only what the Driver owes before the first push.

## Changes

### Pipeline: `.github/workflows/ci.yml`

- The eval dry run also runs on `windows-latest`, as one more job, shown as
  `just eval-dry-run (windows-latest)`.
- It does the same work as the ubuntu job: checkout, `uv`, `just`, the git identity, the warm-up
  `uv lock --refresh --dry-run --directory evals/kit/sandbox`, then `just eval-dry-run`.
- It runs on the same events as the other jobs and can fail the run (no `continue-on-error`).
- `just eval-dry-run (ubuntu-latest)` keeps its name and steps. The other jobs do not change.
- A fault of `evals/kit/dry_run.py` or of the kit that only the Windows runner shows is fixed in
  this CR: the job must be green at the PR's head. No case is skipped or removed for Windows.
- No branch protection change: on 2026-12-08 GitHub's API answered "Required status checks not
  enabled" for `main`, and listed no ruleset.

### Project rules: `AGENTS.md`

- The rule "Before a CR's first push, its Driver runs `just check` in the worktree … also runs
  `just eval-dry-run` there. A cards-only change does not owe it." is replaced by a rule that says:
  - the PR's CI is the pre-push gate: a CR's Driver runs neither `just check` nor
    `just eval-dry-run` before the first push; it still rebases first;
  - the jobs that stand in are `just check` on the three systems and `just eval-dry-run` on ubuntu
    and Windows, read from the forge's check list at the PR's pushed head and judged as today;
  - a red one that is the CR's is a round.
- The first rule ("Run `just check` before you hand back; it must pass on Linux, macOS and Windows")
  must no longer make a CR's Driver run it locally: for a CR with a PR, the `check` jobs at the
  PR's head satisfy it. What workers run is `targeted-tests`' text and stays (see question 2).
- Unchanged: the long gate rules (the pipeline's `just scenario (ubuntu-latest)` job and the local
  Windows `chantier gate <cr> scenario` before ready to merge), `just mod` for `hooks/` and
  `types/`, merge by rebase when CI is green.

### Cards (shipped to every project; see question 1)

The pre-push run stays the default. A project whose rules say that the PR's CI is its pre-push gate
has none.

- `skills/chantier/references/cr-driver.md`, the bullet "Run yourself, never through `gate`: before
  the first push, the project's fast gate and pre-push checks at the rebased committed head …": add
  that exception. The second half (the check the rules ask of a CR exempt from the long gate) does
  not change.
- `skills/chantier/references/topics/cr-ship.md`, the bullets "Then `rebase` … the checks before the
  first push, the long gate …" and "Before the first push, run the project's fast gate and any
  pre-push check its rules name …": same exception. With it there is no run and no
  `before first push at <sha7>` note. A pre-push check the same rules still name (here `just mod`)
  is run and noted as today. Keep `rebase`, the long gate, push, draft PR, `ship`, CI, `verifier`.
- A card or topic that grows past its size guard
  (`skills/chantier/scripts/cli/tests/test_help_topics.py`, `cr-ship=3388`) changes its figure in
  the same PR. Prefer rewording to adding text.
- The agent files of both hosts, `roles.yaml` and the CLI's code do not change.

### Docs

- `docs/gates.md`, "The fast gate": the sentence "The Driver also runs it once more before the CR's
  first push" gets the exception, in one sentence: a project may write in its `AGENTS.md` that the
  PR's CI is its pre-push gate.
- `CONTRIBUTING.md`, "Daily work":
  - `just check … run before any PR` no longer asks a local run of a CR's PR;
  - "So does a change under the CLI's `src/` …, before its first push" no longer asks the dry run
    before the first push; CI's two dry-run jobs run it;
  - the list of CI jobs before a merge names `just eval-dry-run` on Linux and Windows.
- `CONTRIBUTING.md`'s rule for a change that adds a CI job (run its steps once locally on an empty
  uv cache) stays, and this CR owes it.
- `evals/README.md`, "Changing the kit": no change by this CR. Its dry run "at its pushed head" is
  the Verifier's evidence, not the Driver's pre-push run.

## Out of scope

- What the Coder, Inspector and Verifier run (`worker-dry-run`, `targeted-tests`).
- Splitting CI jobs into shards (`ci-shards`).
- The local long gate: how often it runs, and moving it to CI (entries 5 and 7 of the program).
- Running dry-run cases in parallel (entry 6).
- The macOS `check` job's `continue-on-error`, and branch protection.
- A new CLI command, setting or refusal. The CLI does not check CI itself.

## Evidence

Before the push (the CI-job rule of `CONTRIBUTING.md`):

- On this Windows machine, with `UV_CACHE_DIR` set to a new empty folder outside the repository, the
  same for both steps: `uv lock --refresh --dry-run --directory evals/kit/sandbox`, then
  `just eval-dry-run`, both green. The git identity step is not repeated. The output goes to
  `work/verifier/evidence/` and is quoted in the PR body.
- This one run is owed for the new job, not as a pre-push gate.

At the PR's pushed head, from the forge's check list:

- `just eval-dry-run (windows-latest)` ran and passed, with its duration stated;
- `just eval-dry-run (ubuntu-latest)`, the three `just check` jobs and
  `just scenario (ubuntu-latest)` listed with their results, macOS judged as today.

At the head under test, in the shipped files themselves:

- `.github/workflows/ci.yml` holds both dry-run jobs with the same work steps;
- `AGENTS.md`, `cr-driver.md`, `cr-ship.md`, `docs/gates.md` and `CONTRIBUTING.md` read as above, and
  a search for "before the first push", "first push" and "before any PR" over them finds no sentence
  that still asks the dry run or `just check` of this project's Driver before the push;
- `just check` green in CI covers the size guards.

Matrix (project rules against the shipped default), shown by the text of `cr-driver.md` and
`cr-ship.md`:

| project rules | before the first push |
| --- | --- |
| say nothing (shipped default) | the fast gate and the named pre-push checks, as today |
| say the PR's CI is the pre-push gate | no such run; a check they still name is run |

Only the first CI run can prove: that the dry run passes on a GitHub Windows runner (its system, git
settings and installed tools differ from this machine, and the dry run has never run there), and how
long it takes there. If it makes the whole run longer than today's longest job, say so in Known gaps.

The gain (15 min, 1.7 min of cost) is not proved by this CR: a later batch measures it by CR-580's
rule.

## Questions for the Chief of Staff

1. **Who gets the change?** Proposed above: the shipped cards keep today's pre-push run by default,
   and a project drops it only by writing so in its `AGENTS.md`; chantier does. The other choices:
   (a) no card change, only chantier's `AGENTS.md`, which ranks above the cards but leaves them
   saying the opposite; (b) CI becomes the default for every project that has CI, which moves other
   users' safeguard without their word. The answers do not say.
2. **Work outside a CR.** "Run `just check` before you hand back" also covers a session that hands
   work back with no PR. Proposed: CI satisfies it only when there is a PR; with none, `just check`
   is still run locally. Right?
