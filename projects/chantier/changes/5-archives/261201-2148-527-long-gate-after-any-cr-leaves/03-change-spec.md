# Windows long gate on main after any-cr-leaves-a-batch

## Goal

Prove, on the owner's Windows machine, that the long gate (`just scenario`) passes at a head of
`main` that holds `any-cr-leaves-a-batch` (CR-525), `t3-watcher-through-monitor` (CR-526) and the
CR-515 cards change. The three were merged with no local Windows long gate: CR-525 and CR-526 by
two waivers (answers 2 and 26 of CR-525, answer 18 of CR-526) that name this follow-up, CR-515
because no local Windows run ever covered it (answer 2 here). One run at one head covers all
three. A failure is fixed in this change request; a pass leaves a record and nothing else.

## What changes

Nothing by design: no file of the repository changes on a green run, no PR is opened.

### The run (owner's answers 1 and 2)

- The run is the existing command `chantier gate <this CR> scenario`, run by this CR's Driver from
  this CR's worktree. `scenario` is the one name `long_gate.commands` holds in the code
  repository's root `chantier.yaml` (`just scenario`). It is not a new command, a new gate name or
  a new CLI feature; `gate` already logs the run to `work/gates/<stamp>.log` of the CR's folder,
  its first line naming the CR, the branch and the full SHA, its last the result.
- The head under test is the head of `main` when the run starts, with this CR's worktree rebased
  on it and clean (`gate` refuses a dirty worktree). Before the run the Driver checks that the head
  holds the three changes: `git merge-base --is-ancestor f2035acc HEAD` (CR-525),
  `git merge-base --is-ancestor ef507e96 HEAD` (CR-526) and
  `git merge-base --is-ancestor 067362f1 HEAD` (CR-515). A head that lacks one is not the head to
  run on: the Driver rebases onto the current `origin/main`, never runs on the stale one. The full
  SHA the log records is quoted in the record below.
- It runs on Windows, locally. CI's `just scenario (ubuntu-latest)` job stays the pipeline's own
  coverage and is not this run (AGENTS.md: no Windows run covers the merged result of a stack).
- It starts first in batch-33, with no `after`, so that a red result is known early, before the
  stack's top gate (the owner's defaults for the night). Its worktree starts on main's head, not on
  the stack's top: with no `after` there is no carried work of CR-516 or CR-517, and the head under
  test is main's alone (last answer, point 2).
- No fallback: if `scenario` cannot run on this machine (a missing tool, a runner refusing), the
  Driver stops and reports the refusal with its exact text; it does not run another command, a
  subset of the scenario or the same gate on another machine.

### A green run

- The Driver records the run in `evidence/windows-long-gate.md` of the CR's folder: the log's
  first line (CR, branch, full SHA), its last line (the result), the three `merge-base` checks and
  their outcome, and the run's start and end times. The record holds no username and no home
  folder path: a log line that shows one is shortened or quoted with the path replaced.
- No PR, no commit, no push: the record stays in the planning folder. A green run ends with no
  diff, no PR and no round: the Driver hands the CR back with the evidence file and says that no
  change is to merge. The CR stays in batch-33, handed back, and leaves CR-524's waits by the
  Chief of Staff's `order after CR-524 --remove` (the owner's defaults, last answer, point 1).
- It leaves the batch by `order drop <cr> --note trash`, on the owner's own word at the morning
  report. The Chief of Staff asks nothing before that and chooses no destination. No new CLI verb,
  option or rail is added for it.

### A red run (the owner's answer 1)

- The failure is fixed here, in this CR, as a normal change request from then on: it gets rounds,
  a PR, CI and its own long gate at the fix's head, and it joins the batch's stack like the
  others. Only the fix's files change; the first red log stays in the CR's folder as the
  evidence of what failed.
- A cause that stays unfound after a time-boxed look is said in the PR's Known gaps, and the rest
  of the batch ships (the owner's defaults, general rules for the batch's stack). The Driver names
  the time box in its first note, not after.
- A fix keeps the batch's general rules: a card sentence is edited only where an old one becomes
  false, `AGENTS.md` only where a rule becomes false, and any test goes into an existing
  parametrized file within the 30 s allowance of `just test`.

## Decisions of the grill

| # | Decision | Answer |
|---|---|---|
| 1 | Run the local long gate (`scenario`) on Windows at the head of main that holds CR-525 and CR-526; a failure is fixed here | 1 |
| 2 | One run at main's head, also covering CR-515, which no local Windows long gate ever covered; it supersedes `run-the-long-gate-on-main-after-v0-15-1` | 2 |
| 3 | Destination: the running batch, batch-33 | 2 |
| 4 | It starts first, with no `after`, as the early warning for the stack's top gate | defaults answer |
| 5 | Green: the run's output is recorded in the CR's folder, no PR, and the CR leaves CR-524's waits | defaults answer |
| 6 | Red: fixed here, and the fix joins the stack like the others | defaults answer |
| 7 | A card sentence only where an old one becomes false; `AGENTS.md` only where a rule becomes false; tests parametrized in existing files (30 s of `just test`); a cause unfound after a time-boxed look goes in Known gaps and the rest ships | defaults answer |
| 8 | A green run ends with no diff, PR or round; the CR stays handed back with the evidence file, leaves CR-524's waits, and leaves the batch by `order drop <cr> --note trash` on the owner's word at the morning report; no new CLI verb | last answer, point 1 |
| 9 | Its worktree starts on main's head, not the stack's top; the Driver checks with `git merge-base --is-ancestor` that the head holds the three CRs | last answer, point 2 |

The defaults answer of `02-answers.md` (the night's defaults) and the answers to the spec-writer's two
questions (the last answer) were taken for the owner, on the word « Stop les questions » (2026-12-01), the
first from an advisor that read the code at 5776b305: decisions 4 to 9 are the Chief of Staff's
cautious defaults, not the owner's own words.

## Out of scope

- Any change to `gate`, `long_gate.commands`, the scenario or the cards on a green run.
- A Windows run for the stack's other CRs: CR-524's top-of-stack gate, and the gates the batch's
  waiver leaves, are the batch's own and owe their own runs.
- The Linux and macOS runs: CI's ubuntu job and the pipeline cover them as before.
- `run-the-long-gate-on-main-after-v0-15-1` (v0.15.1's waiver): superseded by this change
  request; it is retired by the Chief of Staff, not by this CR's Driver.

## Evidence

- `evidence/windows-long-gate.md` in the CR's folder: the log's first and last lines, the three
  ancestor checks, the times. Green means the log's last line says the gate passed at the full SHA
  of its first line, and `status` shows the gate passed at that head.
- Red: the failing log, the cause, and the fix's PR with its own passed long gate at the fix's head
  and the stack's CI green, as for any CR.

## Questions for the Chief of Staff

None open. The two questions of the first draft are answered (last answer, points 1 and 2) and
folded into "A green run" and "The run" above.
