# A worker gets its brief unchanged from every starter

## Goal

Every agent chantier starts gets, as its whole prompt, the output of `$CHANTIER brief <role> [<unit>]`, passed unchanged, whoever starts it: the Chief of Staff, the Foreman, a CR Driver or the stack driver. Today the Chief of Staff's cards still tell it to build a retro-critic's prompt from the first line of `playbook`, and the stack driver's card never says how to start a worker at all. In eval run 6 (T3 Code) six agents (the retro-critic, two conflict-resolvers, two inspectors, a verifier) were not told to read their brief or had no `writes:` line (audit points J1, J12), and read-only workers wrote their notes outside `work/` (J3), because the cards say `<work folder>` and no line of the brief says where it is.

The fix is wording in the cards plus one line in the brief's facts. No agent file changes.

## What changes

### 1. One rule for every starter, in the cards (cards only)

The rule, worded the same way everywhere: **the agent and the model come from `playbook` (or the `team:` lines), as printed; the prompt is the output of `$CHANTIER brief <role> [<unit>]`, passed unchanged; after a rebase, a restack or a restart, run `brief` again; never edit a line of it, never cut it (`head` included), never write the prompt by hand or from `playbook`'s first line.** What a starter may add is only what its own card already allows after the brief: `Note:` and `Needs:` for a worker.

Files and the sentence each one holds after the change:

- `skills/chantier/references/topics/retro-critic.md`: "its agent, model and first line copied from `$CHANTIER playbook --batch <batch>`" becomes: agent and model from `playbook --batch <batch>`, as printed, the prompt the output of `$CHANTIER brief retro-critic --batch <batch>`, unchanged. The points and their evidence stay what the brief carries, as the card says today.
- `skills/chantier/references/topics/retro-route.md`: the same change in its last bullet ("its first line copied from `$CHANTIER playbook`"), with `$CHANTIER brief retro-critic` (the role has no unit: no `--batch` when none is open, `brief` takes `--batch` when one is named).
- `skills/chantier/references/chief-of-staff.md` (line 22): "An agent's prompt starts with the first line of `$CHANTIER playbook`" becomes: an agent's prompt is the output of `$CHANTIER brief <role>`, unchanged; agent and model are the `playbook`'s. The sentence about a refused start fixed by a new start only stays, with the same four host rows named.
- `skills/chantier/references/concepts.md` ("Starting an agent"): already says a worker's prompt is `brief`'s output, unchanged. It gets one clause where it lists who starts whom: the same holds for the Chief of Staff's own subagents (spec-writer, spec-critic, retro-critic, demo-explorer) and for the stack driver's workers, and a first line copied from `playbook` is never a prompt. The first-line table stays: it is what a refused agent answers about, and `brief` prints those lines.
- The Chief of Staff's other starts, same rule, same wording: `topics/grill-specify.md` (spec-writer: "its prompt names the card and the CR folder, its first line is the one `playbook` prints" becomes `$CHANTIER brief spec-writer <CR folder>`, unchanged), `topics/grill-critic-steps.md` (step 2, spec-critic: `$CHANTIER brief spec-critic <CR folder>`), `topics/demo.md` (the demo-explorer: `$CHANTIER brief demo-explorer`, its `4-batch/` folder, language and `Read` line being what the brief already carries; the hand-assembled prompt in that bullet goes) and `topics/config.md` (its "start with the agent and model `playbook` prints" stays and gains "and the prompt of `brief`").
- Host row `start-retro-critic` (`hosts/t3code.json`) already says the prompt is `brief retro-critic`'s output: unchanged. `hosts/claude-code.json` and `hosts/copilot.json` `start-retro-critic` rows name the agent type and say nothing of the prompt: each gains one means line, "The prompt is the output of `$CHANTIER brief retro-critic`, unchanged", so the three hosts agree. The other `start-*` rows are read at the same time; a row that disagrees with the rule is aligned, a row that is silent is left alone.
- `skills/chantier/references/topics/cr-workers.md` (a CR Driver's workers) already says "passed unchanged, a follow-up start included". It gains the last two clauses of the rule, which the stack driver's cards will also hold: after a rebase, a restack or a restart `brief` is run again, a line of it is never edited, and it is never cut (with `head` or otherwise).
- `skills/chantier/references/foreman.md` ("Starting Drivers": "pass the `brief:` output … unchanged") already holds the rule for Drivers; it gets the same two clauses ("never edit a line, never cut it") so that the wording is the same on every starter card.

### 2. The stack driver starts workers the way a CR Driver does (cards only)

- `skills/chantier/references/stack-driver.md`: the stack driver's card says "Each move gets fresh workers" and names `conflict-resolver`, `inspector`, `verifier` but never how they are started, and its facts hold no `workers:` line (that line belongs to a CR's facts). One bullet is added among the card's rules, in the words of `topics/cr-workers.md`: start each worker with the agent and model of the `Team:` line, as printed, and for its prompt the output of `$CHANTIER brief <role> <cr> --batch <batch>`, passed unchanged, then the `Note:` line of the move (old and new head, old and new base, its kind); after a rebase or a restack run `brief` again; never edit a line of it, never cut it with `head`, never rebuild it from the card. The card's size grows by this bullet and nothing else.
- `topics/stack-restack.md` (the restack pass): the bullet "Who moves a branch" ends with the same one sentence for a `conflict-resolver` started in the pass, and says the brief is run again at each restack, as the new head is a new unit state.
- `topics/stack-record.md` (restack refusals, judgments, notes): the line "A moved patch (a `conflict-resolver`, a refused carry): a `verifier` given the move, an `inspector`…" says the verifier and the inspector are started with their briefs, unchanged, the move going in the `Note:` after it.
- `topics/conflicts.md`: its bullet "A rebase during which a conflict was resolved … an `inspector` on that change alone" and its "A conflict-resolver's reply" bullet each get the same short pointer ("started with `brief <role> <cr>`, unchanged").
- `topics/trouble-worker.md` is read and left as it is: it already says "its output passed unchanged".

### 3. The `work:` line in the facts

- `skills/chantier/scripts/cli/src/chantier/commands/facts.py`, `_cr_facts_head`: one line, printed right after `folder:` and before `scratch:`: `work: <CR folder>/work`, an absolute path with forward slashes, built from the same function that makes the CR's work folder (`commands/crs.py` `work`), so there is one answer. The facts head is shared by `cr_facts` (a Driver's) and `unit_facts` (a worker's), so the line appears in the Driver's and each worker's brief and in the output of `take`, `round` and `handoff`. The line is printed for every role that has a CR folder; the stack driver, the QA driver and the roles with no CR have none, as they have no `folder:` line today.
- `skills/chantier/references/` cards that name `<work folder>` are told what it is. In each of `investigator.md`, `verifier.md`, `coder.md`, `debugger.md` and `conflict-resolver.md`, the sentence that says what the role owns says first that `<work folder>` is the `work:` line of the facts, and that a read-only worker's notes go there and nowhere else (the investigator's `investigator/investigation.md`, the verifier's `verify.md` and `verifier/`, the coder's `coder/r<n>.md`, the debugger's `debugger/diagnosis.md`, the conflict-resolver's `conflict-resolver/conflicts.md`). `inspector.md` writes nothing and is not changed. `cr-driver.md`, `release-driver.md`, `pr-template.md` and `review-step.md`, which also say `<work folder>`, are read; where the same sentence is one clause away, it is added there too, so that no card leaves the word without its source.
- The verdict rule is unchanged: `verdict` still reads `verify.md` at the root of `commands/crs.py`'s `work`; the line only tells the verifier where that is.
- No role is renamed and no other fact changes.

### 4. Tests (few, parametrized, fast)

- One parametrized structure test, in `skills/chantier/scripts/cli/tests/` (beside `test_card_homes.py` or `test_brief.py`, the Driver of the CR chooses): for each starter card file named in the list below, the text says its worker or agent prompt is `brief`'s output "unchanged", and no card of the list says an agent's prompt starts with, or its first line is copied from, `playbook`. The list: `references/foreman.md`, `references/stack-driver.md`, `references/topics/cr-workers.md`, `references/topics/retro-critic.md`, `references/topics/retro-route.md`, `references/chief-of-staff.md`, `references/topics/grill-specify.md`, `references/topics/grill-critic-steps.md`, `references/topics/demo.md`. The files are read at the head under test, from the shipped skill folder.
- One test for the `work:` line, as one more assertion in a parametrized test that already builds a worker's brief (`test_brief.py`'s role loop, or `test_driver_prompt.py`, which already asserts the `scratch:` line): the facts of a CR's brief hold `work: <the CR folder>/work`, and a role with no CR (the stack driver, a QA driver) holds none. No other test file gains a case.
- Existing tests that pin the brief's bytes or the facts lines are brought along, not duplicated: `test_brief_bytes.py` figures rise only by what the new line and the edited cards add, each rounded up to the next 100 as its docstring says, and its docstring names this CR's number; a test that compares two copies of the facts follows. `just test` stays within its time limit (AGENTS.md).

## Decisions of the answers, one by one

- Q1 (scope): the three points of the intent only. The inbox CR `a-worker-can-be-started-before-its-brief` (a CLI refusal when a worker starts before its brief) stays separate: no refusal, no rail and no check of the start is added here.
- Q2 (the rule for every starter): written once, above, and put in every starter's card: Foreman, CR Driver, stack driver, Chief of Staff (its retro-critic, spec-writer, spec-critic and demo-explorer). Cards only, plus the `work:` line.
- Q3 (`work:`): `<CR folder>/work`, for every role that has a CR folder; no role is renamed; the verdict rule is unchanged.
- Q4 (agent files): none is changed. `agents/` and `com.github.copilot/agents/` stay identical. A card quoted in an agent file's body is checked: if one is, both hosts' files change together and stay identical; by the reading of the repository at the time of writing none quotes the sentences above.
- Q5 (tests): the two tests above, parametrized, and no other.

## Out of scope

- The CLI refusing a start made before the brief or from an edited brief (`a-worker-can-be-started-before-its-brief`, and Q1).
- Any change to the first-line table, to what an agent answers when its prompt does not start with its first line, or to the Foreman's own start prompt (`topics/foreman-start.md`), which is composed by design and is not a worker's brief.
- Renaming a role, changing `roles.yaml`, a host's start means, the cost code, `playbook` or the brief's bytes beyond the new line.
- A fix to the audit's other findings; a new eval run (the owner asks one separately).

## Evidence

- `just check` passes on Linux, macOS and Windows; the CR is under the CLI's `src/`, so the Driver also runs `just eval-dry-run` in its worktree (AGENTS.md).
- At the head: `chantier brief inspector <cr> --batch <batch>` (any worker role) prints a `work: …/<CR folder>/work` line, and `brief stack-driver` prints none; its output is shown.
- `grep -rn "first line" skills/chantier/references/topics/retro-critic.md retro-route.md chief-of-staff.md grill-specify.md grill-critic-steps.md` finds no "copied from `playbook`"; `grep -rn "unchanged"` on the stack driver's card and the three stack topics finds the new sentences.
- The structure test and the `work:` test pass at the head and fail on a copy of the cards that restores the old sentence or a facts function without the line (the Verifier shows the second by running the test against the base).
- Not shown: a run of a real T3 Code agent reading its brief; that is the eval run the owner asks after the fix. The CR claims nothing about it.
- A change to the cards and the CLI's `src/` passes the long gate `scenario` before its PR (AGENTS.md); a CR of the batch's stack owes the Windows run as AGENTS.md says.

## Questions for the Chief of Staff

1. Q2 names the Chief of Staff as a starter and the request's point 1 names only the retro-critic. This specification applies the rule to the Chief of Staff's four subagents (spec-writer, spec-critic, retro-critic, demo-explorer), because Q2 says "every starter". Confirm, or limit the change to the retro-critic; the spec-writer, spec-critic and demo-explorer starts are the only edits that go beyond the request's three points, and each is one sentence.
2. The brief's byte figures (`test_brief_bytes.py`) rise with the `work:` line and the card sentences. Q5 does not say by how much that is acceptable. The spec assumes a raise by the added bytes only, each figure rounded up to the next 100; say if a figure must not rise.
