# A study Driver: studies and experiments that open no PR

## Goal

A study or an experiment is a CR whose result is a report, never a PR. Today such a CR is driven
by the CR Driver through the whole code flow: in batch-34 the study CR-580 (cr-dev-speed) went
through Coder, Inspector and Verifier rounds, its Coder spent 10.15 USD over 4 rounds (one on
the escalation model), the CR 16.06 USD in all, and it then waited, with no PR, for a way to end
(`intake/request.md`); it has since ended done in batch-34, and this CR does not touch it.

The owner wants a simple study Driver of its own: it may write code for prototypes or mocks, but
it does not follow the CR Driver's full flow (study-driver-Q2). Its code is thrown away, only the
report stays (study-driver-Q3). Whether a CR is a study is decided at the grill and written in its
specification; the Foreman then starts the study Driver by itself (study-driver-Q1). When the
report is handed back, the Chief of Staff asks the user whether another model reviews it, with
the cost of each model offered (study-driver-Q5), then lists the findings and files as CRs those
the user keeps (study-driver-Q4).

The end of a CR that opens no PR already exists and is reused unchanged in its principle:
`handback <cr> ready <note> --no-pr`, the state **findings ready** (🔵), the user's `order accept`,
the state **done** (☑️) (`references/topics/no-pr-handback.md`, `no-pr-accept.md`).

## Decisions of the grill (02-answers.md)

| Answer | Decision | Where it lands below |
|---|---|---|
| study-driver-Q1 | The grill decides with the user that a CR is a study, and its specification says so; the Foreman starts the study Driver by itself, with no ask to the user. | Areas 1, 2, 3 |
| study-driver-Q2 | A simple study Driver: it may code prototypes or mocks; it does not follow the CR Driver's flow (no rounds, no Coder/Inspector/Verifier loop, no ship, gate, push or PR). | Areas 3, 4 |
| study-driver-Q3 | Its code is throwaway, in a separate space, never pushed; only the report stays. | Area 4 |
| study-driver-Q4 | The Chief of Staff lists the report's findings and files as CRs those the user keeps. | Area 6 |
| study-driver-Q5 | The Chief of Staff asks the user whether another model reviews the report, offering for instance Opus, Gemini Neon or Fable, each with its cost. | Area 6 |

The Chief of Staff settled the writer's four questions of implementation detail (`02-answers.md`,
last section): the study Driver takes the QA Driver's model lists (area 4); the user's pick at the
review ask is the yes for that model and that review, passed by `--offered` limited to that model,
with no new option (area 6); the long gate is the in-process tests, with no scenario case unless
one is needed to cover a refusal (Evidence); CR-580 is moot, already done.

## What changes

### 1. How a CR is marked a study (the grill, the specification)

- A study CR's `03-change-spec.md` carries the line `kind: study` under its title, where an
  `issue:` line sits (`references/concepts.md`, "Tracker issue"); the spec says in words, as
  today, that it opens no PR and where its report goes.
- The Griller (`references/griller.md`, `griller-skill.md`) and the Chief of Staff's grill
  (`chief-of-staff.md`) ask the user, when the request's result looks like a report rather than a
  change to the code (a study, an analysis, an experiment, a benchmark), whether the CR is a
  study. The answer is recorded in `02-answers.md` like any other.
- The Spec-writer (`references/spec-writer.md`, or `references/topics/spec-writer-extras.md`,
  item "An analysis or QA CR") writes the `kind: study` line when `02-answers.md` says the CR is
  a study, and only then.
- `concepts.md`, "Words": the word **study** (a CR of kind `study`) next to the release CR and
  the fix CR.

### 2. The CLI records the kind at the CR's join

- `open` and `order add` (`commands/joining.py`, `join_cr`; `commands/opening.py`,
  `_open_crs`; `commands/orders_apply.py`) read the joining CR's specification and record kind
  `study` (`core/records.py`, `CrEntry.kind`) when it holds the `kind: study` line; otherwise the
  kind stays as today (`change`, `release` with `--release`, `fix`). A CR marked both as the
  release of `open --release` and as a study is refused with one line naming both.
- `facts` already prints the kind (`commands/facts.py`: `CR-<n> "<title>" (study) ...`).
- A study takes no place in a stack or a series in any state (not only once findings ready):
  the stack chain and the series skip it as they skip a release (`stack_chain.py`, `stacks.py`,
  `core/no_pr.py`, `holds_no_place` and `out_of_place`), and `take stack` never takes it.

### 3. `take <cr>` of a study names the study Driver

- `concepts.md`, "A Driver's prompt", gets one row, read by `driver_prompt.py`, `driver_row`:

  | Driver | Started after | Card | `writes:` | `Team:` | `Rewrites:` |
  | --- | --- | --- | --- | --- | --- |
  | `study-driver` | `take <cr>`, a CR of kind `study` | `study-driver.md` | none | none | none |

  `writes: none` keeps the study Driver outside the write guard, as the QA Driver: it writes its
  throwaway worktree and the CR's folder, which one `writes:` line cannot both hold, and no
  `hooks/` change is made.
- The first-line table of `concepts.md` gets the study Driver in the Drivers' row:
  `chantier study-driver for <cr> "<title>" of batch <batch>, in the project <root>.`
- The Foreman (`references/foreman.md`), and the Chief of Staff in direct mode, start it from
  `take <cr>` and `brief` as any Driver, by itself (study-driver-Q1).
- The CLI's Driver lists take the new role: `commands/brief.py` (`DRIVERS`),
  `commands/brief_closing.py` (its closing `next <cr> --lease <n>` line),
  `commands/context_size.py` (a study's Driver is `study-driver`), `playbook/context.py`
  (`DRIVER_ROLES`; the context limits apply to it), and the comment of
  `config/chantier.defaults.yml` above `context:` names it.

### 4. The study Driver: its role, card and agent files

- `skills/chantier/roles.yaml`: a role `study-driver`, kind `driver`, started by `foreman` and
  `chief-of-staff`, `writes: none`, unit `cr`, card `study-driver.md`, reply
  `study-driver.md#Study Driver`, first line as above; commands `note`, `phase`, `handback`,
  `handoff`, `lease`, `wait`, `msg`, `next`, `host`, `help` (no `round`, `gate`, `push`, `ship`);
  host rows as the QA Driver's; tools on Claude Code `Bash, PowerShell, Read, Edit, Write, Grep,
  Glob, SendMessage, Monitor, TaskStop` (no `Agent`: it starts no child), on Copilot `execute,
  read, edit, search, read_agent, write_agent, list_agents`.
- Two hand-written agent files with identical bodies: `agents/study-driver.md` and
  `com.github.copilot/agents/chantier-study-driver.agent.md`, on the model of `qa-driver.md`.
- `config/chantier.defaults.yml`: a `study-driver` entry on each host, the same as the QA
  Driver's (Claude Code `claude-sonnet-5-5`, effort `medium`; Copilot `claude-sonnet-5.5`;
  T3 Code `[claude-sonnet-5-5, gemini-4-carbon, gpt-6.1-terra]`, effort `medium`), no
  `escalation` (Drivers never escalate).
- The card `skills/chantier/references/study-driver.md` says, and only this:
  - Goal: answer the study's question as its specification asks, and hand back a report.
  - Its unit is one CR; it holds a lease like any Driver (`lease <cr> renew`, `hold` before a
    long run) and its context limit like any Driver (the `context:` line, `maximum reached`:
    note, then `handback <cr> blocked context: ...`).
  - It may write and run code itself for prototypes, mocks and measures, only in a detached
    worktree of its own at the head of the default branch (the QA Driver's way,
    `references/topics/qa-results.md`), never on a `chantier/*` branch; it never commits,
    pushes, opens a PR or writes on the forge, and edits no file of the main checkout.
  - It starts no child (no Coder, Inspector, Verifier, Investigator, Debugger), runs no round,
    gate, ship or push.
  - Its report is `04-study-report.md` in the CR's folder: the question, what was tried, the
    measures, the conclusion, and its findings, one bullet each, each a change it proposes
    (what, why, its evidence). Code that proves a point is quoted in the report in short
    excerpts; nothing else of the worktree is kept.
  - Its end: it removes its worktree, stops its background tasks
    (`$CHANTIER host stop-own-background-task`), runs
    `$CHANTIER handback <cr> ready "04-study-report.md" --no-pr --lease <n>` (or
    `blocked <reason>`), then the host's hand-back; it replies with the line `handback` printed.
  - Its never list carries over the CR Driver's that apply (no `git stash`, no secrets or
    personal data in the CR's folder, no image with the username or home folder, no scripts or
    kept files in temp or scratchpad, no shell folder inside a CR folder, no issue touched).
- `references/topics.json` gets the card's rare-case topics it names (at least `session-shell`,
  `lease`, `qa-results`, `steering-messages`), and `help --for study-driver` lists them.
- `CONTRIBUTING.md` (the list of Driver cards) and `skills/chantier/references/hosts/*.json`
  (the rows whose `roles` list the QA Driver and apply to a Driver with no children:
  `start-driver`, `driver-hand-back`, `driver-messages-steering-direct`, `end-turn-background`,
  `stop-own-background-task`, `compact`) name the study Driver. The `write-guard` row does not.

### 5. Commands on a study CR

- `round`, `ship`, `gate` and `push` on a CR of kind `study` are refused with one line that
  names the study's way: `refused: CR-<n> is a study: it opens no PR; its Driver hands back with
  handback CR-<n> ready <report> --no-pr`.
- `handback <cr> ready <note>` without `--no-pr` on a study is refused with the same line.
- `handback <cr> ready <note> --no-pr` on a study (`commands/no_pr.py`, `hand_back`) records no
  `no verdict` warning, since a study has no Verifier by design (study-driver-Q2): the CR reads
  `findings ready` with no `, no verdict` qualifier (`core/no_pr.py`, `qualifier`). Its other
  warnings stay as today (commits of its own, a recorded PR).
- `next <cr> --lease <n>` on a study gives the study's steps (report, then the `--no-pr`
  hand-back), never a round.
- `order accept`, `order drop`, the batch's end cleanup and `close` act on a study as on any CR
  handed back with `--no-pr`.

### 6. The Chief of Staff: review of the report, then the findings

- `references/topics/no-pr-accept.md` and `chief-of-staff.md`: when a study reads
  `findings ready`, the Chief of Staff, before it asks for `order accept`, asks the user (with the
  ask tool) whether another model reviews the report (study-driver-Q5). It offers the models of
  the `retro-critic` role's list on the batch's host (`models` prints it; on T3 Code Fable, Gemini
  Neon, Astra, Opus, Sol; on Claude Code Fable, Opus), each with its price per million tokens
  from chantier's price table (`costs/transcripts.py`, `PRICE`, and a project's `prices:`), or
  `not priced`, and "no review" as one choice. Only models of that list are offered (the
  floor, rule 3).
- On a model chosen, it starts the `retro-critic` on that model with the report's findings as
  its points: the critic already judges "a report's suggestions", keep, merge or drop
  (`roles.yaml`). The user's pick at this ask is the yes for that model and for this one review
  only (the floor, rule 3); it changes no configuration. The model is passed to `brief` by
  `--offered` limited to it, with no new option:
  `brief retro-critic --points <CR folder>/04-study-report.md --offered <provider>/<model>`, so
  that the `=== start` block's `model:` line names the chosen entry even when it is not the
  list's first (`playbook/choice.py`, `choose`). Its verdict is shown to the user with the
  findings. On "no review", nothing is started. The card's wording of this ask and its `brief`
  line go in `no-pr-accept.md`. On a host where `--offered` is refused (Claude Code, Copilot),
  the means for an entry other than the list's first is open (question 1).
- Then, as `no-pr-accept.md` already says: the user's word is `order accept`; the Chief of Staff
  lists the findings (with the critic's verdict when there was one) and files with `file`, one
  item each, those the user keeps, naming the CR and `04-study-report.md` (study-driver-Q4).
- `judge <cr>` on a study prints the report's path and the review offer's wording, as it prints
  a findings ready CR's ask today.

### 7. The eval kit

- `evals/kit/audit.py` knows the study Driver: `DRIVERS` holds it, and its detached worktree of
  the default branch is allowed as the QA Driver's is (the checks near `role == "qa-driver"`).
  No new eval campaign; the frozen 5 CRs of `evals/kit/sandbox-crs/` stay as they are.

## Out of scope

- No change to the QA Driver, the CR Driver's flow for change and fix CRs, or the release CR.
- No new command, and no change to `order accept`'s or `close`'s mechanics (CR-590
  close-no-pr-cr's ground).
- CRs already in a batch keep their kind; nothing converts an older CR to a study.
- A study's prototype kept as a file, an image or a PR: not done; only the report stays.
- The board's display of the kind (it shows what `facts` and the record give, unchanged).
- No `hooks/` or `types/` change (so no `just mod`); no scenario step for a study, unless one is
  needed to cover a refusal that the in-process tests cannot reach.

## Evidence

Tests in `skills/chantier/scripts/cli/tests/`, in-process on a prepared state, few and
parametrized:

- `open` and `order add` of a CR whose `03-change-spec.md` holds `kind: study` record kind
  `study`; one without the line records `change`; `open --release` on a study is refused.
- `take` of a study prints the study Driver's row: `brief` writes the brief of `study-driver`
  with its card `study-driver.md`, no `writes:`, `Team:` or `Rewrites:` line
  (`test_driver_prompt.py`, `test_brief.py`).
- `round`, `ship`, `gate`, `push` and `handback ready` without `--no-pr` on a study are refused
  with the line of area 5; `handback ready --no-pr` is accepted, records no `no verdict`
  warning, and the CR reads `findings ready` with no qualifier.
- A stack batch holding a study: `take stack` does not take it, and the chain skips it.
- `roles.yaml` against both agent files and the shipped defaults (`just roles`,
  `test_roles_data.py`, `test_plugin_files.py`, `test_model_lists.py`), each reading the shipped
  files at the head under test; the brief's size figures (`test_brief_bytes.py`) and the context
  limits (`test_context_limits.py`) take the new role.
- `help --for study-driver` lists the card's topics, each existing in `topics.json`.
- On T3 Code, `brief retro-critic --points <report> --offered <provider>/<model>` naming an entry
  further down the list (Opus) prints `model:` with that entry in its `=== start` block
  (`test_brief.py`, or the model-choice tests).
- `just check` passes on the three systems; the CR changes the CLI and the cards, so the
  pipeline's `just scenario (ubuntu-latest)` job is green at the PR's head, and the local
  `chantier gate <cr> scenario` runs before the PR is called ready to merge (AGENTS.md).

The study Driver's real run on a host (a study CR taken in a batch, the report handed back, the
review offer and the filing) is not proved by these tests: it is proved by the first study CR
the next batch holds, which the Chief of Staff names in that batch's plan.

## Questions for the Chief of Staff

1. `--offered` and `--provider` are refused on any host but T3 Code (`playbook/choice.py`,
   `read_offered`: "--offered and --provider are for T3 Code only"). On Claude Code the
   `retro-critic` list is `[claude-fable-5-2, claude-opus-5-5]` and on Copilot it has five
   entries, so the settlement (pass the pick by `--offered`, no new option) gives no means there
   when the user picks an entry other than the first. Which is wanted: offer on those hosts only
   the list's first model (and "no review"), or let the Chief of Staff start the critic with the
   chosen entry of the list in place of the `model:` line `brief` prints (the user's pick being
   the yes), or allow `--offered` on those hosts for this use?
