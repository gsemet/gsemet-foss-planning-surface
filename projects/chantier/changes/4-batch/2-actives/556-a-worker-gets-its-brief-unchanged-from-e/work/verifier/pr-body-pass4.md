## Summary

Every agent chantier starts, whoever starts it, should get as its whole prompt the text `chantier brief <role>` prints, unchanged. Some cards still told the Chief of Staff to build a retro-critic's prompt from the first line of `playbook`, and the stack driver's card never said how to start a worker at all. In the last T3 Code eval run, six agents were not told to read their brief or had no `writes:` line, and read-only workers wrote their notes outside the CR's `work/` folder because no line of the brief named it.

This change puts one rule in every starter's card and adds a `work:` line to the facts of every brief that has a CR folder.

## Deliverables

The rule, worded the same on every starter's card: agent and model come from `playbook` (or the `team:` lines) as printed; the prompt is the output of `$CHANTIER brief <role> [<unit>]`, passed unchanged; after a rebase, a restack or a restart `brief` is run again; a line of it is never edited and it is never cut.

Who now carries it:

| Starter | Cards |
| --- | --- |
| Chief of Staff (retro-critic, spec-writer, spec-critic, demo-explorer) | `chief-of-staff.md`, `topics/retro-critic.md`, `topics/retro-route.md`, `topics/grill-specify.md`, `topics/grill-critic-steps.md`, `topics/demo.md`, `topics/config.md`, `concepts.md` |
| Foreman (its Drivers) | `foreman.md` |
| CR Driver (its workers) | `topics/cr-workers.md` |
| Stack driver (its workers) | `stack-driver.md`, `topics/stack-restack.md`, `topics/stack-record.md`, `topics/conflicts.md` |

The facts head gains one line, printed right after `folder:`:

```text
folder: <planning folder>/.../556-a-worker-gets-its-brief-unchanged-from-e (work/, evidence/)
work: <planning folder>/.../556-a-worker-gets-its-brief-unchanged-from-e/work
scratch: <planning folder>/.../556-a-worker-gets-its-brief-unchanged-from-e/work/scratch
```

It comes from the function that makes the CR's work folder, so there is one answer; the stack driver and the QA driver have no CR folder and print none. The investigator, verifier, coder, debugger and conflict-resolver cards now say that `<work folder>` is that line and that a worker's notes go there and nowhere else; the CR Driver's and release Driver's cards and the PR template name the same source.

## Blast radius

Grade: 1

Card wording, seven host rows of means text (three in the Claude Code host, four in the Copilot host), one facts line and its tests; a plain `git revert` restores the previous cards and brief. The stack driver's brief grows by about 350 bytes (its new bullet), the workers' (inspector excepted) by about 150, the CR Driver's, the release Driver's and the Chief of Staff's by about 110, the inspector's and the Foreman's by about 60, and the other roles' briefs do not change in size.

## Autonomous decisions

- `brief` is added to the stack driver's `commands` list in `skills/chantier/roles.yaml`: the structure test of that file requires every `$CHANTIER <command>` a role's card names to be in its list, and the stack driver's card now names `$CHANTIER brief`. The list only feeds `help --for stack-driver`.
- The `work:` assertion is in `test_driver_prompt.py`, which already asserts the `scratch:` line, because `test_brief.py` sits at its 400-line cap.
- The copilot `start-generic-agent` row said "the prompt carries the printed contract lines"; it now says the prompt is `brief`'s output, unchanged, which carries them, to agree with the rule.

## Known gaps

- No run of a real T3 Code agent reading its brief: that is the eval run asked after this fix. **UNVERIFIED:** that the six agents of the last run now read their brief.
- A start made before the brief, or from an edited brief, is still not refused by the CLI; that is a separate change.
- `skills/chantier/roles.yaml` is touched, which the specification listed as out of scope; the one added word is described under Autonomous decisions.

<details>
<summary>Details</summary>

## Changes

- Cards of every starter: the prompt is `brief`'s output, unchanged; the restart sentences say to run `brief` again instead of copying a first line.
- `stack-driver.md`: one bullet on starting workers, in the words of the CR Driver's card; its line about a long text no longer names a folder its facts do not give.
- Host rows `start-retro-critic`, `start-spec-writer`, `start-spec-critic` of the Claude Code and Copilot hosts say the prompt is `brief <role>`'s output, unchanged, as the T3 Code host already did; the Copilot `start-generic-agent` row is aligned to the same wording.
- `cr-driver.md`, `release-driver.md` and the PR template name `<work folder>` as the `work:` line of the facts, and the investigator, verifier, coder, debugger and conflict-resolver cards say a worker's notes go there and nowhere else.
- `commands/facts.py`: the `work:` line in the facts head, shared by the Driver's and each worker's brief.
- Tests: one parametrized structure test over the nine starter cards (`test_card_homes.py`); the `work:` line asserted in `test_driver_prompt.py`; the pinned brief byte figures of `test_brief_bytes.py` raised by the added bytes, rounded up to the next 100.

## Human decisions

- Scope is the three points of the report: the rule in the cards, the stack driver's missing start rule, the `work:` line. The refusal of a worker started before its brief stays a separate change.
- The rule applies to every starter, the Chief of Staff's spec-writer, spec-critic and demo-explorer included, one sentence each.
- `work:` is `<CR folder>/work`, printed for every role that has a CR folder; no role is renamed and the verdict still reads `verify.md` at the root of the work folder.
- No agent file changes; both hosts' agent files stay identical.
- Restart sentences follow the rule; the three hosts' start rows agree; `playbook`'s first-line lines stay as information for a refused agent.

## Impacts

An agent started from these cards gets its brief whole and knows where its notes go. No visual change.

## Test plan

- [x] New or changed tests (they fail on the previous code): the structure test fails on 7 of the 9 cards at the base, the `work:` assertion fails at the base
- [x] Local gates at `1fbcdeb`: `just check` pass (3507 passed, 39 skipped), `just eval-dry-run` pass (31 of 31), `just scenario` pass (Windows)
- [x] Evidence: before at `ee292ca`, after at `1fbcdeb`: the head's two new tests fail on the base (7 starter cards, 3 `work:` assertions) and pass at the head; a brief printed with the head's code holds the `work:` line after `folder:`, and the stack driver's and the retro-critic's hold none
- [x] Review: approved at `1fbcdeb`
- [x] Verified at `1fbcdeb`
- [x] CI green at `1fbcdeb`: `just check` on Linux, macOS and Windows, `just eval-dry-run` and `just scenario` pass

## Internal references

CR-556 a-worker-gets-its-brief-unchanged-from-every-starter

</details>
