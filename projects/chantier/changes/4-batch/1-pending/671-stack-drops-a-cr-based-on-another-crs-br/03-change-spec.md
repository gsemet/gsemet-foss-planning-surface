# A study placed in a stack stays in it; no repeated overdue reminder

## Goal

The owner's request (2026-12-19): four CRs whose PRs are based on one another are one stack. Every CR the stack driver places with `stack <cr>…` stays in the chain, the forge stack is made with all their PRs, and nothing drops out silently. The "stack overdue" reminder does not repeat when a stack driver has tried and the stack did not form.

## The cause (found while specifying)

The request suspected the hand-back kind. It is the CR's kind.

- In batch-15 of markdown-okf-schema-studio, CR-646 was `kind: study` with `pr: yes`. Its specification placed it in the stack, between CR-645 and the release work CR-640 (`5-archives/261219-0711-646-redo-performance-campaign-before-release/03-change-spec.md`, "Decisions", 1).
- `core/no_pr.py` `in_no_chain` is true for every study and every pruning CR, and `stacks.in_order` leaves those out of `chain`.
- `stack <cr>…` (`commands/delivery.py`) does not check this. It marks the study `stacked` and prints the names it was given, so the printed order and the recorded chain differ.

Reproduced on the record's functions with CR-647, CR-645, CR-646 and CR-640, all `stacked`:

| Kind of CR-646 | `chain` | Planned base of CR-640 | Word of CR-646 (ready, out of draft) |
| --- | --- | --- | --- |
| `study` or `pruning` | CR-647, CR-645, CR-640 | CR-645's branch | `PR in draft` |
| `change` | CR-647, CR-645, CR-646, CR-640 | CR-646's branch | `ready to merge` |

The other symptoms follow:

- `push --unit stack` refuses CR-646, because it is not in `chain`.
- CR-640 was working with its PR on CR-646's branch, so `off_place` reads it as off its place. `forge-stack create` stops before it and can send #750 alone, which GitHub refuses (HTTP 422).

Leaving studies out of the chain was deliberate: CR-623 `study-may-end-with-a-pr`, and CR-632 for pruning CRs. Neither CR's `02-answers.md` holds an owner's answer on it; for pruning it is recorded as settled by the Chief of Staff. This CR changes the rule only for a CR the stack driver places.

## What changes

All paths under `skills/chantier/scripts/cli/src/chantier/` unless said otherwise. `stacks.py` is at the 400-line limit of `tests/test_code_targets.py`, and `rails.py` (395) and `commands/driver_checks.py` (389) are near it: do not grow them past it.

### 1. A placed study or pruning CR stands in the chain

- `core/no_pr.py` `in_no_chain`: false for a study or a pruning CR that is `stacked` and has a PR recorded. It stays true for any other study or pruning CR. Update its docstring and those that repeat the rule (`stacks.in_order`, `start_on_for`, `start_base`, `rails.candidates`, `board/crs.py` `base_of`).
- Everything that reads `in_no_chain` then follows with no rule of its own: `chain`, `stack_base`, `off_place`, `push --unit stack`, `forge-stack`, `ready_word`, the chain check of `ship`, the board's base.
- `stacked` is already cleared by a hold, a park, a hand-back with no PR, a CR brought back and a change of mode, so a series or parallel batch keeps today's rule.
- `commands/driver_checks.py`: `check_release_branch` treats a placed study like any CR of the chain (its recorded head must be held by the branch the release starts on), and `_check_studies_merged` refuses only for a study with a PR that is not placed. Its message is unchanged.

Not placed, a study or pruning CR keeps today's rule: default branch, merged apart, no CR standing on it. It never makes a `take stack` due.

### 2. The hand-back kind

No change to `handback`. The word is derived from the record, so once CR-646 is in the chain it reads `ready to merge` when its PR and every PR under it are out of draft, and `PR in draft` otherwise, as for any CR of a stack.

### 3. `stack` never drops a CR silently

In `commands/delivery.py` `stack` and `commands/stack_rows.py`:

- `stack <cr>…` prints the chain's own order of the named CRs, read back from the record it has just written, not its arguments.
- A named CR that takes no place (a study or pruning CR with no PR, a release's fix, an ended CR, a release whose PR is merged) is not marked `stacked`. One line follows the order: `not in the chain: <cr> (<why>)`. The command still succeeds and places the others. Today's refusals (held, parked, handed back with no PR, dependency order, release side) stay.
- `stack` with no CR, and `take stack`, print one line for each open study or pruning CR with a PR that is not placed: `not in the chain: <cr> (<kind>, PR <link> on <base recorded by ship>): name it in "stack <cr>…" to place it`. The stack driver thus sees it before it orders the stack.

### 4. A CR that joins below the chain

CR-647, a fix on the default branch, joined under CR-645, whose PR was on the default branch and out of draft. `ship` of CR-645 was refused because its head carried CR-647's commit. The refusal is right: merging that PR would have merged CR-647's work too. Its advice was wrong for a stack.

- `commands/delivery.py` `_refuse_foreign`: the refusal stays, still recording nothing. When the batch is a stack, the CR is `stacked` and every foreign CR is below it in `chain`, the message gives the stack's way out: put the PR back to draft on the forge, `stack --draft <cr>`, ship again, then `forge-stack rebuild` (or `create` when no stack stands), which puts the PR on `<the CR below>`'s branch. It does not offer to rebase without those commits.
- In every other case the message is today's.

### 5. The overdue reminder does not repeat when the stack cannot form

D1. In `stack_upkeep.py`:

- Case: a `take stack` was recorded at or after the time the stack fell due, that stack driver was then cleared (`agents set stack -`), and the same CRs are still due. The stack did not form.
- In that case `overdue` gives none, so neither the watcher (`forge/watch_stack.py`, whose code does not change) nor `status` says `stack overdue` again. A restarted watcher stays silent too, because the rule is read from the events. Nothing new is recorded.
- `status` prints instead, once per call: `stack not formed: <crs> (<PRs>) left unplaced by the stack driver taken at <HH:MM>; read its hand-back`.
- The reminder counts again, from that moment, once one of the due CRs has a new `handback` ready or a new `ship` event after that take, or a CR newly ready joins the due ones.
- Unchanged: a stack due that no stack driver has taken is overdue after 30 minutes, told once per CR and run. The `take stack now` step line of `status`, `next` and `judge` also stays: it is the way to try again.

### 6. Cards and rules

Keep the cards' total size within the limits of `tests/test_help_topics.py`; if a figure must rise, raise it by the measured growth only and say so in the PR.

- `skills/chantier/references/topics/study-pr.md`: the PR sits on the default branch unless the stack driver places the study; then `note rebase: stacked on <cr below>` applies as `help retake-stack` says.
- `skills/chantier/references/pruning-driver.md`: the same, in one clause.
- `topics/stack-restack.md`, "Ordering": name a study or pruning CR with a PR when another CR's PR is based on its branch or its own PR is on another CR's branch; `not in the chain:` lines name them.
- `topics/watcher-events.md`, the `stack overdue` line: not told again after a stack driver ended without placing those CRs.
- `CONSTITUTION.md`, the watcher's `stack overdue` sentence: add the same exception.
- `scenario/README.md`, "Coverage": one bullet for the new case, with its unit and tests.

## Decisions

- D1 (the Chief of Staff's default, not the owner's answer; reviewed at the PR): reproduce in the scenario first, then fix; the overdue-stack reminder does not repeat when the stack cannot form.

## Out of scope

- A study or pruning CR joining a stack by itself, or making a `take stack` due.
- Any change to series and parallel batches.
- A new forge call, git write or recorded field.
- `forge-stack create` refusing a one-PR stack before it calls GitHub.
- Repairing batch-15: it is closed and its PRs are merged.

## Evidence

1. **Reproduced first.** A new case in `scenario/run_scenario.py`, in the `stack` unit (GitHub), written before the fix and run once on the unfixed code; its failing checks are kept in the CR's `evidence/`. The case:
   - A stack batch with B, a study S (`kind: study`, `pr: yes`, after B) and T; each PR is based on the branch below it. A fix A on the default branch is then added and placed below B. S is handed back `ready`.
   - `stack A B S T` and then `stack` both read `A → B → S → T`, and T's base is S's branch.
   - `push S --unit stack` is accepted.
   - S reads `ready to merge` once its PR and those under it are out of draft.
   - `ship B`, with its PR on the default branch, out of draft and holding A's commit, is refused with the stack's way out. Following that text ends with B shipped.
   - `forge-stack create` sends the four PRs in one call, bottom first, and `forge-stack show` passes.
   - `scenario/fake_gh.py` refuses a stack of fewer than two PRs, as GitHub did (`2 items required; only 1 was supplied`, HTTP 422).
2. **Tests**, few and parametrized:
   - `test_study_stack.py`: a placed study and a placed pruning CR stand in the chain and carry the CR above; the existing cases (not placed) pass unchanged; a release starts over a placed study whose head its branch holds, and is still refused over one that is not placed.
   - `stack <cr>…` naming a study with no PR prints `not in the chain:`, leaves it unmarked and places the others.
   - `test_stack_due.py`: no overdue after a take that ended without placing the CRs, and the `stack not formed` line; overdue again after a new `ship` or ready hand-back; the existing overdue cases pass unchanged.
   - `test_watch_stack.py`: a second watcher run says nothing in that case.
3. **Gates**: the project's own (`AGENTS.md`). This CR changes the CLI, the cards and the scenario, so it owes the long gate `scenario`, on Windows too as that file says. The PR states the `stack` unit's time against its 750 s budget.

## Questions for the Chief of Staff

1. **Reversal.** Section 1 lets a study or pruning CR stand in a stack when the stack driver places it, against the specifications of CR-623 and CR-632. Written so because it is what the owner's request expects. Confirm, or should `stack` refuse such a CR and say it is merged apart?
2. **Crash.** The events do not tell a stack driver that found the stack impossible from one that crashed. After a crash, section 5 leaves only the `stack not formed` and `take stack now` lines, with no watcher wake. Is that accepted, or should the watcher tell it once more after such an end?
3. **Which case repeated that night.** Batch-15's event log is not in its archive, so the exact state behind the repeated reminder is not proved. Section 5 covers an attempt that failed. It leaves the case accepted in `stack-overdue-wake-Q6`: a restarted watcher may tell once more a stack nobody has tried to make. Is that enough?
