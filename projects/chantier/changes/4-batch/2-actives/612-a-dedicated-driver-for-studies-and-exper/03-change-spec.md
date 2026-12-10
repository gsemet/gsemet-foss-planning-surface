# A study Driver: studies and experiments that open no PR

## Goal

A study or an experiment is a CR whose result is a report, never a PR. Today the CR Driver
drives such a CR through the whole code flow: in batch-34 the study CR-580 (cr-dev-speed) went
through Coder, Inspector and Verifier rounds. Its Coder spent 10.15 USD over 4 rounds (one on
the escalation model) and the CR 16.06 USD in all, and it then waited, with no PR, for a way to
end (`intake/request.md`). It has since ended done in batch-34, and this CR does not touch it.

The owner wants a simple study Driver of its own. It may write code for prototypes or mocks, but
it does not follow the CR Driver's full flow (study-driver-Q2). Its code is thrown away and only
the report stays (study-driver-Q3). The grill decides whether a CR is a study, and its
specification says so; the Foreman then starts the study Driver by itself (study-driver-Q1).
When the report is handed back, the Chief of Staff asks the user whether another model reviews
the whole report, with the cost of each model offered (study-driver-Q5, Q6). It then lists the
findings and files as CRs those the user keeps (study-driver-Q4).

The end of a CR that opens no PR already exists and is reused in its principle:
`handback <cr> ready <note> --no-pr`, the state **findings ready** (🔵), the user's
`order accept`, the state **done** (☑️) (`references/topics/no-pr-handback.md`,
`no-pr-accept.md`).

## Decisions of the grill (02-answers.md)

| Answer | Decision | Where it lands below |
|---|---|---|
| study-driver-Q1 | The grill decides with the user that a CR is a study, and its specification says so; the Foreman starts the study Driver by itself, with no ask to the user. | Areas 1, 2, 3 |
| study-driver-Q2 | A simple study Driver: it may code prototypes or mocks; it does not follow the CR Driver's flow (no rounds, no Coder/Inspector/Verifier loop, no ship, gate, push or PR). | Areas 3, 4, 5 |
| study-driver-Q3 | Its code is throwaway, in a separate space, never pushed; only the report stays. | Area 4 |
| study-driver-Q4 | The Chief of Staff lists the report's findings and files as CRs those the user keeps. | Area 6 |
| study-driver-Q5 | The Chief of Staff asks the user whether another model reviews the report, offering for instance Opus, Gemini Neon or Fable, each with its cost. | Area 6 |
| study-driver-Q6 | The other model reviews the whole report (method, measures, conclusion and findings) under a review text of its own. | Areas 6, 7 |
| study-driver-Q7 | A CR declared `after` a study waits until the study is findings ready or ended; only the stack's chain skips a study. | Area 2 |

The Chief of Staff's settlements (`02-answers.md`, implementation detail):

1. The study Driver takes the QA Driver's model lists (area 4).
2. The user's pick at the review ask is the yes for that model and for that review only. It is
   passed by `--offered` limited to that model, with no new option (area 6), and this CR adds
   that case to the two `AGENTS.md` rules on model choice (area 8).
3. The long gate is the in-process tests, with no scenario case unless one is needed to cover a
   refusal (Evidence).
4. CR-580 is moot: it already ended done.
5. On a host where `--offered` is refused (Claude Code, Copilot), the ask offers only the list's
   first model, with its cost, or no review (area 6).

The critic's findings the user settled ("Les importantes seules", `02-answers.md`):

- The study Driver works in its own detached worktree. A study shows no `worktree:` line with a
  branch and records neither of the two worktree warnings (areas 4, 5).
- The Chief of Staff's card alone words the review offer; `judge` only names the report and
  says the CR is a study (area 6).
- `--offered` stays limited to the user's pick, and both `AGENTS.md` rules name that case
  (area 8).
- The ask shows each model's price per million tokens, or `not priced` where chantier has none
  (area 6).

Settled after the second critic run ("Les importantes seules", `02-answers.md`): the review is a
new read-only critic role, `study-reviewer`, with its own card (area 7).

## What changes

### 1. How a CR is marked a study (the grill, the specification)

- A study CR's `03-change-spec.md` carries the line `kind: study` under its title, where an
  `issue:` line sits (`references/concepts.md`, "Tracker issue"). The spec also says in words,
  as today, that it opens no PR and where its report goes.
- The Griller (`references/griller.md`, `griller-skill.md`) and the Chief of Staff's grill
  (`chief-of-staff.md`) ask the user whether the CR is a study when the request's result looks
  like a report rather than a change to the code (a study, an analysis, an experiment, a
  benchmark). The answer is recorded in `02-answers.md` like any other.
- The Spec-writer (`references/spec-writer.md`, or `references/topics/spec-writer-extras.md`,
  item "An analysis or QA CR") writes the `kind: study` line when `02-answers.md` says the CR is
  a study, and only then.
- `concepts.md`, "Words": the word **study** (a CR of kind `study`) next to the release CR and
  the fix CR.
- The board's excerpt reader (`board/backlog.py`, `_first_paragraph`) skips a `kind:` line as it
  skips an `issue:` line, so a study's excerpt stays its first paragraph of text.

### 2. The CLI records the kind at the CR's join

- `open` and `order add` (`commands/joining.py`, `join_cr`; `commands/opening.py`,
  `_open_crs`; `commands/orders_apply.py`) read the joining CR's specification and record kind
  `study` (`core/records.py`, `CrEntry.kind`) when it holds the `kind: study` line. Otherwise
  the kind stays as today (`change`, `release` with `--release`, `fix`).
- A CR whose spec holds `kind: study` is refused, with one line naming both kinds, wherever
  another kind would be given to it: `open --release`, `order release`
  (`commands/orders_release.py`, `release_cr`/`join_cr(kind="release")`) and
  `order add --fix-for` (`commands/orders_apply.py`, `add_cr(kind="fix")`):
  `refused: CR-<n> is a study (kind: study in its specification); it cannot join as a <release|fix>`.
- `facts` already prints the kind (`commands/facts.py`: `CR-<n> "<title>" (study) ...`).
- A study stands in no chain, in any state (study-driver-Q7): `stacks.py` `in_order` leaves out
  a CR of kind `study`, so the chain, the series order, `forming`, `next_merge` and
  `stack_chain.py` skip it, no CR stands on its branch (`_below_with_pr`, `_start_owner`), and
  `take stack` never takes it. This is a test on the kind, beside `out_of_place`; it is not done
  through `holds_no_place`.
- `core/no_pr.py` `holds_no_place` and `out_of_place` stay as today (findings ready or done;
  ended), so a CR listed `after` a study (`depends.json`) still waits for it until the study is
  findings ready or ended (study-driver-Q7): `stacks.py` `_open_after` and `board/crs.py`
  `_open_after` keep the study among a CR's open dependencies while it is taken, blocked or
  parked, and `forming` does not offer the waiting CR to a stack before then.

### 3. `take <cr>` of a study names the study Driver

- `concepts.md`, "A Driver's prompt", gets one row, read by `driver_prompt.py`, `driver_row`:

  | Driver | Started after | Card | `writes:` | `Team:` | `Rewrites:` |
  | --- | --- | --- | --- | --- | --- |
  | `study-driver` | `take <cr>`, a CR of kind `study` | `study-driver.md` | none | none | none |

  `writes: none` keeps the study Driver outside the write guard, as the QA Driver: it writes its
  detached worktree and the CR's folder, which one `writes:` line cannot both hold, and no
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
- `concepts.md`, "Escalation", second trigger: the list of CRs with no rounds that go to the
  user's question ("release, QA order, `fix:`") adds the study. A study blocked twice is never
  taken again with `--note "escalate: ..."`.

### 4. The study Driver: its role, card and agent files

- `skills/chantier/roles.yaml`: a role `study-driver`, kind `driver`, started by `foreman` and
  `chief-of-staff`, `writes: none`, unit `cr`, card `study-driver.md`, reply
  `study-driver.md#Study Driver`, first line as above.
  - Commands: `note`, `phase`, `handback`, `handoff`, `lease`, `wait`, `msg`, `next`, `host`,
    `help` (no `round`, `gate`, `push`, `ship`).
  - Host rows, listed once: `driver-messages-steering-direct`, `driver-hand-back`,
    `start-driver`, `start-generic-agent` (yes: on Copilot an agent with a model is started
    generic, as the QA Driver), `end-turn-background`, `stop-own-background-task`, `compact`.
    No `write-guard` (its `writes:` is `none`) and no `effort-at-start` beyond what the QA
    Driver has.
  - Tools: on Claude Code `Bash, PowerShell, Read, Edit, Write, Grep, Glob, SendMessage, Monitor,
    TaskStop` (no `Agent`: it starts no child); on Copilot `execute, read, edit, search,
    read_agent, write_agent, list_agents`.
- Two hand-written agent files with identical bodies, on the model of `qa-driver.md`:
  `agents/study-driver.md` and `com.github.copilot/agents/chantier-study-driver.agent.md`.
- `config/chantier.defaults.yml`: a `study-driver` entry on each host, the same as the QA
  Driver's (Claude Code `claude-sonnet-5-5`, effort `medium`; Copilot `claude-sonnet-5.5`;
  T3 Code `[claude-sonnet-5-5, gemini-4-carbon, gpt-6.1-terra]`, effort `medium`), no
  `escalation` (Drivers never escalate).
- The card `skills/chantier/references/study-driver.md` says, and only this:
  - Goal: answer the study's question as its specification asks, and hand back a report.
  - Its unit is one CR. It holds a lease like any Driver (`lease <cr> renew`, `hold` before a
    long run) and its context limit like any Driver (the `context:` line, `maximum reached`:
    note, then `handback <cr> blocked context: ...`).
  - Its space: it may write and run code itself for prototypes, mocks and measures, only in a
    detached worktree of its own at the head of the default branch, never on a `chantier/*`
    branch. The card states the two commands itself, not through `qa-results`:
    `git -C <main checkout> worktree add --detach <path> <default branch>` at its start, with
    `<path>` the CR's recorded worktree path (`facts`, `worktree:`), and
    `git -C <main checkout> worktree remove <path>` at its end. It never commits, pushes, opens a
    PR or writes on the forge, and edits no file of the main checkout.
  - It starts no child (no Coder, Inspector, Verifier, Investigator, Debugger) and runs no round,
    gate, ship or push.
  - Its report is `04-study-report.md` in the CR's folder: the question, the method (what was
    tried), the measures, the conclusion, and its findings, one bullet each, each a change it
    proposes (what, why, its evidence). Code that proves a point is quoted in the report in short
    excerpts; nothing else of the worktree is kept.
  - Its end: it removes its worktree, stops its background tasks
    (`$CHANTIER host stop-own-background-task`), runs
    `$CHANTIER handback <cr> ready "04-study-report.md" --no-pr --lease <n>` (or
    `blocked <reason>`), then the host's hand-back. It replies with the line `handback` printed.
  - Its never list carries over the CR Driver's that apply: no `git stash`, no secrets or
    personal data in the CR's folder, no image with the username or home folder, no scripts or
    kept files in temp or scratchpad, no shell folder inside a CR folder, no issue touched.
- `references/topics.json` gets the topics the card names (`session-shell`, `lease`,
  `steering-messages` at least; not `qa-results`), and `help --for study-driver` lists them.
- `CONTRIBUTING.md` (the list of Driver cards) names the study Driver. In
  `skills/chantier/references/hosts/*.json`, every row whose `roles` lists the QA Driver also
  lists the study Driver: `start-driver`, `model-at-start`, `effort-at-start`,
  `start-generic-agent`, `fallback-start`, `driver-hand-back`, `driver-messages-steering-direct`,
  `stop-own-background-task`, `end-turn-background`, and on T3 Code `models`.

### 5. Commands on a study CR

- `round`, `ship`, `gate` and `push` on a CR of kind `study` are refused with one line naming
  the study's way:
  `refused: CR-<n> is a study: it opens no PR; its Driver hands back with handback CR-<n> ready <report> --no-pr`.
- `handback <cr> ready <note>` without `--no-pr` on a study is refused with the same line.
- `facts` and the brief of a study print no `worktree: ... branch ... base ...` line and no
  `not created yet: a Driver creates it first` (`commands/facts.py`, the `worktree:` line). They
  print `worktree: <path> (detached, the study Driver's own, removed at its end)` instead. The
  record keeps the entry's `branch` and `worktree` fields as `new_entry` writes them
  (`commands/joining.py`), so the record's shape does not change; no branch is ever created.
- `handback <cr> ready <note> --no-pr` on a study (`commands/no_pr.py`, `hand_back`, `_look`):
  - records no `no verdict` warning, since a study has no Verifier by design (study-driver-Q2):
    the CR reads `findings ready` with no `, no verdict` qualifier (`core/no_pr.py`,
    `qualifier`);
  - records neither `no worktree at ...: its files were not checked` nor
    `own commits not counted: ... the branch and worktree will be kept`: on a study `_look`
    neither reads the worktree nor counts the branch's commits;
  - still records the warning of a recorded PR (`_pr_warning`), which a study should never have.
- `next <cr> --lease <n>` on a study gives the study's steps (report, then the `--no-pr`
  hand-back), never a round.
- `order accept`, `order drop`, the batch's end cleanup and `close` act on a study as on any CR
  handed back with `--no-pr`. The cleanup finds no branch of the study's and keeps nothing on a
  `kept:` line for it.

### 6. The Chief of Staff: the review offer, the review, then the findings

- The offer (`references/topics/no-pr-accept.md` and `chief-of-staff.md`; worded by the card
  alone). When a study reads `findings ready`, the Chief of Staff asks the user, with the ask
  tool and before it asks for `order accept`, whether another model reviews the whole report
  (study-driver-Q5, Q6):
  - It offers the models of the `study-reviewer` role's list on the batch's host (`models`
    prints it), each with its price per million tokens (input and output) from chantier's
    price table (`costs/transcripts.py`, `PRICE`, and a project's `prices:`), or
    `not priced` where chantier has none, and "no review" as one choice. Only models of that
    list are offered (the floor, rule 3).
  - On T3 Code, every entry of the list is offered (shipped: Fable, Gemini Neon, Astra, Opus,
    Sol). On Claude Code and Copilot, where `--offered` is refused, only the list's first model
    is offered (shipped: Fable), with its price, or no review (settlement 5).
- The review. On a model chosen, the Chief of Staff starts the `study-reviewer` (area 7) on that
  model, with `brief study-reviewer <CR folder>`.
  - The user's pick at this ask is the yes for that model and for this one review only (the
    floor, rule 3); it changes no configuration.
  - On T3 Code the pick is passed by `--offered` limited to it, with no new option:
    `brief study-reviewer <CR folder> --offered <provider>/<model>`, so that the `=== start`
    block's `model:` line names the chosen entry even when it is not the list's first
    (`playbook/choice.py`, `choose`). On the other hosts no `--offered` is given; the list's
    first is the model.
  - Its review is shown to the user with the findings. On "no review", nothing is started.
- Then, as `no-pr-accept.md` already says: the user's word is `order accept`; the Chief of Staff
  lists the findings (with the review when there was one) and files with `file`, one item each,
  those the user keeps, naming the CR and `04-study-report.md` (study-driver-Q4).
- `judge <cr>` on a study (`commands/judge*.py`, the `no_pr.findings_ready` branch) words the
  findings ready ask as today from the record only, and adds that the CR is a study and the path
  of its report. It prints no model, price or review offer.

### 7. The study reviewer: a review text of its own

- `skills/chantier/roles.yaml`: a role `study-reviewer`, kind `critic`, started by
  `chief-of-staff`, `writes: none`, unit `folder` (the CR's folder), card `study-reviewer.md`,
  reply `study-reviewer.md#Study reviewer`, first line
  `chantier study-reviewer for the Chief of Staff, in the project <root>.`, rows
  `[end-turn-background]`, commands `[help]`; tools on Claude Code
  `Bash, PowerShell, Read, Grep, Glob`, on Copilot `execute, read, search`.
- Two hand-written agent files with identical bodies, on the model of `retro-critic.md`:
  `agents/study-reviewer.md` and `com.github.copilot/agents/chantier-study-reviewer.agent.md`.
- `config/chantier.defaults.yml`: a `study-reviewer` entry on each host, the same list as the
  retro critic's, so the offer of area 6 is the retro critic's list as the settlements say
  (Claude Code `[claude-fable-5-2, claude-opus-5-5]`, effort `medium`; Copilot
  `[claude-fable-5.2, gemini-4-neon, gpt-6.2-astra, claude-opus-5.5, gpt-6.1-sol]`; T3 Code
  `[claude-fable-5-2, gemini-4-neon, gpt-6.2-astra, claude-opus-5-5, gpt-6.1-sol]`, effort
  `medium`). The file's header comment, "The two critics list Fable first", names the three.
- The card `skills/chantier/references/study-reviewer.md` says, and only this:
  - Goal: review one study's whole report, `04-study-report.md` in the CR's folder, against the
    question its `03-change-spec.md` asks.
  - It checks the method (does what was tried answer the question), the measures (are they read
    from real runs, are they enough, can they be repeated), the conclusion (does it follow from
    the measures) and each finding (is it backed by the report's evidence, is it a change worth
    filing). It may read the project's code and cards at the head, read-only.
  - Never: write, commit, push or post anything; rewrite the report; ask the user anything.
  - Reply: one paragraph each on the method, the measures and the conclusion, each opening with
    `sound`, `weak` or `wrong`; then one line per finding in the report's order,
    `<n>. keep|doubt|drop: <why>`; then one line of verdict. Nothing else.
- Its start on each host: a row `start-study-reviewer` in `references/hosts/*.json`, on the
  model of `start-retro-critic` (Claude Code `Agent` with `subagent_type:
  chantier:study-reviewer`; Copilot `task` with `agent_type: chantier-study-reviewer`, the list's
  first only; T3 Code `delegate_task` with `role: "review"`), the prompt being the output of
  `brief study-reviewer <CR folder>` above `=== start`, unchanged. The Chief of Staff's rows list
  it.
- `CONTRIBUTING.md` (the list of cards) names `study-reviewer.md`.

### 8. `AGENTS.md`: the user's pick inside a list

Two rules name the case of settlement 2:

- The `brief` paragraph, after "choosing from each list what `--offered <provider>/<model>` and
  `--provider` say the host offers (T3 Code only; the CLI queries no host)": "; the Chief of
  Staff passes `--offered` limited to one entry of the study reviewer's list when the user picked
  that entry at a study's review ask, the pick being the yes for that model and that review".
- The rule "No model outside the role's list without the user's yes to that model ...", after
  "or for a limit": "; or, for a study's review, the entry the user picked at the ask (on T3 Code
  only, by `--offered`)".

### 9. The eval kit

- `evals/kit/audit.py`: `DRIVERS` holds the study Driver. Its J3 check "writes no code itself"
  (near `role == "qa-driver"`) allows the study Driver's writes in its detached worktree and in
  its CR's folder, as it allows the QA Driver's in its folder. `READ_ONLY` holds the study
  reviewer if it holds the other critics.
- `evals/kit/quiz.py` (`DRIVERS`) and `evals/kit/copilot_models.py` (`ROLES`, the runbook's
  start order) hold `study-driver`, and `copilot_models.py` holds `study-reviewer` where it holds
  the critics.
- No new eval campaign; the frozen 5 CRs of `evals/kit/sandbox-crs/` stay as they are.

## Out of scope

- No change to the QA Driver, the CR Driver's flow for change and fix CRs, or the release CR.
- No new command or option, and no change to `order accept`'s or `close`'s mechanics (CR-590
  close-no-pr-cr's ground).
- No change to the retro critic's card or role.
- CRs already in a batch keep their kind; nothing converts an older CR to a study.
- A study's prototype kept as a file, an image or a PR: not done; only the report stays.
- The board's display of the kind (it shows what `facts` and the record give); only its excerpt
  reader skips the `kind:` line (area 1).
- No `hooks/` or `types/` change (so no `just mod`); no scenario step for a study, unless one is
  needed to cover a refusal that the in-process tests cannot reach.

## Evidence

Tests in `skills/chantier/scripts/cli/tests/`, in-process on a prepared state, few and
parametrized:

- `open` and `order add` of a CR whose `03-change-spec.md` holds `kind: study` record kind
  `study`; one without the line records `change`.
- `open --release`, `order release` and `order add --fix-for` naming a study are each refused
  with the line of area 2 (one parametrized case each).
- `take` of a study: `brief` writes the brief of `study-driver` with its card `study-driver.md`,
  no `writes:`, `Team:` or `Rewrites:` line, and its `worktree:` line is the detached one of
  area 5, with no branch and no `not created yet` (`test_driver_prompt.py`, `test_brief.py`).
- `round`, `ship`, `gate`, `push` and `handback ready` without `--no-pr` on a study are refused
  with the line of area 5. `handback ready --no-pr` is accepted with no worktree on disk and
  records none of `no verdict`, `no worktree at`, `own commits not counted`; the CR reads
  `findings ready` with no qualifier.
- A stack batch holding a study: the chain, `forming` and `next_merge` skip it in every state and
  `take stack` does not take it. A CR listed `after` it waits while the study is taken (it is an
  open dependency, and `forming` does not offer the CR), and no longer waits once the study is
  findings ready, then done (one parametrized case per state).
- `judge` on a findings ready study names the study and `04-study-report.md`, and no model.
- The board's excerpt of a spec whose first lines are a title and `kind: study` is the next
  paragraph.
- `roles.yaml` against the four new agent files and the shipped defaults (`just roles`,
  `test_roles_data.py`, `test_plugin_files.py`, `test_model_lists.py`), each reading the shipped
  files at the head under test. The brief's size figures (`test_brief_bytes.py`) and the context
  limits (`test_context_limits.py`) take the new roles.
- `help --for study-driver` lists the card's topics, each existing in `topics.json`, and not
  `qa-results`.
- On T3 Code, `brief study-reviewer <CR folder> --offered <provider>/<model>` naming an entry
  further down the list (Opus) prints `model:` with that entry in its `=== start` block; on
  Claude Code the same `--offered` is refused with the existing "for T3 Code only" line
  (`test_brief.py`, or the model-choice tests).
- `evals/kit` tests, if any cover `audit.py`'s J3 check, take the study Driver's lawful writes.
- `just check` passes on the three systems. The CR changes the CLI and the cards, so the
  pipeline's `just scenario (ubuntu-latest)` job is green at the PR's head, and the local
  `chantier gate <cr> scenario` runs before the PR is called ready to merge (`AGENTS.md`).

The study Driver's and the study reviewer's real run on a host (a study CR taken in a batch, the
report handed back, the review offer, the review and the filing) is not proved by these tests.
The first study CR the next batch holds proves it, and the Chief of Staff names it in that
batch's plan.

## Questions for the Chief of Staff

None: study-driver-Q7 and the second critic run's settlement answered the two questions left.
