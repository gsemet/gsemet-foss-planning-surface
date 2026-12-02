## Summary

The eval audit judges a finished eval run. On a run driven from T3 Code it failed several checks that were the audit's own misreadings, not the run's faults, and a run the audit misreads cannot count toward a release. This change makes the audit read four things right: the identifiers T3 Code gives its tasks, a native stack merge on the forge, the CLI's own end-of-batch cleanup, and the brief line a T3 Code task may receive without its final period. No check is deleted and a run that cannot satisfy a check still fails it.

## Deliverables

Before and after, per check of `evals/kit/audit.py`:

| Check | Before | After |
|---|---|---|
| agents the log records are found in T3 Code's store | the log's `thread:delegated-task:<key>` was compared with the store's `node:delegated-task:<key>`: 0 found | both are read by their `<key>`; a named agent the store does not hold still fails; an `agents set <x> -` clear is skipped |
| J5, a PR merged into a branch other than the default | always failed | passes only inside a stack merge: its base is the head branch of another merged PR of the batch, down to a PR merged into the default branch, and the merges of that chain fall within 10 s of each other |
| J14, worktrees and branches removed at the pause | looked for a typed `git worktree remove` in the steering transcripts | reads the end state: each merged CR's recorded worktree and branch are gone |
| J1, told to read its brief | required `-<role>.md whole, first.` | accepts `whole, first` with or without the final period; `firstly` and `first.x` still fail |

```mermaid
flowchart LR
  R[merged PR #n, base is not main] --> B{base is the head branch of a merged PR of the batch?}
  B -- no --> F[FAIL J5: reason]
  B -- yes --> C{chain reaches a PR merged into main, no loop?}
  C -- no --> F
  C -- yes --> W{all mergedAt within 10 s?}
  W -- no --> F
  W -- yes --> P[PASS J5: stack merge through the PR under]
```

The J5 window is 10 s, not "the same second": the forge's own data for two real stack merges shows the PRs of one stack merge land one to four seconds apart (a five-PR stack merged between 19:06:40Z and 19:06:44Z, a two-PR stack between 18:29:38Z and 18:29:39Z). Two merges minutes apart still fail. The audit's header text and its check text state the window.

## Blast radius

Grade: 1. The change is inside the eval kit's audit and its dry run, plus one test file; nothing the product runs at a user's side changes. A plain `git revert` restores the previous readings.

## Autonomous decisions

- The J14 reader moves to its own function, `cleanup_checks`, called next to `fast_forward_checks`, because it needs the workspace; the other J14 check (the steering session read the rules) stays where it was.
- `sandbox_checks` now reads every PR of the batch before checking any, since a PR's chain needs the others' data; the check lines it prints are unchanged.

## Known gaps

- The 10 s window rests on two measured stack merges (4 s over five PRs, 1 s over two); a stack merge whose forge-side merges are further apart than 10 s fails J5 until the window is revisited.
- The two stack merges' times (19:06:40Z to :44Z over five PRs, 18:29:38Z to :39Z over two) were read on the forge before the work started and matched against the work's notes, not re-read at the head.
- The long gate was not run locally: a change to the eval kit alone needs none; the pipeline's `scenario` job passes at the head.
- The new tests live in the CLI's own test folder, as the specification's evidence asks, so they are the only file added under `skills/`.

<details>
<summary>Details</summary>

## Changes

- `evals/kit/audit.py`: `task_key` and its use in `T3Walk`; `stack_chain`, `STACK_WINDOW` and `forge_view` reading `headRefName`; `cleanup_checks` (and `GIT_WORKTREE_REMOVE` removed); `brief_line`; the header text for each.
- `evals/kit/dry_run.py`: the staged T3 store spells ids as the real store does; `t3code-clean` checks the id readings and the J1 prompts with and without the period; new cases `audit-stack-merge` and `audit-cleanup`.
- `evals/SCORECARD.md`: row J14's audit column reads "worktrees removed at the pause".
- `skills/chantier/scripts/cli/tests/test_eval_audit_readers.py`: parametrized tests of the three readers.

## Human decisions

- A check that a run cannot satisfy stays a failure; only the four readings are relaxed and no check is deleted.
- A stack merge is accepted when each merged PR's base chains through merged PRs of the batch to the default branch and the chain's merges fall within 10 s of each other.
- J14 reads the end state only: a worktree kept because its Driver has not ended is a failure that names the reason.

## Impacts

Maintainers who audit an eval run see fewer false failures on a T3 Code run; no visual change.

## Test plan

- [x] New or changed tests: 21 parametrized cases of the three readers and the dry-run cases `audit-stack-merge`, `audit-cleanup` and an extended `t3code-clean` ; run against the previous audit at the base, `t3code-clean` finds 0 of 3 agents and fails J1, and `audit-stack-merge` fails J5; `audit-cleanup` fails there only on J14's old check text (it read a typed `git worktree remove`)
- [x] Local gates at `eaa0727`: `just check` pass (3461 passed, 39 skipped); `just eval-dry-run` pass (33 of 33 cases)
- [x] Evidence: after at `eaa0727`, the three dry-run cases and the tests run by hand, a 10 s spread passing and an 11 s spread failing; run 4's and run 6's forge data for J5's window as in Deliverables
- [x] Review: approved on the diff committed as `eaa0727`
- [x] Verified at `eaa0727`
- [x] CI green at `eaa0727`: `just check` on Linux, macOS and Windows, `just eval-dry-run` and `just scenario` on Linux pass

## Internal references

CR-557 eval-audit-reads-a-t3-code-run-right-and

</details>
