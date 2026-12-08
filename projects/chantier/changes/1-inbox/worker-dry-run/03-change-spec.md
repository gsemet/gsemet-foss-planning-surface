# Leave the eval dry run to the Driver's pre-push run and to CI

## Goal

A CR spends less time waiting on gates: the Coder, the Inspector and the Verifier no longer run
the eval dry run (`just eval-dry-run`). It still runs before the push (the CR Driver) and in CI
(the job `just eval-dry-run (ubuntu-latest)`).

## Why

Entry 1 of the program of CR-580 (`cr-dev-speed`), measured on batch-33 (59 CRs, median 94 min
from go to ready):

- the workers' own dry runs cost a mean 10.7 min per CR, about 11 min (12 %) off the median;
- 29 of the 59 CRs spend a median 17.2 min on the dry run; 30 spend next to none;
- the workers' share: Coder 8.0, Inspector 1.7, Verifier 0.7 min per CR (mean);
- one whole run takes 443 s on the idle Windows machine, 1.8 min median on CI's ubuntu job.

## Decisions

From `02-answers.md`:

1. The user validates the program of CR-580 and wants its changes in batch-34 (2026-12-08).
2. CI as the pre-push gate (entry 4): yes, a red may be found after the PR exists instead of
   before (2026-12-08). Entry 4 is a CR of its own; this CR does not move the Driver's run.
3. Settled by the Chief of Staff on the writer's recommendations, told to the user, who may
   change them (2026-12-08):
   - a. On a CR that changes the eval kit or adds a case, the Coder and the Verifier may still
     run single cases (`dry_run.py --case <name>`); only the whole run is left to the Driver and
     CI.
   - b. The PR body's proof for an eval-kit change is CI's `eval-dry-run` job at the pushed head.
   - c. The empty-cache run that a change of that job's steps owes is run by the Driver.

Spec critic: no, wording only. Destination: running batch batch-34.

## What changes

Wording only: three role cards and two documents. No code, no agent file, no CI file, no
`AGENTS.md` rule.

### The cards (`skills/chantier/references/`)

The cards are shipped to every project, so they name no command of this one. They state one
general rule: **a check the project's rules ask only of the Driver before the first push, or of
CI, is not this worker's to run**. It holds also when the specification, the round's note or the
evidence plan lists that check as evidence (CR-581's workers ran the dry run that way).

Three limits the wording must keep:

- The rule covers the whole check. On a CR that changes the eval kit or adds a case, the Coder
  and the Verifier may still run single cases of it (`evals/kit/dry_run.py --case <name>` here).
  The cards say this in general words (a single case of such a check may be run when the CR
  changes what it checks or adds a case); `CONTRIBUTING.md` names the command. The permission is
  the Coder's and the Verifier's, not the Inspector's.
- A check the rules also ask of every worker stays theirs. Here `AGENTS.md` asks `just check`
  "before you hand back" and again of the Driver before the first push: workers keep running it.
- The long gate and `just mod` keep their own rules, unchanged.

Per card:

- `coder.md`: add the rule beside "One `Gate:` line per gate run (the fast gates named in the
  project's rules)". The Coder writes no `Gate:` line for a check it does not run.
- `inspector.md`: add the rule, and that the missing run or record of such a check is not a
  `blocking` item. The Inspector reviews before the Driver's run exists. The rule on `just mod`
  in the gate record stays as it is.
- `verifier.md`: add the rule beside "Cite the gate pass by its log's first line and
  `$CHANTIER handoff <cr>`". For such a check the Verifier does not rerun it; it cites what
  exists at the head: the Driver's `before first push at <sha7>: <command>: pass` note with its
  log, and the forge's check list. This is stated as an exception to "their notes and green CI
  are not proof", for these checks only. A claim carried this way names the SHA it was run at.

Each of the three briefs stays within its figure in
`skills/chantier/scripts/cli/tests/test_brief_bytes.py` (coder 4,200, inspector 4,500, verifier
6,400 bytes): the sentences are short, and other wording of the same card is tightened if needed.
No figure is raised.

### The documents

- `CONTRIBUTING.md`, "Daily work": the sentences "A change to the eval kit (`evals/kit/`) runs
  `just eval-dry-run`" and "So does a change under the CLI's `src/` … before its first push" say
  who runs it in a batch: the CR's Driver before the first push, and CI; not the Coder, Inspector
  or Verifier. A cards-only change still does not owe it. It also says that the Coder and the
  Verifier may run single cases (`dry_run.py --case <name>`) on a CR that changes the kit or adds
  a case.
- `CONTRIBUTING.md`, the rule for a change that adds a CI job or changes its steps: "The output is
  the Verifier's evidence … quoted in the PR body" is kept for other jobs. For the
  `eval-dry-run` job, the empty-cache run is the Driver's, before the push; its output is still
  kept and quoted in the PR body.
- `evals/README.md`, "Changing the kit":
  - first bullet: a change to `evals/kit/` still passes `just eval-dry-run` at its pushed head.
    The proof quoted in the PR body is CI's `just eval-dry-run (ubuntu-latest)` job at that head,
    no longer an output kept as the Verifier's evidence;
  - second bullet (a kit change that adds a CI job or changes its steps): when the steps are
    those of the `eval-dry-run` job, the Driver runs them with the empty cache before the push,
    and the output is quoted in the PR body. This is a different proof from the first bullet's.

## What stays the same

- `AGENTS.md`: it already asks the dry run of the Driver only, for a change under the CLI's
  `src/` or `evals/kit/`.
- `cr-driver.md` and `topics/cr-ship.md`: the Driver's checks before the first push.
- `.github/workflows/ci.yml`: the `eval-dry-run` job.
- `agents/` and `com.github.copilot/agents/`: their bodies point at the cards.

## What this gives up

- A dry-run failure is found at the Driver's run or in CI instead of during a round. It then
  costs one more round. The study found no failure that nothing later would catch.
- After the first push, a later round's head gets the dry run from CI only, on ubuntu: the
  Windows run a worker may have done at that head is no longer there.
- Guard, as the program gives it: inspection rounds per CR, NOT VERIFIED verdicts per CR, red
  `main`. Baseline of batches 32 and 33: 1.91, 0.64, 0 of 63.

## Out of scope

- The Debugger, which may need the dry run to prove why it is red, and the Conflict resolver,
  which runs the fast gate: the program names neither.
- The Driver's own pre-push run and a Windows dry-run job in CI (entry 4, `ci-is-the-gate`).
- The workers' `just check` and targeted tests (entry 3, `targeted-tests`), which touches the
  same Coder and Inspector cards: the two changes must keep both rules.
- The workers' long-gate runs (entry 5), the parallel dry run (entry 6), CI shards (entry 2).
- Eval campaigns and `evals/kit/dry_run.py`.

## Evidence

At the pushed head:

- `coder.md`, `inspector.md` and `verifier.md`, read as shipped, each hold the rule; the diff
  shows no change to `AGENTS.md`, `ci.yml`, `cr-driver.md`, `cr-ship.md` or the agent files.
- `$CHANTIER brief coder|inspector|verifier <cr>` (the checkout's CLI) prints briefs that carry
  the rule; `test_brief_bytes.py` passes with its figures unchanged.
- `CONTRIBUTING.md` and `evals/README.md` read as above, with no sentence left that asks one of
  the three workers to run the whole dry run.
- `coder.md` and `verifier.md` allow a single case as above.
- `just check` passes. The long gate `scenario` is owed as for any change to the cards.
  `just eval-dry-run` is not owed (cards and docs only).
- No new test.
- No host or default matrix: the rule is the same on every host.

The time gained is not proved by this CR: it is measured on later batches by the study's rule
(median go to ready).

## Open questions for the Chief of Staff

None.
