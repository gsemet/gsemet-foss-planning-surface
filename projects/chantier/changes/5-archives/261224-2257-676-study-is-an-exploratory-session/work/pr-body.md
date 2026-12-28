## Summary

A study is exploratory: you want to step in while it runs, see its result, and only then decide whether it becomes one change, several, or nothing. Until now a study was one item of a batch, run by a study Driver out of your sight. It is now a session of its own, the **Researcher** (`/chantier:researcher`), and no batch runs a study.

## Deliverables

- A Researcher role and skill: it restates the question, experiments in detached worktrees, writes `04-study-report.md`, then asks you what comes of it. It never commits, pushes or opens a PR.
- A much stricter study reviewer, run only when you ask: it treats each claim as wrong until the evidence shown holds it, and opens with its strongest objection.
- The Chief of Staff or a Griller can start a Researcher for you (a new `start-researcher` host row).
- `open` and `order add` refuse a specification that says `kind: study`, with the way out.

```text
before:  request -> batch -> study Driver (hidden) -> report or PR
after:   request -> Researcher session (with you)   -> nothing | one change | several
```

## Blast radius

The change spans the CLI, the role cards, both hosts' agents, the hooks and the configuration, and removes a role. A revert is possible, but studies filed in the meantime would need their files checked.

Grade: 2

## Autonomous decisions

- The role is named `researcher`.
- Its files live in an ordinary inbox or backlog folder, so there is no new stage or state.
- The Researcher may also run `models`, so it can read the list of models a review can use.
- On T3 Code the shipped model has the same fallbacks as the other Opus roles; on Claude Code, like them, it has none.
- A study already recorded in an open batch is not run: `next` and `take` name `order drop`. One already handed back keeps its end: the merge of its PR, or `order accept` with no PR.

## Known gaps

- **UNVERIFIED:** no real run on T3 Code (a Researcher thread started from another session, corrected midway, reviewed on demand). Starting a Researcher from another session is marked untested on the three hosts; where it is refused, you get a block to paste.
- On a study an earlier version recorded and finished: the line told when its wait is met still ends in a `take` that is now refused, and outside a stack one that carries a dropped change's commits says not to merge it and offers no way to clean it.
- A recorded study with a finished PR that sits in a stack is refused a worker brief, so a restack conflict on it gets no conflict resolver.
- On Claude Code, `note` and `phase` on a study an earlier version recorded and left working crash with `KeyError: 'study-driver'`. Only a batch upgraded while a study Driver runs meets it; `take` and `next` still name `order drop`.
- The diagrams in `docs/` and Chantier Web's help texts do not show the Researcher yet.

<details>
<summary>Details</summary>

## Changes

- `skills/researcher/`, `references/researcher.md`, the `researcher` role in `roles.yaml` and `brief researcher [<folder>]`. A `chantier.yaml` that sets `study-driver` is warned that it is now `researcher`.
- `study-reviewer`: its parent is the Researcher, its card is rewritten, and it reads a study folder with no change specification.
- The batch: joining refuses `kind: study`, `take` refuses one already recorded, `validate` reports `kind: study` and a stray `pr: yes`. The study Driver's agents, card and paths are removed; past studies stay readable.
- Routing cards, host rows, the after-compaction hook, shipped defaults, docs and the eval kit follow.
- The files under `skills/chantier/references/` (role cards, topics, host and forge rows) go from 730,899 bytes to 730,216 bytes in total; the role cards alone go from 85,931 to 87,338 bytes.

## Human decisions

- The study role and the study reviewer both stay, in a separate session like a Griller; the role is no longer called a driver.
- A study session starts like a Griller, and the review runs on demand.
- A Researcher started by another session runs on Opus 5.6 at effort high.
- Studies that end with a PR are removed.

## Impacts

- T3 Code users run `just install-t3code-skills` again after the merge, or the new skill is not found.
- A specification with `kind: study` can no longer join a batch.

## Test plan

- [x] New or changed tests: 19 of the 26 cases of `tests/test_study.py` fail on the previous code (`98be76d`); the 7 others check kept behaviour
- [x] Local long gate `just scenario` pass at `b0979ff` (an earlier run at this head failed one lease timing check on a loaded machine)
- [x] `just check-changed origin/main` and `just roles` pass, run before the restack onto CR-675 (#722)
- [x] Evidence: before at `98be76d`, after captured before the restack onto CR-675 (the CLI run on temporary projects)
- [x] Review and verification done before the restack onto CR-675, carried to `b0979ff` by a clean rebase; the real T3 Code run is not verified (see Known gaps)
- [x] CI green at `b0979ff`

</details>

## Internal references

CR-676 of batch-37.
