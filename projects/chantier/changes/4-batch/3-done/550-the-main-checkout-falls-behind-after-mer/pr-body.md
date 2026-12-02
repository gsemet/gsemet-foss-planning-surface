## Summary

After a merge is recorded, the main checkout of a project (the copy that runs chantier's cards and CLI, and that evals and releases are cut from) is meant to be fast-forwarded to its remote's default branch. In one batch that step was never run for 29 recorded merges, nothing said so, and the checkout ended 35 commits behind its remote. This change makes such a lag impossible to miss: `status` states it in one line, the `next:` line printed after `order merged` names the post-merge step when the checkout is behind, and the cards that own the step say it is a duty after every recorded merge, that a skip must carry its true reason, and that an eval stops it only when the session that launched the eval says so. The CLI still never fast-forwards anything itself.

## Deliverables

`status` (full form and `--since`) prints one new line right after the watcher line, whenever the checkout is behind its remote-tracking branch:

```text
main checkout: 3 behind origin/main (as of the last fetch)
```

`order merged` appends the step to its `next:` line when the checkout is behind, and says nothing when it is level or unreadable:

```text
next: <first due item>; the main checkout is 3 behind origin/main: `help main-checkout`
```

```mermaid
flowchart LR
    A[order merged recorded] --> B{checkout behind its remote-tracking ref?}
    B -- no or unreadable --> C[next: line unchanged]
    B -- yes --> D[next: line names the step]
    D --> E[session runs help main-checkout]
    E --> F[fast-forward, or a note with the true reason]
    G[status] --> H[main checkout: n behind ... line]
    H --> E
```

Choices made:

- The line reads the remote-tracking ref only (`git rev-parse`, `git rev-list --count`): no fetch, no network, no git write. It can understate the lag until something fetches, so it says `(as of the last fetch)`.
- It shows in any mode, not only chantier's own dev mode, and only when there is a lag; any failure to read prints nothing and never changes `status`'s exit code.
- No automatic "an eval is running" signal is built. The session that launches an eval tells the steering session the main checkout must not move for the run's length; only that word stops the step (note: `main checkout: not fast-forwarded: eval running`). Without it the step runs.

## Blast radius

Grade: 1. A new read-only line in `status` and one extra clause in one `next:` line, plus card wording and tests; a plain `git revert` restores the previous behaviour.

## Autonomous decisions

- The checkout's remote and default branch are read from what `open` recorded for the batch, then from the project's configuration, then from the remote's HEAD: the batch record keeps them in its settings.
- The `order merged` next-line tests live in `test_main_checkout_line.py` rather than `test_next_advice.py`, which would otherwise pass the repository's 400-line file limit.
- The brief size ceilings are raised for both the Foreman (6,800 to 6,900 bytes; now 6,848) and the Chief of Staff (9,100 to 9,300 bytes; now 9,272), because both cards gained one line.
- The same lag wording was added to `topics/status-notes-more.md`, the page that names the `main checkout:` note, besides `steering-reports.md`.
- The scenario's `fast_forward` docstring was reworded to match the new step 1; its code is unchanged.

## Known gaps

- The `main checkout:` line prints right after the watcher lines, as specified; with no watcher running it sits above the `watch: not running` line, which the CLI always keeps last.
- The "first due item; the main checkout is …" form of the `next:` line was proved by the in-process tests only: the scratch batch used for the real run had nothing due.

<details>
<summary>Details</summary>

## Changes

- `commands/checkout_line.py` (new): `main_checkout_lag` and `main_checkout_line`, read-only, never raising.
- `commands/batch_status.py`, `commands/batch_status_since.py`: print the line after the watcher line.
- `commands/next_lines.py`, `status/advice.py`: `order merged` appends the step to its `next:` line when the checkout is behind; `order done` and a Chief of Staff's order in a Foreman's batch are untouched.
- Cards: `topics/main-checkout.md` (duty after every recorded merge, a skip with no reason is a defect, an eval stops it only on the launching session's word), `chief-of-staff.md` (the launch word), `foreman.md` ("You own" line), `topics/merge.md`, `topics/stack-merge.md`, `topics/direct-mode.md`, `topics/steering-reports.md`, `topics/status-notes-more.md`, `topics.json` (trigger).
- Tests: `test_main_checkout_line.py` (new), `test_card_homes.py`, `test_brief_bytes.py`.

## Human decisions

- The step stays a convenience that still skips with no workaround, but a skip is never silent: it carries its true reason, and a skip with no reason is a defect.
- The CLI does not fast-forward by itself; no new git write.
- The line shows whenever the CLI can name the main checkout and read how far behind it is, in any mode, and says "as of the last fetch".
- No automatic eval signal: the launching session's word stops the step.
- The `next:` line of `order merged` names the step when the checkout is behind.

## Impacts

Steering sessions see `main checkout: <n> behind …` at every `status` when the checkout is behind; no visual change otherwise.

## Test plan

- [x] New or changed tests at `6cf0030`: `test_main_checkout_line.py` (new: the line, the read-only guarantee, the `next:` clause) and `test_card_homes.py` (the card sentences) assert behaviour the previous code lacks; `test_brief_bytes.py` only raises two size ceilings
- [x] Local gates at `6cf0030`: `just check` pass (3411 passed, 39 skipped); `just eval-dry-run` pass (31 of 31 cases as expected)
- [x] Evidence at `6cf0030`: on a scratch repository with a bare remote, left 2 commits behind after a fetch, the real CLI's `status` and `status --since 0` print `main checkout: 2 behind origin/main (as of the last fetch)`, `order merged` prints `next: the main checkout is 2 behind origin/main: \`help main-checkout\``; after a fast-forward neither prints it; `order done` prints no mention
- [x] Review: approved at `8a052bb` (the round's diff, committed as `6cf0030`)
- [x] Verified at `6cf0030`
- [x] Long gate (`just scenario`) passed locally on Windows at `6cf0030`
- [x] CI green at `6cf0030`: `just check` on ubuntu, macos and windows, `just eval-dry-run` and `just scenario` on ubuntu, all pass (`gh pr checks 531`)

## Internal references

CR-550 main-checkout-lag, batch-33.

</details>
