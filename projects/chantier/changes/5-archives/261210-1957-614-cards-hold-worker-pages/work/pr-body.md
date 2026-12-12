## Summary

Almost every Inspector and Verifier read the same help pages through an extra call: that was start text, not a rare case. The cards now hold it, so those calls go away.

## Deliverables

- The Inspector's card holds the audit of the PR description, the host and default matrix rule and the review of a move; the `inspector-audit` help page is gone.
- The Verifier's card holds the check of the PR description and the look at an image; the `verifier-description` help page is gone. `pr-images` stays a page for the Drivers.
- `worker-shell` no longer repeats what the cards and the floor already say, and the ten worker cards now say when to read it.

| What (bytes) | Before | After |
|---|---|---|
| Verifier start brief | 6545 | 8555 |
| Inspector start brief | 4562 | 5500 |
| `help worker-shell` | 1933 | 1492 |

## Blast radius

Instructions read by agents, and their tests; no CLI code. A plain `git revert` restores the previous cards and pages.

Grade: 1

## Autonomous decisions

- Every rule of the two removed pages is kept, so the Verifier's start brief grows by about 2.0 KB, more than the 1.5 KB aimed at: cutting further would drop detail from the lists.

## Known gaps

- `references/review-step.md` still ends its shell line with "rare: `help worker-shell`": the specification names the ten worker cards only.
- **UNVERIFIED:** the expected saving (about 45 `help` calls fewer per cost-eval run, about 60,000 characters fewer read) is an estimate; only a cost eval can measure it.

<details>
<summary>Details</summary>

## Changes

- `references/inspector.md`, `references/verifier.md`: the moved rules.
- `references/topics/`: `inspector-audit.md` and `verifier-description.md` deleted, `worker-shell.md` trimmed, two Verifier pages now point at the card for the look at an image; `references/topics.json` follows.
- The ten cards with a `Shell:` line: a "when to read" ending.
- `test_help_topics.py` pins one phrase per moved rule; `test_brief_bytes.py` figures raised or set.

## Human decisions

- The user asked for this cleanup now; its scope is to move the pages every worker reads into their cards, nothing more.

## Impacts

An Inspector or Verifier no longer calls `help` for these rules; `chantier help` no longer lists the two removed topics.

## Test plan

- [x] New or changed tests (they fail on the previous code)
- [x] Local gates at `7c31540`: `just scenario` on Windows: pass (carried from `6481eb4`: clean rebase, the patch unchanged)
- [ ] Evidence: none: only instructions and their tests change, nothing visible
- [x] Review: approved at `7c31540` (carried from `6481eb4`: clean rebase, the patch unchanged)
- [x] Verified at `7c31540`
- [x] CI green at `7c31540`

</details>

## Internal references

CR-614 `cards-hold-worker-pages`, batch-35.
