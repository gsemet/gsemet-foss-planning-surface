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
- On Claude Code and T3 Code the shipped model has the same fallbacks as the other Opus roles.
- A study already recorded in an open batch is not run: `next` and `take` name `order drop`. One already handed back keeps its end: the merge of its PR, or `order accept` with no PR.

## Known gaps

- **UNVERIFIED:** no real run on T3 Code (a Researcher thread started from another session, corrected midway, reviewed on demand). Starting a Researcher from another session is marked untested on the three hosts; where it is refused, you get a block to paste.
- On a study an earlier version recorded and finished: the line told when its wait is met still ends in a `take` that is now refused, and outside a stack one that carries a dropped change's commits says not to merge it and offers no way to clean it.
- A recorded study with a finished PR that sits in a stack is refused a worker brief, so a restack conflict on it gets no conflict resolver.
- The diagrams in `docs/` and Chantier Web's help texts do not show the Researcher yet.

<details>
<summary>Details</summary>

## Changes

- `skills/researcher/`, `references/researcher.md`, the `researcher` role in `roles.yaml` and `brief researcher [<folder>]`. A `chantier.yaml` that sets `study-driver` is warned that it is now `researcher`.
- `study-reviewer`: its parent is the Researcher, its card is rewritten, and it reads a study folder with no change specification.
- The batch: joining refuses `kind: study`, `take` refuses one already recorded, `validate` reports `kind: study` and a stray `pr: yes`. The study Driver's agents, card and paths are removed; past studies stay readable.
- Routing cards, host rows, the after-compaction hook, shipped defaults, docs and the eval kit follow.

## Human decisions

- The study role and the study reviewer both stay, in a separate session like a Griller; the role is no longer called a driver.
- A study session starts like a Griller, and the review runs on demand.
- A Researcher started by another session runs on Opus 5.6 at effort high.
- Studies that end with a PR are removed.

## Impacts

- T3 Code users run `just install-t3code-skills` again after the merge, or the new skill is not found.
- A specification with `kind: study` can no longer join a batch.

## Test plan

- [x] New or changed tests (they fail on the previous code)
- [x] Local gates at `2fcf020`: `just check-changed origin/main` and `just roles` pass; `just mod` and the `stack` scenario unit (338 of 338 checks, over its time budget) passed on the same tree before the rebase commit
- [ ] Evidence: before at `6408774`, after at `6408774` with the change uncommitted (transcripts of `brief researcher`, the three endings, `just mod`)
- [x] Review: approved at `2fcf020`
- [ ] Verified
- [ ] CI green

</details>

## Internal references

CR-676 of batch-37.
