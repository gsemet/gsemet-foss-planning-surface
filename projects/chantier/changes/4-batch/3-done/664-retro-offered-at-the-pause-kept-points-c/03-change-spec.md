# Retro offered at the pause; the user picks what is filed

Short name: `retro-offered-at-the-pau`

## Goal

When a batch pauses, the user is asked whether they want a retro. Nobody drafts one before their yes. Once a retro is done, the user sees the points the critic kept, each with ideas of what could be done about it, and picks what is filed. Nothing from a retro is filed without that pick.

Today the steering session writes the retro and runs its critic at every pause, unasked; a factory batch has no retro before its close; and the Release driver writes `work/retro.md` at every release.

## Decisions

The only decision is D1 of `02-answers.md`: a default taken by the Chief of Staff at the owner's request, not the owner's own answer, to be reviewed at the PR. Its parts:

- D1.a: at the pause the retro is offered to the user, factory mode included.
- D1.b: nobody writes it before a yes.
- D1.c: after the critic, the Chief of Staff presents the kept points with proposals.
- D1.d: the Chief of Staff files only what the user picks.
- D1.e: a release retro follows the same rule.

A mark such as (Q1) shows a detail D1 does not settle. The text gives a proposed default; the question is at the end.

## The new flow

1. The last CR ends. The CLI cleans up and pauses the batch, as today.
2. Foreman mode: the Foreman does its end steps (wake cancelled, main checkout fast-forwarded), sends `[foreman→chief-of-staff] final <STATUS.md path>` and stays idle. It drafts nothing and starts no critic. Direct mode: the Chief of Staff does the same end steps and drafts nothing.
3. The Chief of Staff gives the Completion report, with the cost to date and no Retro part. Its **For you** offers the retro, asked with the host's question tool (`$CHANTIER host ask-questions`): "Do you want a retro of this batch?", yes or no. The offer says that a retro adds to the batch's cost.
4. No: nothing is written. Outside a factory batch the close offer follows at once. No answer: nothing is written and the offer is not repeated at a wake. If the user says "close the batch" instead, that word prevails and the batch closes with no retro (`batch-NN.md` already says `No retro was written.`).
5. Yes: in Foreman mode the Chief of Staff sends `[chief-of-staff→foreman] retro <batch>`, the message that exists today for a factory close. The Foreman drafts the points, runs the critic, writes `4-batch/retro.md` and `4-batch/retro-dropped.md`, and sends `final` again. In direct mode the Chief of Staff does this itself. How points are drafted and judged does not change.
6. The Chief of Staff presents the kept points (see "Presenting the kept points"). The user picks. Only the picks are filed.
7. The close offer comes after that, except in a factory batch, which closes on the user's word only.

A batch opened with no CR still gets no cost, retro or close offer at its first pause.

## What changes

Card paths are relative to `skills/chantier/references/`. The wordings give the meaning to carry; the Coder may shorten them. Keep the cards short: replace the old text rather than adding beside it.

### The steering session's cards

- `foreman.md`, "End:": at the pause send `final` with no retro, then idle. On `[chief-of-staff→foreman] retro <batch>`, write the retro (`help retro`) and send `final` again. One rule for every batch: the separate `Factory: yes` sentence goes.
- `topics/retro.md`: the end steps no longer contain "write the retro"; `final` is sent without it. The drafting rules apply only once the user has said yes (Foreman: on the `retro <batch>` message). Under a kept point, its `evidence:` line stays in `4-batch/retro.md`, so that the Chief of Staff can show it.
- `topics/retro-critic.md`: the critic runs after the user's yes and before the second `final`. Its release sentence follows "The release retro" below.
- `topics/direct-mode-accept.md`, last part: at the pause, fast-forward, cancel the wake, give the Completion report, offer the retro; write it and run its critic only on the yes; then the close offer.
- `topics.json`: the triggers of `retro` and `retro-critic` say that the user asked for the retro.
- `concepts.md`, the batch states: "the steering session writes the retro, the Chief of Staff offers it" becomes: the Chief of Staff offers a retro, and the steering session writes it only on the user's yes.

### The Chief of Staff's cards

- `chief-of-staff.md`, "End:": at `final`, the Completion report, then the retro offer; on a yes, order it, then present the kept points; then the close offer. In a factory batch the retro is offered at the pause, the close is not.
- `topics/batch-pause.md`: the same order. The Foreman has written no retro at the first `final`. When the Chief of Staff's own `order merged` or `order drop` ends the batch, the Foreman still gets its line and sends `final`, without a retro.
- `topics/batch-close.md`: the close offer comes once the retro offer is answered and, after a yes, once the kept points were presented and the user has picked. The existing rule that the critic must have handed back stays.
- `topics/retro-route.md`: see "Presenting the kept points".
- `status-layout.md`, "Completion": the **Retro** item leaves the Completion report. **For you** carries the retro offer; its questions about which points to file or draft as issues go. A short **Retro** layout, given after the critic, takes over the present item: same numbering across both tags, the same line for dropped points, the same `nothing worth changing` line, the same naming of a matching inbox item, backlog item or open issue, plus the ideas under each point.

### Factory mode

In `topics/factory.md`:

- Point 2: the line written in `brief.md` becomes `Factory: yes. The close waits for the user's word.` The mark is its start, `Factory: yes`, so a batch opened with the old line stays a factory batch and its old ending is not obeyed. Orders relayed to the Foreman no longer say "the retro waits for the close".
- Point 3: "the retro at the close included" goes.
- Point 9: at each pause the Completion report offers the retro, and the demo when one is due. It does not offer the close. The sentence on the CLI's `next:` line keeps only its close part.
- Point 10: the user's word to close no longer orders a retro. The demo offer still comes before the close.
- A yes covers the current pause, the default window of `retro draft`. When the user asks for a longer period, the message carries it, `[chief-of-staff→foreman] retro <batch> since <n>`, and the Foreman runs `retro draft --since <n>` (0 for the whole batch).
- When the yes comes after a new CR has set the batch running again, the retro is written at the next pause and covers both periods; the Chief of Staff says so (Q3).

In `topics/demo.md`, "before the `retro` order" becomes "before the close", as does the same phrase in `evals/quiz/chief-of-staff/floor-7-chief-of-staff-demo-factory-summary-and-close.json`.

### Presenting the kept points

In `topics/retro-route.md`:

- Show every kept point, numbered, with its tag and its evidence. The dropped-points line stays.
- Under each point, propose what could be done with it: file it as an inbox item (with the title it would have), add it to the inbox or backlog item it matches, group it with another kept point in one item, draft an issue on chantier's repository (a `chantier` point), or do nothing. Propose only what fits the point.
- The ideas are options. The present rule stays: no recommendation, no ranking, no preference, no option marked as recommended.
- Ideas drawn from kept points do not go through the critic again; they add no new problem.
- The user picks with the host's question tool, several points at once. `$CHANTIER file` runs only for a picked point, after the pick. A point not picked is not filed, and stays in the batch's record with the retro.
- The rule covers every list of changes chantier proposes on its own, a retro after a release included: kept points shown with ideas, only the picks filed.
- The chantier route (`topics/retro-route-chantier.md`) keeps its own yes per issue. No change there.

### The release retro

- `topics/release-end.md` and the end line of `release-driver.md`: the Release driver no longer writes `<work folder>/retro.md`. In its place it records, as `$CHANTIER note <cr> "problem: <what happened>" --lease <n>`, each thing that went wrong or slowly and is not yet in its notes: facts only, no proposed fix (Q1).
- `topics/retro-critic.md` and `topics/retro.md`: on the user's yes, the steering session drafts the release's points itself, from the release CR's notes, `work/` files and events, in the same points file, marked `(release)`. A `work/retro.md` written before this change is still copied in as today.
- `topics/release-chief-after.md`: once released, there is no `work/retro.md` to read. The retro offer at the pause covers the release and says so when a release is among the CRs that ended. There is no separate offer.
- The code that links an existing `work/retro.md` at the close (`history.release_retro_line`, used by `commands/close_archive.py`) stays, for older releases.

### The CLI

Under `skills/chantier/scripts/cli/src/chantier/`:

- `commands/endpause.py`, `_next_line()`: the line printed at the pause becomes ``next: the retro is offered to the user, drafted only on their yes; then offer the close (`chantier close`, then `close --yes` on the user's yes)``. It keeps the start `next: the retro`, which `test_next_advice.py` and `scenario/run_scenario.py` read.
- `declare/retro.py` (help) and the last line of `commands/retro.py`: say that a retro is drafted on the user's yes.
- No new command, flag, event, record key or refusal. `retro draft` cannot know whether the user said yes, so the cards hold the rule. `CONSTITUTION.md` needs no change: what `retro draft` reads and writes is the same.

### Docs and evals

- `README.md` ("There is no special mode", and the release example), `docs/tutorial-claude-code.md` (the end of the batch), `docs/use-cases-foreman.md` (the pause, and the paragraph on the retrospective): the retro is offered and written on a yes; the user picks the points.
- Diagrams, each `.svg` with its `-texts.md`: `docs/batch-lifecycle` (the paused box and "retro, at the pause"), `docs/cr-lifecycle` (the `work/retro.md` box and the retro loop), `docs/cr-folder-lifecycle` (`retro.md` in a release CR's folder), `docs/release-driver` (the `retro.md` step), and the description of any other diagram that says the retro or its critic runs at every pause. Change only the words and boxes concerned.
- `docs/planning-folder.md`: `retro-points.md` and `retro.md` exist only when the user asked for a retro.
- `docs/protective-rules.md`: one new `R` row, "A retro is drafted only on the user's yes, and a point is filed only on the user's pick", with its homes in `foreman.md`, `topics/retro.md` and `topics/retro-route.md`. Update any quoted home this change rewords.
- `evals/SCORECARD.md` row J14 and `evals/claude-planted/RUNBOOK.md` (step 12 and the expected result for R): the retro is offered at `final`; the operator says yes and reads `4-batch/retro.md`; R's folder holds no `work/retro.md`.
- `evals/real-foreman/RUNBOOK.md`, step 4: the operator answers yes to the retro offer, then runs the audit and the cost after the second `final`. The reference runs contain a retro and its critic, so the costs stay comparable (Q2).
- Published release notes and saved eval results are history and do not change.

## Out of scope

- What the critic judges and how (`retro-critic.md`), its model, and the agent files on both hosts.
- `retro draft`'s points, window and `--write`.
- The close itself, the demo's rules, and the chantier route's checks.
- A setting to make the retro automatic again.
- A button or page for the retro on Chantier Web.
- Running a new eval for this CR.

## Evidence

1. `test_batch_end.py`: the end of the last CR, for each of its existing endings and for a batch opened with no CR, prints the new `next:` line, and `4-batch/` holds no `retro.md` or `retro-points.md` at that point.
2. One small parametrized test on the shipped cards at the head (not copies), in the style of `test_card_homes.py`: `foreman.md` ties the retro to the `retro <batch>` message; `release-end.md` and `release-driver.md` no longer name `retro.md` as something to write; `factory.md` no longer says the retro waits for the close; `retro-route.md` says that only the user's picks are filed.
3. `docs/protective-rules.md` passes its existing check with the new row and every reworded home.
4. `$CHANTIER help retro`, `help retro-route`, `help factory`, `help batch-pause`, `help batch-close`, `help release-end`, `brief foreman` and `brief chief-of-staff` read as one consistent flow. The Verifier reads them together and reports any place that still has a retro written unasked, or a point filed without a pick.
5. A search for "retro" in `skills/`, `docs/`, `README.md` and `evals/` (published notes and results aside) finds no sentence saying it is automatic.
6. The byte figures in `test_help_topics.py` and `test_brief_bytes.py` hold. If the text grows, raise the figure in this PR; if `byte-figures-in-tests-raise-them-where-t` has merged first, follow its rule.
7. Before and after captures of each changed diagram in the PR, as `.agents/guidelines/screenshots.guidelines.md` says.
8. The project's gates. The CLI and the cards change, so the long gate `scenario` is owed, with the Windows run as `AGENTS.md` places it in a stack.

Not proved by these: that a live Chief of Staff really asks and waits. The first pause after the merge shows it; say so in the PR.

The cards load live from the main checkout: a Foreman or Chief of Staff already running keeps the rules it has read until it reloads. The PR says so, for batch-37's own pause.

## Questions for the Chief of Staff

- Q1. D1 says a release retro follows the same rule, so the Release driver can no longer write `work/retro.md` unasked. Should it leave its problems as plain notes, for the steering session to draft from on a yes? Proposed: yes. Without them, what only the driver saw is lost when it ends.
- Q2. In the cost evals, should the operator say yes to the retro offer? Proposed: yes, so that the runs stay comparable with run 8. A no would lower the measured cost without the work being cheaper.
- Q3. In a factory batch, when the yes comes after a new CR has started, should the retro wait for the next pause and cover both periods? Proposed: yes, since `retro draft` works on a pause.
- Q4. D1 reverses the present factory rule, "the retro waits for the close". This specification drops the automatic retro over the whole batch at the close, since each pause has had its offer; the user can still ask for one. Is that what you meant by "factory mode included"? Proposed: yes.
