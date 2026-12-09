## Summary

Some change requests produce findings, not code: an analysis, or a QA pass. Until now chantier could not finish one: a "ready" hand-back needed a pull request link, and the only way out was to drop the request, which shows it as cancelled. This change lets such a request end as **done**, with its findings and the user's justification, and be archived. A request whose grill already answered the question can also go straight to the archive with no batch.

## Deliverables

```
handback <cr> ready <where the findings are> --no-pr
        -> "findings ready" (+ NOT VERIFIED / no verdict, warnings)
order accept <cr> --note "<user's words>"
        -> done, folder in 4-batch/3-done, delivery.md written
close   -> 5-archives/<stamp>-<number>-<slug>/ , record: result "done"

triage <item> --done --note "<justification>"   (no batch)
        -> 5-archives/<stamp>-<slug>/ , delivery.md written
```

- "Done" is a state of its own: never shown as merged, cancelled or dropped, in the CLI, the status files, the web board, the terminal client and the CR board pane.
- Guide, do not constrain: a branch with commits of its own, a recorded PR, or a missing `VERIFIED` verdict are warnings the user sees before accepting, never refusals; chantier closes no PR and deletes no branch holding commits of its own.
- A CR with no PR holds no place in a stack or series.
- Diagrams updated: `docs/cr-folder-lifecycle.svg`, `cr-lifecycle.svg`, `cr-lifecycle-simple.svg`, `cr-lifecycle-line.svg`, `batch-lifecycle.svg` (images to add at the verification).

## Blast radius

Grade: 2. Shared lifecycle code (ended states, cleanup, history, readers of "merged"). Revert is possible; archives written by the new paths stay readable.

## Autonomous decisions

- Icons: findings ready and done each get their own, chosen as the simplest that existing states do not use.
- `done` reads from `delivery.md` first for dependencies, since `STATUS.json` may be ignored in git.

## Known gaps

- **UNVERIFIED:** no screenshot of the pane from a real session (the pane's drawing changes).
- **UNVERIFIED:** the web board's done state in both languages, and the five diagrams rendered in a browser, are not yet shown.

<details>
<summary>Details</summary>

## Changes

- Core: `handback --no-pr`, `order accept`, `triage --done`, delivery trace, cleanup that keeps a branch with own commits, `close`/history `result: done`.
- Readers: ended states, stack placement, status words, interests and forge reads, web board, terminal client, pane.
- Scenario cases with README coverage bullets; cards, topics, `AGENTS.md`, docs and diagrams.

## Impacts

Users can end an analysis or QA request with its findings. No visual change elsewhere.

## Test plan

- [x] New or changed tests (they fail on the previous code): `test_no_pr.py`, `test_no_pr_readers.py`, scenario cases
- [x] Local gates at `16d701d`: fast gate of each round passed; `just mod` 132 of 132
- [ ] Evidence: pending the Verifier's pass
- [x] Review: approved at `99d463e` (carried from the rebase, now `16d701d`)
- [ ] Verified at `<sha7>`: pending
- [ ] CI green at `<sha7>`: pending

## Internal references

CR-590 close-no-pr-cr

</details>
