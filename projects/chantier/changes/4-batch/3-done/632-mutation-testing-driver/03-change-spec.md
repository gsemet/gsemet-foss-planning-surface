# Pruning Driver: remove useless tests and keep the safety threshold

## Goal

The user's words (2026-12-12): a mutation testing Driver, an "élagage" (pruning) Driver, "qui devra
trouver le meilleur moyen pour le projet cible et devra piloter le retrait de tests. Il doit
utiliser le vérifier en sortie pour garantir de rien casser et garder le seuil", removing useless
tests "tout en garantissant de ne rien casser et de rester sur un seuil de coverage voir même pas
changer le score (juste 1-2% max)".

So chantier gets a new Driver role, the **Pruning Driver**, and a CR kind, `pruning`. The Driver runs
one campaign on a project's test suite:

- it finds, with the project, the mutation framework and the rules that fit it, and recommends
  improvements to the project's rules before it starts;
- it removes or merges the **useless tests**: a redundant test kills no mutant that the tests kept do
  not already kill; the suite gets smaller;
- it adds the **obvious tests** for the holes (surviving mutants in code that matters) and files the
  more serious holes as findings;
- it breaks nothing: a Verifier proves each delivered lot at its exit, and the mutation score and the
  coverage of each touched scope stay within the threshold.

The main goal is the removal of useless tests with no loss of safety; adding tests for holes is the
second part. The role is generic: it names no project's rules and keeps the target project's own.

This CR holds the kind, the role, its card, the CLI changes and their tests. The docs and the
diagrams are a following docs-only CR (pruning-driver-Q10).

## Words

- **Campaign**: the one-shot work of a pruning CR on the project's head, from the plan to the PR.
- **Scope**: the part of the code a campaign measures and changes (a folder, a module, a package),
  as the project's harness and the approved plan name it.
- **Lot**: one set of test changes the Driver delivers as one round and has proved before building
  on it (not a chantier batch).
- **Threshold**: the largest fall allowed, per touched scope, in the mutation score and in the
  coverage, between the campaign's before and after measures.
- **Run**: one execution of the project's mutation command on a scope (or part of one).

## What changes

### 1. A pruning CR: a CR kind of its own

A campaign is one CR, filed and grilled like any other, whose specification carries the line
`kind: pruning` under its title, where `kind: study` sits for a study.

- `core/no_pr.py`: `PRUNING = "pruning"`, `PRUNING_REPORT = "04-pruning-report.md"`, a
  `PRUNING_LINE` pattern, and `says_pruning(text)` and `is_pruning(c)` beside `says_study` and
  `is_study`, read under the title only, as the study's.
- `commands/joining.py`: `open` and `order add` record kind `pruning` for such a CR, where they
  record `study` today.
- `core/driver_roles.py`: `KIND_ROLES` maps `pruning` to `pruning-driver`, so `take`, the `context:`
  line and the cost shares name the Pruning Driver for it.
- `commands/brief.py` (`DRIVERS`), `commands/brief_closing.py` (the role's closing line, a CR
  Driver's: `next <cr> --lease <n>`) and `playbook/context.py` (`DRIVER_ROLES` and its docstring,
  "the five Driver roles" becoming six) list it.
- A pruning CR opens a PR on the default branch, checked as a CR's and merged by the user. It stands
  in no stack's or series' chain, as a study does: `stacks.py`, where it reads `is_study` for the
  chain and the base (`_open_after`, the CR's base, the dependent base), reads a pruning CR the same
  way; its base is the default branch, and no CR stands on it.
- A campaign whose plan the user declines, or that ends with nothing worth a PR, hands back with its
  report and no PR: `handback <cr> ready "<report path>" --no-pr --lease <n>`, as any CR may today;
  it reads `findings ready`, with its verdict.
- `status/judge_words.py`: for a pruning CR, the ask names its report,
  `<CR folder>/04-pruning-report.md` (`a pruning campaign; its report: <path>;`), in the no-PR ask and
  in the merge ask, where a study's ask names `04-study-report.md`.
- `commands/validate.py`: a specification that carries both `kind: pruning` and `kind: study` is a
  gap; `pr: yes` beside `kind: pruning` is reported as having no effect (a pruning CR opens its PR
  without it), as `pr: yes` without `kind: study` is today.
- [spec-writer-extras](skills/chantier/references/topics/spec-writer-extras.md) gains one bullet: a
  pruning campaign, when `02-answers.md` says so and only then, carries `kind: pruning` under its
  title.
- [concepts](skills/chantier/references/concepts.md), "Words": one sentence defines the pruning CR
  beside the study (its kind line, the Pruning Driver runs it, its PR on the default branch, in no
  stack's chain).
- [no-pr-accept](skills/chantier/references/topics/no-pr-accept.md): one line for the pruning
  report: after `order accept` or `order merged` of a pruning CR, the Chief of Staff lists the
  findings of `04-pruning-report.md` to the user and files those kept with `file`, one item each,
  naming the CR and the report.

### 2. The role, as data and on both hosts

- `skills/chantier/roles.yaml`: a `pruning-driver` entry, kind `driver`, `orchestration: true`,
  started by the Foreman or the Chief of Staff, `writes: cr-folder`, reply
  `pruning-driver.md#Pruning Driver`, card `pruning-driver.md`, unit `cr`, first line
  `chantier pruning-driver for <cr> "<title>" of batch <batch>, in the project <root>.`, a
  description in one sentence, and the CR Driver's rows and commands (it takes, rounds, gates,
  pushes, ships, hands back, holds a lease, waits and messages).
- `agents/pruning-driver.md` (Claude Code) and
  `com.github.copilot/agents/chantier-pruning-driver.agent.md` (Copilot): hand-written wrappers with
  identical bodies and the CR Driver's tools on each host.
- `config/chantier.defaults.yml`: the role's own entries, equal to the CR Driver's on each host
  (pruning-driver-Q11): Claude Code `model: claude-sonnet-5-5`, `effort: medium`; Copilot
  `model: claude-sonnet-5.5`; T3 Code `model: [claude-sonnet-5-5, gemini-4-carbon, gpt-6.1-terra]`,
  `effort: medium`. Own entries, not `models_of`, so `chantier models set pruning-driver` sets them
  apart from the CR Driver's.
- `skills/chantier/references/topics.json`: the topics the CR Driver serves serve the Pruning Driver
  too, so `help --for pruning-driver` lists them.
- [routing](skills/chantier/references/routing.md): the Pruning Driver in the Drivers' first-line
  row, and its own row in the Drivers' table (`take <cr>`, a CR of kind `pruning`,
  `pruning-driver.md`, the CR Driver's columns).

### 3. The card: `skills/chantier/references/pruning-driver.md`

The role's contract, generic and short, giving the target and broad rules only, and leaving the
Driver free to organise its work (pruning-driver-Q2). Its path is a CR Driver's (`help cr-path`),
with a campaign phase in front and the rules below. It says:

**Before the campaign: the project's rules and framework (Q6, Q7).**

- Read the project's own rules first: its first instruction file (AGENTS.md) and what it links, its
  requirement-marker rules, its test and coverage commands, its check. A user's project rules rank
  above the card; the Driver keeps them, and the card names no project's rules.
- When the project has no mutation framework or no campaign rules yet, accompany the project in
  choosing the framework that fits its language and test runner and in writing its own campaign
  rules (command, scope, removal rules), as proposals in the plan.
- When the Driver sees gaps in the project's rules (for instance no rule for requirement markers,
  for sampled runs, for tests that reach only load-time code), it recommends improvements in the
  plan, **before** the campaign starts.
- The project's harness defines the tool, the command, the scope and the budget: chantier adds no
  tool.

**The plan and the user's yes (Q3, Q9).**

- The Driver writes `<work folder>/pruning-plan.md`: the framework and command, the scope, the
  project rules read and the improvements recommended, the threshold and each touched scope's
  starting figures, the coverage measure (present or not), the expected duration and the cost
  estimate, the runs (each fitting one lease hold, 90 minutes at most: a longer measure is cut into
  several runs by scope or part of one), the lots and how the work is split.
- A short timing run to estimate the duration (a sample) is allowed before the yes; it decides no
  removal.
- The Driver then hands back `blocked question: plan <path>` with an answer wait, as any Driver's
  question reaches the user (`help driver-question`). The long run starts only after the user's yes
  on the plan, recorded in `02-answers.md` by the Chief of Staff and passed as a note to the next
  Driver, with any change the user made.
- When the plan's lots are more than the batch's round limit, the user's yes on the plan is the
  grant: the Chief of Staff records it with `order rounds <cr> --note <lots>`, so the round limit
  follows the approved plan's lots.
- With the user's yes on the plan, the campaign's own PR adds what the plan proposed to the project:
  a missing mutation framework (its configuration and command, Q9), a coverage measure and its
  build-failing threshold, and each rule improvement the user accepted, written into the project's
  rules files.

**The threshold (Q1).**

- By default, per touched scope, the mutation score and the coverage fall by at most 1 point between
  the before and after measures.
- The user may change the target to fit the project's complexity, in the plan they approve (or in
  the project's own rules).
- The card says clearly: the target is never below 80 % without the user's agreement. The 80 % floor
  also bounds the target the user sets, and a scope that starts under 80 % may not fall at all
  without the user's agreement.
- When the project has no coverage measure today, the Driver asks the user, in the plan, whether
  they accept that, or want it to add a coverage calculation and a threshold that fails the build.

**Removal rules (standing, from the earlier answer and Studio's note).**

- A requirement marker never loses its last carrier: it moves to a kept test in the same change.
- No published requirement is removed.
- Regression tests (a bug, a CR, a stability fix) and boundary tests (cap, limit, exact, edge) are
  kept, even when redundant.
- No removal is decided from a sample: it needs the full run of the scope it touches.
- A merge of near-duplicate tests keeps the intent of every assertion.

**Holes (Q4).**

- The Driver adds the obvious tests for surviving mutants; each new test kills the mutant it was
  written for and passes on the code, as the project's rules say.
- A more serious hole (a design question, a wrong behaviour, a fix in the product code) becomes a
  finding, as the QA Driver's: never fixed in the campaign.

**Delivery (Q2, Q8).**

- The Driver may split a lot between several parallel Coders delivering orthogonal test changes (no
  shared file), if it wants; how it groups the work is its choice. A lot is one `round`, whatever
  the number of its Coders.
- The campaign's runs are the Driver's own, as host background tasks polled within its turn
  (`help ci`, `host end-turn-background`), with its lease held (`lease hold`, `help lease`); a Coder
  never runs a full campaign. No file of a scope's code or tests is edited while a run of that scope
  works; the before and after measures use the same scope and the same command.
- Each lot is pushed, waits for its CI, and is proved by a Verifier at its exit before the next lot
  builds on it. Between lots the Verifier runs the project's check and the marker check and reads the
  threshold from the run's raw report, which the Driver keeps in the work folder; at the final head
  it runs the scope's measure itself. A `NOT VERIFIED` lot is a new round, as for any CR. The
  Driver's evidence plan names these claims.

**The report: `04-pruning-report.md` in the CR's folder.**

- The framework, command and scope; the before and after figures per touched scope (mutation score,
  coverage, test count, run time); the tests removed or merged, each with its reason; the tests
  added, each with the mutant it kills; the findings, one bullet each (where, what survives, why it
  is serious, the change proposed); the rule improvements recommended and which the user accepted.
- After the hand-back, the Chief of Staff offers each finding to the user as an inbox item, as for a
  QA pass ([no-pr-accept](skills/chantier/references/topics/no-pr-accept.md)); only on the user's
  word is one filed.

**Never:** fix product code for a hole; remove a test the project's rules keep; decide a removal
from a sample; start the long run before the user's yes on the plan; go below the threshold or the
80 % floor without the user's agreement; and the CR Driver's own nevers (git, forge, stash, temp
files, images, CR folder shells).

### 4. The Verifier's card: one exception (Q8)

[verifier](skills/chantier/references/verifier.md) gains one sentence: for a pruning CR, between
lots the threshold is read from the mutation tool's raw report the Driver's run wrote (an exception
to "their notes are not proof", citing the report's path and the head it ran at), and at the final
head the Verifier runs the scope's measure itself. Nothing else in the Verifier, Coder or QA Driver
cards changes.

## Decisions of `02-answers.md`

- Q0: a Pruning ("élagage") Driver finds the best means for the target project, drives the removal
  of tests and uses the Verifier at the exit to break nothing and keep the threshold: sections 1 to
  4; Studio's campaigns (CR-450 and its note) are the material.
- Q1: at most 1 point of fall per touched scope, mutation score and coverage; the user may change it;
  never below 80 % without the user's agreement; no coverage measure: the Driver asks the user, who
  may have it add one with a build-failing threshold: section 3, "The threshold".
- Q2: parallel Coders on orthogonal test changes allowed; the card gives the target and broad rules,
  the agent organises itself: section 3, "Delivery".
- Q3: the user's yes on the plan (tool, scope, duration, cost estimate) before the long run: section
  3, "The plan and the user's yes".
- Q4: obvious tests for holes added; serious holes become findings: section 3, "Holes" and "The
  report".
- Standing: the project's harness defines tool, scope and budget (chantier adds none); a marker never
  loses its last carrier; no published requirement removed; regression and boundary tests kept; no
  removal from a sample; the Verifier checks each lot at its exit, refusing work that breaks
  something or goes under the threshold: sections 3 and 4.
- Q5: destination batch-35; the release waits for it too (the batch's plan, nothing in the code).
- Q6: the card is generic and names no project's rules; the Driver reads and keeps the project's
  own; the Verifier runs the project's own check; Studio's removal rules (markers,
  `just requirements-update`, load-time zero-kill, the whole sub-folder run) stay in Studio's rules
  and are the card's first test case: section 3 and the evidence.
- Q7: the Driver accompanies the project in writing its custom rules and finding the framework that
  fits, and recommends rule improvements before the campaign: section 3, "Before the campaign".
- Q8: at the final head the Verifier runs the scope's measure; between lots, the project's check and
  the marker check, the threshold read from the raw report, an exception named in the Verifier's
  card: sections 3 ("Delivery") and 4.
- Q9: a missing mutation framework is added by the campaign's own PR after the yes on the plan:
  section 3, "The plan and the user's yes".
- Q10: two CRs; this one holds the kind, the role, the card, the CLI changes and the tests; the docs
  and the two full diagrams (`how-chantier-works.svg`, `cr-lifecycle.svg`), the Pruning Driver drawn
  as a CR's Driver with a PR, are a following docs-only CR; no release-notes bullet here: Goal and
  "Out of scope".
- Q11: the role's lists are the CR Driver's on each host (T3 Code: its three-model list): section 2.
- Settled by the Chief of Staff after the critic (2026-12-12): runs cut by the plan to fit one hold
  (section 3, "The plan"); a scope under 80 % may not fall without the user's agreement, and the
  floor bounds the user's target ("The threshold"); `no-pr-accept.md` gets one line and `judge`
  names `04-pruning-report.md` (section 1); one `round` per lot, a lot waits for CI before its
  Verifier ("Delivery"); out of a stack's chain, as a study (section 1); a real campaign on Studio is
  a separate pruning CR filed in Studio ("Out of scope"); an accepted rule improvement is written by
  the campaign's PR after the yes on the plan, and the round limit follows the plan's lots ("The
  plan").
- The earlier answer (2026-11-20): one-shot campaign, the suite may get smaller, the Driver
  accompanies the people, fixes what is cheap and files findings, generalisable from Studio's note:
  section 3.

## Out of scope

- The docs and the diagrams (the following docs-only CR, Q10): until it lands, docs that count the
  Drivers ("five Drivers" in `docs/agents-and-models.md`) stay as they are.
- A release-notes entry (the release CR names the role).
- A mutation check on every PR, or any CI job running mutations in chantier itself.
- Any mutation or coverage tool shipped by chantier, or a new `chantier.yaml` key for the threshold.
- Running a real campaign on Studio or another project: the first real campaign is a pruning CR
  filed in that project, not part of this CR's proof.
- Board changes beyond what follows from the role data.

## Files

`skills/chantier/roles.yaml`; `agents/pruning-driver.md`;
`com.github.copilot/agents/chantier-pruning-driver.agent.md`; `config/chantier.defaults.yml`;
`skills/chantier/references/pruning-driver.md` (new), `verifier.md`, `concepts.md`, `routing.md`,
`topics.json`, `topics/spec-writer-extras.md`, `topics/no-pr-accept.md`; under
`skills/chantier/scripts/cli/src/chantier/`: `core/no_pr.py`, `core/driver_roles.py`,
`commands/joining.py`, `commands/brief.py`, `commands/brief_closing.py`, `commands/validate.py`,
`playbook/context.py`, `stacks.py`, `status/judge_words.py`; the tests below.

## Evidence

- `brief` for a pruning CR writes the Pruning Driver's brief whole (its card, the floor, the CR
  Driver's facts and rows) and prints its `=== start` block with the role's models on each host; a
  test in `skills/chantier/scripts/cli/tests/test_brief.py` beside the study Driver's.
- `open` and `order add` record kind `pruning` for a specification with `kind: pruning`; `take`
  names the Pruning Driver for it; a `--no-pr` hand-back reads `findings ready` and `judge` names
  `04-pruning-report.md`, and the merge ask names it too; a test beside
  `skills/chantier/scripts/cli/tests/test_study.py`.
- A pruning CR stands in no stack's chain and its base is the default branch; a case beside
  `skills/chantier/scripts/cli/tests/test_study_stack.py`.
- `validate` reports `kind: pruning` with `kind: study` as a gap, and `pr: yes` with `kind: pruning`
  as having no effect; a case in `skills/chantier/scripts/cli/tests/test_validate.py`, on a prepared
  text (a broken input the shipped files cannot hold).
- `just roles` passes with the new entry; `test_plugin_files.py` passes (the two wrappers' bodies
  identical) and `test_roles_data.py` reads the entry; `test_model_lists.py` reads the role's
  defaults on the three hosts, equal to the CR Driver's.
- The card and the Verifier's card, read at the head under test (the shipped files, not copies): the
  card states the 1-point default, the 80 % floor with the user's agreement (bounding the user's
  target, no fall for a scope under it), the coverage question, the plan's yes before the long run,
  runs that fit one hold, the lots' rounds, the Verifier at each lot's exit, the five standing
  removal rules, holes and findings, Q7's recommendations before the campaign, and names no project;
  the Verifier's card names the raw-report exception.
- Studio as the first test case: a table in the Verifier's evidence maps each of Studio's removal
  rules and lessons (its note's "Proposed removal rules", "What a Mutation Testing Driver should do
  differently" and "Final rules") to the card line that covers it, or to Studio's own rules that the
  card makes the Driver read and keep; none left uncovered. Studio's 70.0 % score was read on a
  51-file sample of `src/core`, not a whole-scope measure: the table says so and draws no threshold
  from it.
- `just check` and the pipeline's long gate `just scenario (ubuntu-latest)` (a CLI and card change)
  green at the PR's head; before the PR is called ready to merge, the local long gate
  `chantier gate <cr> scenario` on Windows at its head, owed as AGENTS.md says for the batch's mode:
  this CR is an ordinary CR (it is not itself of kind `pruning`), so in a stack batch the top of its
  part owes the run, and in a parallel or series batch its own PR does.
- The start briefs of the other roles do not grow but by the lines this specification names (a cost
  watched at each batch's eval).

## Open questions for the Chief of Staff

None: every point the first draft left open is settled in `02-answers.md` (Q8 to Q11 and the Chief
of Staff's points after the critic).
