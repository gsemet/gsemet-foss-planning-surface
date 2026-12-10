## Summary

Chantier can now listen to an owner's `/chantier` comment on a labelled GitHub issue, but only acknowledges it. This change makes it answer: on T3 Code, each issue gets its own session (an "issue Griller") that analyses and replies in the thread, within a spending limit, and the issue shows the state of the change that comes out of it.

## Deliverables

- An issue Griller per listened issue (T3 Code): started once, ends 24 h after its last answer with no new comment. A later comment starts a new one that reads the thread again.
- Its own budget, `issues.budget` (default $5): a warning at 80 % told in the chat, a stop at 100 % (or when the spend cannot be read) with a short "blocked" comment on the issue that names no money; one yes adds one budget.
- New `chantier issues` actions: `assign`, `claim`, `release`, `budget [--raise]`, `sync [--posted]`.
- The issue follows its change: a `P1`...`P4` label and one state comment edited in place, with the PR link once there is one. `status` and `next` print a reminder line when the issue is out of date.
- `issues on` shows (and, on request, creates) the labels, says what a Griller costs, and lists three new allow rules.
- On Claude Code and Copilot no Griller is started: the acknowledgement stays.

```
owner: /chantier ... ──▶ forge hub ──▶ issue Griller (live claim)  ──▶ answers in the issue
                              └──────▶ steering session (no claim) ──▶ files it, starts a Griller (T3 Code)
```

## Blast radius

Grade: 2. Changes shared code (watcher, `issues.json` writes, role data, host rows). It only acts for a project that turned `issues on`; a plain revert restores the previous behaviour, but the older code rewrites `issues.json` without the new `issues` entries, so claims, recorded sessions and budget raises are lost.

## Autonomous decisions

- A spend that cannot be read stops the Griller as at the limit, until a yes.
- A dropped change says "dropped" on the issue and loses its `P` label.

## Known gaps

- **UNVERIFIED:** no live trial: starting an issue Griller on T3 Code, its watcher re-arming on a real thread, answering a real labelled issue, the 24 h end, a blocked comment and a raise from each chat. The new T3 Code and Copilot rows are marked untested.
- **UNVERIFIED:** the idle cost figure ($2.10 a day) comes from other sessions' idle wakes on this machine priced at a Griller-sized context and assumes the prompt cache outlives the 30-minute wake interval; a live Griller was not measured. With a 5-minute cache a day of idle wakes would cost more than the $5 default budget.
- The state comment body is printed in English; the steering session rewrites it in the issue's language.
- A hand-edited `issues.json` entry with a value of the wrong type (`synced` not a map) makes `status` and `next` fail.
- `docs/forge-connectors.md` calls `gh label create` "the one write chantier's CLI makes"; it is the one write `issues` makes, and other commands write on the forge too.

<details>
<summary>Details</summary>

## Changes

- `issues.json` is read and written through one module under one lock; new entries per issue (claim, sessions, raises, sync record).
- The forge hub addresses a comment to the live Griller's session, else to the project; the watcher gains a third kind, told by the claim.
- Role `issue-griller` is data (`models_of: board-griller`), with its card, brief and host rows (`start-issue-griller`).
- Spend is read by each session's recorded id from Claude Code transcripts, T3 Code's store (read-only) or Copilot data.

## Human decisions

- Griller on T3 Code only; other hosts keep the acknowledgement.
- Budget $5 per issue, idle wakes counted; the ask for more is made in both chats and one yes counts.
- No money, cost or internal reference ever on the issue.
- The state comment shows the state, the priority and the PR link, nothing else.
- A launch with no running batch waits for the next one.

## Impacts

- New configuration key `issues.budget`.
- Users who turn `issues on` are offered the `P1`...`P4` labels and three more allow rules.

## Test plan

- [ ] New or changed tests (they pass in CI; not run against the previous code)
- [ ] Local gates: not run before the push, this project takes the PR's CI as its gate
- [x] Evidence: before at `1ee0213`, after at `a80a694`
- [x] Review: approved at `a80a694`
- [x] Verified at `a80a694`
- [x] CI green at `a80a694`

</details>

## Internal references

- CR-613, built on CR-601 (already on main).
