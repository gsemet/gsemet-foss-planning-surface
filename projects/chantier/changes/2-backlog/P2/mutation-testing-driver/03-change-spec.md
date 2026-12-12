# Pruning Driver: remove useless tests and keep the safety threshold

## Goal

The user's words (2026-12-12): a mutation testing Driver, an "élagage" (pruning) Driver, "qui devra
trouver le meilleur moyen pour le projet cible et devra piloter le retrait de tests. Il doit
utiliser le vérifier en sortie pour garantir de rien casser et garder le seuil", removing useless
tests "tout en garantissant de ne rien casser et de rester sur un seuil de coverage voir même pas
changer le score (juste 1-2% max)".

So chantier gets a new Driver role, the **Pruning Driver**, a sibling of the QA Driver, that runs one
campaign on a project's test suite:

- it finds, with the project, the mutation framework and rules that fit it (and recommends rule
  improvements before it starts);
- it removes or merges the **useless tests**: a redundant test kills no mutant that the tests kept do
  not already kill; the suite gets smaller;
- it adds the **obvious tests** for the holes (surviving mutants in code that matters) and files the
  more serious holes as findings;
- it never breaks anything: a Verifier proves each delivered lot at its exit, and the mutation score
  and the coverage of each touched scope stay within the threshold.

The main goal is the removal of useless tests with no loss of safety; adding tests for holes is the
second part. The role is generic: it names no project's rules and keeps the target project's own.

## Words

- **Campaign**: the one-shot work of a pruning CR on the project's head, from the plan to the PR.
- **Scope**: the part of the code a campaign measures and changes (a folder, a module, a package),
  as the project's harness and the approved plan name it.
- **Lot**: one set of test changes the Driver delivers and has proved before building on it (not a
  chantier batch).
- **Threshold**: the largest fall allowed, per touched scope, in the mutation score and in the
  coverage, between the campaign's before and after runs.

## What changes

### 1. A pruning CR: a CR kind of its own

A campaign is one CR, filed and grilled like any other, whose specification carries the line
`kind: pruning` under its title, where `kind: study` sits for a study
([concepts](skills/chantier/references/concepts.md), "Words").

- `open` and `order add` record kind `pruning` for such a CR (the reading that records `study`
  today: `commands/joining.py`, through a reader beside `says_study` in `core/no_pr.py`).
- `core/driver_roles.py`: `KIND_ROLES` maps `pruning` to `pruning-driver`, so `take`, the `context:`
  line and the cost shares name the Pruning Driver for it; `commands/brief.py` (`DRIVERS`),
  `commands/brief_closing.py` and `playbook/context.py` (`DRIVER_ROLES`) list it.
- A pruning CR opens a PR on the default branch, checked as a CR's and merged by the user. It stands
  in no stack's chain, as a study does (open question 4).
- A campaign that concludes nothing is worth changing hands back with its report and no PR:
  `handback <cr> ready "04-pruning-report.md" --no-pr --lease <n>` is accepted for a pruning CR, with
  the same warning a study with `pr: yes` gets when it delivers nothing.
- `validate` reports a specification that carries both `kind: pruning` and `kind: study` as a gap,
  and `pr: yes` with `kind: pruning` as having no effect (a pruning CR opens its PR without it).
- [spec-writer-extras](skills/chantier/references/topics/spec-writer-extras.md) gains one bullet: a
  pruning campaign, and only when `02-answers.md` says so, carries `kind: pruning` under its title.
- [concepts](skills/chantier/references/concepts.md), "Words": one sentence defines the pruning CR
  beside the study.

### 2. The role, as data and on both hosts

- `skills/chantier/roles.yaml`: a `pruning-driver` entry, kind `driver`, started by the Foreman or
  the Chief of Staff, unit `cr`, card `pruning-driver.md`, first line
  `chantier pruning-driver for <cr> "<title>" of batch <batch>, in the project <root>.`, the CR
  Driver's rows and commands (it rounds, gates, pushes, ships, hands back, holds a lease and waits).
- `agents/pruning-driver.md` (Claude Code) and
  `com.github.copilot/agents/chantier-pruning-driver.agent.md` (Copilot): hand-written wrappers with
  identical bodies, the CR Driver's tools; `just roles` and the plugin-files test pass.
- `config/chantier.defaults.yml`: the role's model list, escalation and effort per host
  (open question 1: which models).
- `skills/chantier/references/topics.json`: `help --for pruning-driver` lists the topics the role
  serves (the CR Driver's, and the new one below).
- [routing](skills/chantier/references/routing.md): the Pruning Driver's lines are a CR Driver's
  (one row or one sentence).

### 3. The card: `skills/chantier/references/pruning-driver.md`

The role's contract, generic, short, giving the target and broad rules only, leaving the Driver free
to organise its work (pruning-driver-Q2). Its path is a CR Driver's (`help cr-path`), with a campaign
phase in front and the rules below. What it says:

**Before the campaign: the project's rules and framework (Q6, Q7).**

- Read the project's own rules first: its first instruction file (AGENTS.md) and what it links, its
  requirement-marker rules, its test and coverage commands, its check. A user's project rules rank
  above the card; the Driver keeps them, and the card names no project's rules.
- When the project has no mutation framework or no campaign rules yet, accompany the project in
  choosing the framework that fits its language and test runner and in writing its own campaign
  rules (command, scope, removal rules), as proposals in the plan.
- When the Driver sees gaps in the project's rules (for instance no rule for requirement markers,
  for sampled runs, for tests that only reach load-time code), it recommends improvements in the
  plan, **before** the campaign starts.
- The project's harness defines the tool, the command, the scope and the budget: chantier adds no
  tool.

**The plan and the user's yes (Q3).**

- The Driver writes `<work folder>/pruning-plan.md`: the framework and command, the scope, the
  project rules read and the recommended improvements, the threshold, the coverage measure (present
  or not), the expected duration and the cost estimate, and how it will split the work.
- A short timing run to estimate the duration (a sample) is allowed before the yes; it decides no
  removal.
- The Driver then hands back `blocked question: plan <path>` with an answer wait, the way any
  Driver's question reaches the user (`help driver-question`). The long run starts only after the
  user's yes on the plan, recorded in `02-answers.md` by the Chief of Staff and passed as a note to
  the next Driver, with any change the user made to it.

**The threshold (Q1).**

- By default, per touched scope, the mutation score and the coverage fall by at most 1 point between
  the before and after runs.
- The user may change the target to fit the project's complexity, in the plan they approve (or in
  the project's own rules).
- The card says clearly: the target is never set below 80 % without the user's agreement
  (open question 2: a scope already under 80 % before the campaign).
- When the project has no coverage measure today, the Driver asks the user, in the plan, whether
  they accept that, or want it to add a coverage calculation and a threshold that fails the build;
  with the user's yes the PR adds them to the project.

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

**Delivery (Q2).**

- The Driver may split the work between several parallel Coders delivering orthogonal test changes
  (no shared file), if it wants; how it groups lots is its choice.
- The campaign's long runs are the Driver's own, as host background tasks polled within its turn
  (`help ci`, `host end-turn-background`), with its lease held (`help lease`); a Coder never runs a
  full campaign. No file of the scope's code or tests is edited while a run of that scope works; the
  before and after runs measure the same scope with the same command.
- Each lot is pushed and proved by a Verifier at its exit before the next lot builds on it, the
  final head included: the project's check green, the threshold kept on each touched scope, every
  requirement marker still carried. A `NOT VERIFIED` lot is a new round, as for any CR. The
  Driver's evidence plan names these claims for the Verifier (the Verifier card does not change).

**The report: `04-pruning-report.md` in the CR's folder.**

- The framework, command and scope; the before and after figures per touched scope (mutation score,
  coverage, test count, run time); the tests removed or merged, each with its reason; the tests
  added, each with the mutant it kills; the findings, one bullet each (where, what survives, why it
  is serious, the change proposed); the rule improvements recommended and which the user accepted.
- After the hand-back, the Chief of Staff offers each finding to the user as an inbox item, as for a
  QA pass; only on the user's word is one filed.

**Never:** fix product code for a hole; remove a test the project's rules keep; decide a removal
from a sample; start the long run before the user's yes on the plan; go below the threshold or the
80 % floor without the user's agreement; and the CR Driver's own nevers (git, forge, stash, temp
files, images, CR folder shells).

### 4. Docs and diagrams

The role goes into chantier's docs and its SVG diagrams beside the QA Driver (the answer of
2026-11-20):

- Every diagram that draws the QA driver draws the Pruning driver beside it, with one line ("removes
  useless tests, keeps the threshold"), and its `-texts.md` file says the same: today
  `docs/how-chantier-works.svg`, `docs/how-chantier-works-simple-direct.svg`,
  `docs/how-chantier-works-simple-foreman.svg`, `docs/cr-lifecycle.svg`,
  `docs/cr-lifecycle-simple.svg`, `docs/batch-flow.svg` and `docs/batch-flow-server.svg`, and their
  texts files where they exist.
- Every doc page that lists the Drivers names it: `docs/agents-and-models.md` ("five Drivers" becomes
  six, with the context settings that apply to them), `docs/use-cases.md` and the other pages that
  name the QA driver.
- The diagrams' before and after go in the PR as
  `.agents/guidelines/screenshots.guidelines.md` says.
- A release-notes entry.

## Decisions of `02-answers.md`

- Q0: a Pruning ("élagage") Driver finds the best means for the target project, drives the removal
  of tests and uses the Verifier at the exit to break nothing and keep the threshold: sections 1 to
  3; Studio's campaigns (CR-450 and its note) are the material.
- Q1: at most 1 point of fall per touched scope, mutation score and coverage; the user may change it;
  the card says never below 80 % without the user's agreement; no coverage measure: the Driver asks
  the user, who may have it add one with a build-failing threshold: section 3, "The threshold".
- Q2: parallel Coders on orthogonal test changes allowed; the card gives the target and broad rules,
  the agent organises itself: section 3, "Delivery".
- Q3: the user's yes on the plan (tool, scope, duration, cost estimate) before the long run: section
  3, "The plan and the user's yes".
- Q4: obvious tests for holes added; serious holes become findings: section 3, "Holes" and "The
  report".
- Standing: the project's harness defines tool, scope and budget (chantier adds none); a marker never
  loses its last carrier; no published requirement removed; regression and boundary tests kept; no
  removal from a sample; the Verifier checks each lot at its exit: section 3.
- Q5: destination batch-35; the release waits for it too (nothing in the code: the batch's plan).
- Q6: the card is generic and names no project's rules; the Driver reads and keeps the project's
  own; the Verifier runs the project's own check; Studio's removal rules (markers,
  `just requirements-update`, load-time zero-kill, the whole sub-folder run) stay in Studio's rules
  and are the card's first test case: section 3 and the evidence.
- Q7: the Driver accompanies the project in writing its custom rules and finding the framework that
  fits, and recommends rule improvements before the campaign: section 3, "Before the campaign".
- The earlier answer (2026-11-20): one-shot campaign, the suite may get smaller, the Driver
  accompanies the people, fixes what is cheap and files findings, generalisable from Studio's note,
  in the docs and the SVGs: sections 3 and 4.

## Out of scope

- A mutation check on every PR, or any CI job running mutations in chantier itself.
- Any mutation or coverage tool shipped by chantier, or a new `chantier.yaml` key for the threshold.
- Running a real campaign on Studio or another project: the first real campaign is a pruning CR
  filed in that project (open question 3).
- A change to the Verifier, Coder or QA Driver cards beyond a mention where they list the Drivers.
- Board changes beyond what follows from the role data (a kind label, if the board shows study's,
  follows the same path).

## Evidence

- `brief` for a pruning CR writes the Pruning Driver's brief whole (its card, the floor, the CR
  Driver's facts and rows) and prints its `=== start` block with the role's models; a test in
  `skills/chantier/scripts/cli/tests/test_brief.py` beside the study Driver's.
- `open` and `order add` record kind `pruning` for a specification with `kind: pruning`, and `take`
  names the Pruning Driver for it; `handback ... --no-pr` is accepted for it with the warning; a test
  beside `skills/chantier/scripts/cli/tests/test_study.py`.
- `validate` reports `kind: pruning` with `kind: study`, and `pr: yes` with `kind: pruning`; a case in
  `skills/chantier/scripts/cli/tests/test_validate.py`, on a prepared text (a broken input the shipped files cannot hold).
- `just roles` passes with the new entry; `skills/chantier/scripts/cli/tests/test_plugin_files.py` passes (the two wrappers'
  bodies identical); `skills/chantier/scripts/cli/tests/test_model_lists.py` reads the role's defaults.
- The card, read at the head under test: it states the 1-point default, the 80 % floor with the
  user's agreement, the coverage question, the plan's yes before the long run, the Verifier at each
  lot's exit, the five standing removal rules, holes and findings, Q7's recommendations before the
  campaign, and names no project.
- Studio as the first test case: a table in the Verifier's evidence maps each of Studio's removal
  rules and lessons (its note's "Proposed removal rules", "Final rules" and "What a Mutation Testing
  Driver should do differently") to the card line that covers it or to Studio's own rules that the
  card makes the Driver read and keep; none left uncovered.
- The diagrams and their texts files show the Pruning driver beside the QA driver; before and after
  images in the PR.
- `just check` and the long gate `just scenario` (a CLI and card change) green at the PR's head; on
  Windows, the local `chantier gate <cr> scenario` as AGENTS.md asks of the stack's top.
- The start briefs of the other roles do not grow but by the lines this specification names (a cost
  watched at each batch's eval).

## Open questions for the Chief of Staff

1. **Models.** The role's default model list, escalation and effort per host: the CR Driver's
   (Claude Code `claude-sonnet-5-5`, effort medium; Copilot `claude-sonnet-5.5`)? A new role's list
   needs the user's yes.
2. **A scope already under 80 %.** Studio's `src/core` stood at 70 % before its campaign. Does the
   80 % floor forbid any fall there without the user's agreement (only the 1-point rule never
   applying), or does it only bound the target the user sets?
3. **First real campaign.** Is a real campaign on Studio part of proving this CR, or a pruning CR
   filed in Studio after it merges?
4. **Stack batches.** Does a pruning CR stand outside any stack's chain, as a study does (its PR on
   the default branch), or may it be stacked?
5. **Rounds.** A campaign may need more lots than the batch's round limit allows CRs (three rounds
   today). Does the round limit apply unchanged (lots grouped into at most three rounds), or does a
   pruning CR get a higher limit?
6. **Rule improvements in the PR.** When the user accepts a recommended rule improvement (Q7), does
   the campaign's PR write it into the project's rules files, or does it go to the project as a
   finding?
