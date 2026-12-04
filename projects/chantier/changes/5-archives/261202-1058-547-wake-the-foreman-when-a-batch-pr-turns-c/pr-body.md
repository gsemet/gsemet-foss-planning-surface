## Summary

A pull request of the running batch that stops being mergeable because it conflicts with its base could sit unnoticed: the forge hub told the steering session of a merge, a red CI and a met wait, and nothing else. The board's PRs page already shows such a PR as "conflicting", but nothing was journaled, so no watcher woke.

Now the hub appends one `pr-conflicting@1` journal line when the forge shows an open or draft PR of the batch in conflict with its base. The steering session's watcher carries it and wakes the session like a red CI, and the session has the CR's Driver rebase the branch by the route that already exists (rebase only, `--force-with-lease`, the CR's own branch).

## Deliverables

The new line follows the red CI's path end to end, with no new forge call:

```mermaid
flowchart LR
  F[forge read: PR facts, already carry conflicting] --> B[hub/batch_prs.events_of]
  B -->|conflict_event| J[forge-journal.jsonl: pr-conflicting@1]
  J --> W[Foreman's watcher / Chief of Staff's watcher]
  W -->|wakes the session| S[steering session: rebase by the existing route]
```

| Forge shows | Record holds | Line |
| --- | --- | --- |
| open or draft PR, conflicting, with a head | CR not merged, cancelled or abandoned (a working CR included) | one `pr-conflicting@1` per PR and head |
| state not computed yet (GitHub `UNKNOWN`, GitLab `CHECKING`/`UNCHECKED`) | any | none this cycle, read again at the next |
| merged or closed PR, or no head | any | none |

Choices: the type is `pr-conflicting@1` with the red CI's four fields (`batch`, `cr`, `pr`, `head`), keyed on the PR and its head so a head that moves is told again and the same head once; no readiness is needed (unlike the red CI), so a PR that conflicts while its CR is still being worked is told too.

## Blast radius

Grade: 1. The hub writes one more kind of journal line and the watchers read it; no forge field or call changes and no existing type changes. A `git revert` restores the previous behaviour (journal lines already written stay in the journal, never published).

## Autonomous decisions

- The new payload model and text live in a new module `hub/schemas_forge.py` (and the shared `SHA_SHOWN`, `CrId` moved to `hub/schemas_base.py`), because `hub/schemas.py` went over the repository's 400-line limit; it follows the existing `schemas_msg.py` / `schemas_sync.py` split.
- The Chief of Staff's reading is added to `watcher-events.md`, the page the specification calls `watcher-events-p1.md` (no file by that name exists).
- `docs/surface-server-texts.md` and `docs/surface-server.svg`: "runs no git, messages no agent" moved to the shorter line above, so the longer hub line fits its box.
- The specification's three open questions were taken at their recommended defaults: the name `pr-conflicting@1` with four fields, the PR-and-head key, and every CR not ended told (a working one included).
- `docs/server-api.md` is not edited: it lists no published types or hub lines to extend.

## Known gaps

- GitLab conflict reading not proved on a real MR: the line is written for GitLab by the same code from the connector's `conflicts` field, tested with prepared facts only (no stand-in forge).
- A conflict that clears by itself and returns on the same head, with no push, is not told a second time (the key is the PR and its head); a Driver's rebase moves the head anyway.

<details>
<summary>Details</summary>

## Changes

- `hub/batch_prs.py`, `hub/journal.py`: `events_of` also returns `journal.conflict_event(...)` for each row whose CR is not ended, whose PR is open or draft and conflicting, with a head.
- `hub/schemas.py`, `hub/schemas_forge.py`, `hub/schemas.json`: the published type `pr-conflicting@1` (model, wake rule, text, duplicate key, example) and its shipped JSON Schema.
- `hub/watch_lines.py` and the prose that lists the Foreman's lines: `FOREMAN_TYPES` gains `pr-conflicting@1`.
- Cards: `wakes-forge.md` (what the line asks of the steering session), `watcher-events.md`, `routing.md` (the Chief of Staff relays `conflicting <cr> <pr> at <head7>` only while the Foreman's watcher is not running), `topics.json`, `host-heartbeat.md`.
- Docs: `AGENTS.md` (the forge hub's list), `docs/planning-folder.md`, `docs/forge-connectors.md`, `docs/surface-server-texts.md`, `docs/surface-server.svg`, `docs/hosts.md`, `scenario/README.md` (a renamed test).
- Tests: `test_forge_hub.py`, `test_event_types.py`, `test_watch_foreman.py`, `test_watch_events.py`.

## Human decisions

- The hub and the server watch for a PR turning conflicting, the steering session is woken and has its Driver rebase.
- It is woken as for a red CI (the Foreman's watcher, or the Chief of Staff's in direct mode); the hub never messages an agent and a Driver never watches the forge.
- Every open PR of the followed batch that the record holds neither merged, cancelled nor abandoned is told, drafts included, and no other batch or project.
- One line per episode on the same head, keyed on the PR and its head; a state the forge has not computed writes nothing and is read again.
- A rebase already running (the silent restack after a merge) is noted and nothing is sent; the Chief of Staff settles no conflict's content.
- GitLab with the connector's own field; no stand-in test.

## Impacts

The steering session is woken when a batch PR conflicts with its base and has the Driver rebase it. No visual change.

## Test plan

- [x] New or changed tests (they fail on the previous code)
- [x] Local gates: `just check` (3162 passed, 39 skipped) and `just eval-dry-run` (26 of 26 cases as expected) at `d67855b`; at `3336502` `just check` after the move read 3329 passed, 39 skipped (record: `work/verify.md`); at `6854093` carried from `3336502`: clean rebase, at `3664fd1` carried from `6854093`: clean rebase; the long gate is waived for this change
- [x] Evidence: tests only, no visible change; the hub, type, watcher and card claims shown by a run at `3336502` (the verification's 201 selected tests passed); at `6854093` carried from `3336502`: clean rebase, at `3664fd1` carried from `6854093`: clean rebase
- [x] Review: approved at `1c5ec2a` (carried to `d67855b`, the same tree committed; to `3336502` by the review of the move; at `6854093` carried from `3336502`: clean rebase; at `3664fd1` carried from `6854093`: clean rebase)
- [ ] Verified at `3336502`; at `6854093` carried from `3336502`: clean rebase; re-verification pending at `3664fd1`
- [ ] CI at `3664fd1`: pending (`gh pr checks 523`: all five jobs pending when read); green at `d67855b`, carried from `d67855b`: restacked since, no record at the later heads


## Internal references

CR-547 wake-the-steering-session-when-a-batch-pr-turns-conflicting (batch-33). The long gate is waived for this CR (stack; validated by CR-548).

</details>
