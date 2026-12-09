# Let CI be the pre-push gate, with a Windows dry-run job

## Goal

A CR's pull request opens sooner. In a project that says so, as chantier does, the CR's Driver no
longer runs the whole checks on its own machine before the first push: the pull request's CI is that
gate. chantier's CI gains one Windows job for the eval dry run, so the dry run is still run on
Windows.

The user accepts the price: a red may be found after the PR exists instead of before. It then costs
a round and one more CI run.

## Source

Entry 4 of the program of CR-580 (`cr-dev-speed`): `experiments/04-program.md`, with its figures in
`experiments/02-gates.md` (c). Estimates, none tried:

- about 15 min off the median go-to-ready of batch-33;
- 7 of the 64 CRs of batches 32 and 33 left a red that would now be found by CI, about 1.7 min per CR
  on average, not taken off the 15. This figure is likely low: it does not count the reds that
  `targeted-tests`' selection misses and the Driver's whole run would have caught before the push;
- in the records read, the only red local runs CI could not have met came from the machine's
  `NO_COLOR` (CR-515, CR-567), no defect of the product, provided the Windows dry-run job exists;
- precision guard: red `main`, inspection rounds per CR.

## Decisions

1. The user validates the program and wants its changes in batch-34 (2026-12-08).
2. CI is the pre-push gate (entry 4): a red may be found after the PR exists instead of before
   (2026-12-08).
3. The project chooses (2026-12-08): the shipped CR Driver card and the `cr-ship` topic keep the
   pre-push run by default; a project drops it by saying so in its `AGENTS.md`, as chantier does.
4. Settled by the Chief of Staff and told to the user: "check before you hand back", for work with
   no PR, stays a local `just check`.

Spec critic: yes, a safeguard moves from before the PR to the PR's CI. Destination: the running
batch, batch-34.

## Order

After `worker-dry-run` (CR-587), `targeted-tests` (CR-586) and `ci-shards` (CR-585). They edit the
same rules, cards, documents and pipeline file. Read each text at the head under work and keep what
those three CRs changed. What this CR replaces is named below; the rest of their text stays. Texts
quoted below are those of main `076a3dce` or of those CRs' specifications.

## Changes

### Pipeline: `.github/workflows/ci.yml`

- The eval dry run also runs on `windows-latest`, as one more job, shown as
  `just eval-dry-run (windows-latest)`.
- It does the same work as the ubuntu job: checkout, `uv`, `just`, the git identity, the warm-up
  `uv lock --refresh --dry-run --directory evals/kit/sandbox`, then `just eval-dry-run`.
- It runs on the same events as the other jobs and can fail the run (no `continue-on-error`).
- `just eval-dry-run (ubuntu-latest)` keeps its name and steps. The other jobs, `ci-shards`' check
  shards included, do not change.
- A fault of `evals/kit/dry_run.py` or of the kit that only the Windows runner shows is fixed in
  this CR: the job must be green at the PR's head. No case is skipped or removed for Windows.
- No branch protection change: on 2026-12-08 GitHub's API answered "Required status checks not
  enabled" for `main`, and listed no ruleset.

### Project rules: `AGENTS.md`

- The bullet "Before a CR's first push, its Driver runs `just check` in the worktree … also runs
  `just eval-dry-run` there. A cards-only change does not owe it." is replaced by a rule that says:
  - the PR's CI is this project's pre-push gate: a CR's Driver runs neither `just check` nor
    `just eval-dry-run` before the first push; it still rebases first;
  - the jobs that stand in are every `just check` job of the three systems, shards included, and
    `just eval-dry-run` on ubuntu and on Windows, read from the forge's check list at the PR's
    pushed head and judged as today (macOS still never fails the run);
  - a red one that is the CR's is a round.
- In the first bullet, as `targeted-tests` leaves it, replace the Driver clause only, in "Everyone
  else, the CR's Driver and a session outside a batch included, runs `just check`":
  - the CR's Driver does not run it: for a CR with a PR, the `check` jobs at the PR's head are its
    check;
  - work handed back with no PR is still checked by a local `just check`;
  - the worker clause (`just check-changed <base>`), the clause for a session outside a batch and
    "it must pass on Linux, macOS and Windows" stay.
- Unchanged: the long gate rules (the pipeline's `just scenario (ubuntu-latest)` job and the local
  Windows `chantier gate <cr> scenario` before ready to merge), `just mod` for `hooks/` and
  `types/`, merge by rebase when CI is green.

### Cards and topics (shipped to every project)

The pre-push run stays the default. A project whose rules say that the PR's CI is its pre-push gate
has none. The shipped texts name no command of this project.

- `skills/chantier/references/cr-driver.md`, the bullet "Run yourself, never through `gate`: before
  the first push, the project's fast gate and pre-push checks at the rebased committed head …": add
  that exception. Its second half (the check the rules ask of a CR exempt from the long gate) does
  not change.
- `skills/chantier/references/topics/cr-ship.md`, the bullets "Then `rebase` … the checks before the
  first push, the long gate …" and "Before the first push, run the project's fast gate and any
  pre-push check its rules name …": same exception. With it there is no such run and no
  `before first push at <sha7>` note for it. A pre-push check the same rules still name is run and
  noted as today. `rebase`, the long gate, push, draft PR, `ship`, CI and `verifier` stay.
- `skills/chantier/references/topics/init-checks.md`, line 3 ("declare a fast gate (after every
  round and before the CR's first push)"): the same exception for the second moment. A project that
  makes CI its pre-push gate still declares a fast gate.
- `skills/chantier/references/verifier.md`: `worker-dry-run` has the Verifier cite, for a check it
  does not rerun, the Driver's `before first push at <sha7>: <command>: pass` note with its log, and
  the forge's check list. Reword: the note and its log are cited only where a pre-push run exists;
  else the forge's check list at the head. The claim still names the SHA it was run at.
- `skills/chantier/references/pr-template.md`, Test plan, the box "Local gates at `<sha7>`": the box
  stays and is never deleted. In such a project it holds only what did run locally at that SHA (a
  local long gate, a check the rules still ask before the push), with the results. With nothing run
  locally, it says "None: the PR's CI is the pre-push gate". CI's results are not repeated there:
  the "CI green at" box holds them. Its comment says so; the default stays as it is.
- Size guards. `skills/chantier/scripts/cli/tests/test_help_topics.py` holds each topic's size
  (`cr-ship=3388`, `init-checks=1598`); a topic that grows past its figure changes it in the same
  PR. `skills/chantier/scripts/cli/tests/test_brief_bytes.py` holds each brief's size
  (`"cr-driver": 8_300`, and `"verifier": 6_400`). Prefer rewording to adding text, so that no
  brief figure rises.
- The agent files of both hosts, `roles.yaml` and the CLI's code do not change.

### Docs

- `docs/gates.md`, "The fast gate": the sentence "The Driver also runs it once more before the CR's
  first push" gets the exception, in one sentence: a project may write in its `AGENTS.md` that the
  PR's CI is its pre-push gate.
- `CONTRIBUTING.md`, "Daily work":
  - the command list: `just check` "run before any PR", and `targeted-tests`' line for
    `just check-changed` ("`just check` stays the run before any PR"), no longer ask a local run
    before a CR's PR. In a batch, CI is that run; work with no PR is checked locally.
  - `worker-dry-run`'s sentences on who runs the eval dry run in a batch ("the CR's Driver before
    the first push, and CI") are rewritten: CI alone, on ubuntu and Windows; not the Driver, Coder,
    Inspector or Verifier. Its permission for the Coder and the Verifier to run single cases
    (`dry_run.py --case <name>`) stays.
  - The line on the protected `main` names `just eval-dry-run` on Linux and Windows, and keeps
    `ci-shards`' words on the shards.
- `CONTRIBUTING.md`'s rule for a change that adds a CI job or changes its steps (run its steps once
  locally on an empty uv cache) stays, as `worker-dry-run` words it: for an `eval-dry-run` job, the
  Driver runs it before the push. It proves the job's steps; it is not a pre-push gate.
- `evals/README.md`, "Changing the kit": no change by this CR; it keeps `worker-dry-run`'s text.

## Out of scope

- What the Coder and Inspector run, and what the Verifier reruns (`worker-dry-run`,
  `targeted-tests`).
- Splitting CI jobs into shards (`ci-shards`).
- The local long gate: how often it runs, and moving it to CI (entries 5 and 7 of the program).
- Running dry-run cases in parallel (entry 6).
- The release procedure and its `just release` recipe, which runs `just check`.
- The macOS `check` jobs' `continue-on-error`, and branch protection.
- A new CLI command, setting or refusal. The CLI does not check CI itself.
- A local run before later pushes: they are covered by CI, as `targeted-tests` already settled.

## Evidence

This CR's own Driver follows the rules in force on `main`: the new rule applies once merged.

Before the push (the CI-job rule of `CONTRIBUTING.md`, run by the Driver):

- On this Windows machine, with `UV_CACHE_DIR` set to a new empty folder outside the repository, the
  same for both steps: `uv lock --refresh --dry-run --directory evals/kit/sandbox`, then
  `just eval-dry-run`, both green. The git identity step is not repeated. The output is kept and
  quoted in the PR body.

At the PR's pushed head, from the forge's check list:

- `just eval-dry-run (windows-latest)` ran and passed, with its duration stated;
- `just eval-dry-run (ubuntu-latest)`, every `just check` job of the three systems, shards included,
  and `just scenario (ubuntu-latest)` listed with their results, macOS judged as today.

At the head under test, read in the shipped files themselves:

- `.github/workflows/ci.yml` holds both dry-run jobs with the same work steps;
- `AGENTS.md`, `cr-driver.md`, `cr-ship.md`, `init-checks.md`, `verifier.md`, `pr-template.md`,
  `docs/gates.md` and `CONTRIBUTING.md` read as above;
- a search of those files for `just check`, "first push" and "before any PR" finds no sentence that
  still asks `just check` or the eval dry run of this project's CR Driver before the push, and none
  that asks `just check` of it at hand-back for a CR with a PR;
- `$CHANTIER brief cr-driver|verifier <cr>` (the checkout's CLI) prints briefs that carry the new
  wording;
- the two size tests pass, in the worktree and in CI's `check` jobs.

Matrix (the project's rules against the shipped default), shown by the text of `cr-driver.md`,
`cr-ship.md`, `verifier.md` and `pr-template.md`:

| project rules | before the first push | Verifier cites | "Local gates" box |
| --- | --- | --- | --- |
| say nothing (shipped default) | the fast gate and the named pre-push checks | the pre-push note and the check list | the runs and results |
| say the PR's CI is the pre-push gate | only a check they still ask before the push | the check list; a note only for a run that exists | what ran locally, else "None: …" |

Only the first CI run can prove that the dry run passes on a GitHub Windows runner (its system, git
settings and installed tools differ from this machine, and the dry run has never run there), and how
long it takes there. If it takes longer than every other job of that run, say so in Known gaps.

The long gate `scenario` is owed as for any change to the cards.

The gain (15 min, 1.7 min of cost) is not proved by this CR: a later batch measures it by CR-580's
rule.

## Questions for the Chief of Staff

None.
