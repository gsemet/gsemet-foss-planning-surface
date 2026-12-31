# The Foreman keeps the batch moving while a question waits

## Goal

A batch delivers as many CRs as it can, even while a question waits for the user or the Chief of Staff is blocked. The split between Foreman and Chief of Staff exists so that neither is stupidly blocked by the other. The Foreman's goal is to deliver everything asked of the batch as fast as possible.

What went wrong, as relayed in `intake/request.md` (Studio batch-16, night of 12-30 to 12-31, UTC):

- The Chief of Staff opened a question form at about 22:02. No message reached it until the answer at 09:01.
- A js-yaml advisory turned `static` red on every PR. CR-733, 750 and 752 were finished but could not go ready. The Foreman knew the cause and the fix but may not add a CR.
- CR-734, 739 and 740, chained behind CR-733, never started, although CR-733 was approved and verified at 21:27 with only its CI missing.
- CR-751 and CR-753 needed one more round. No Driver ran from 00:56 to 09:05, with 5 slots free.

After this change, on such a night:

1. a CR gets its 4th and 5th rounds at once, on the escalation model, with no question;
2. a small fix that blocks delivery is asked of the Chief of Staff and, when the Chief of Staff is blocked, decided and started by the Foreman;
3. a chained CR starts once the CR below is approved and verified, without waiting for its CI;
4. the Chief of Staff's questions no longer keep messages from reaching it.

## Where each decision comes from

| Decision | Source in `02-answers.md` |
| --- | --- |
| The Foreman decides alone what only unblocks work | the user, approved direction |
| For a trivial decision it asks the Chief of Staff first, and decides alone when it sees the Chief of Staff is blocked | the user, verbatim; ranks above the defaults |
| Rounds 4 and 5 at once, on the escalation model, no question, any defect; past the 5th the user's | the user, verbatim; replaces the "small identified defect" condition |
| The cap written as the batch's `max_rounds` + 2 | the Chief of Staff's default, to be confirmed |
| Shared red check: repair CR, bottom of the stack, started, said to the user | default, to be confirmed |
| Chained start without waiting for CI | default, to be confirmed |
| Questions in text during a batch | default, to be confirmed |
| The alert after 30 minutes with no Driver is out | default, to be confirmed |
| Merging, publishing, dropping and deleting stay the user's | default, to be confirmed; the request says the same |

## What changes

Paths: `CLI` is `skills/chantier/scripts/cli/src/chantier`, `REFS` is `skills/chantier/references`. Spellings of new options and messages are this specification's proposal; the behaviour is what counts.

### 1. Rounds: two more at once, on the escalation model

Today `round` refuses past `max_rounds` (3 by default), the Driver hands back `blocked rounds:`, and the CR waits for the user's `order rounds`. The answers record that on CR-705 rounds 4 and 5 did run their Coder on `claude-opus-5-6`, but each waited for the user's grant first.

Behaviour:

- A CR's limit is the batch's `settings.max_rounds` + 2, or the user's `order rounds` value when that is higher. With the default, 5. No order, ask or new Driver is needed for the two extra rounds: the same Driver goes on.
- The Coder of every round above `max_rounds` runs on the `escalation:` line of `brief coder`'s start block. This holds whatever the defect, and also for a CR that already holds an `escalated:` note.
- `round` says it. Example: `round 4 of 5 for CR-751`, then `escalate: this round's Coder starts on the escalation: line of its brief`. The Driver records the existing note, `escalated: round 4; coder on <model as printed>`.
- Past the limit `round` refuses as today (exit 5), the Driver hands back `blocked rounds:`, and only the user grants more.
- The budget is still checked first; a spent budget still stops the CR.
- A host or configuration with no `escalation:` line: the rounds still run, on the ordinary model, with the existing note `no escalation on this host`. An escalation list with no usable model stops the CR with the existing question; no other model is taken.
- A CR already `blocked rounds:` whose round count is below its limit (a hand-back made before this change) can be taken back at once, with the take note `escalate: rounds`. `next --epoch` names it among the cleared CRs.

The rounds exception goes away. It let the Chief of Staff grant the same two rounds, on the ordinary model, for a red the batch caused. Those rounds are now automatic, so it has nothing left to grant.

Files:

- `CLI/core/records.py` (`round_limit`), `CLI/rails.py` (`check_round` and its message), `CLI/commands/driver.py` (`round_`: the `escalate:` line).
- `CLI/status/takeable.py`: `ground` clears a `blocked rounds:` hand-back below the limit; `EXCEPTION` and `Track.exception` go.
- The callers of `round_limit` show the new limit with no other change: `status` rows, `facts.py`, `views.py`, `words.py`, the board's `round_limit` field, `orders_handover.py`. `status/ready_line.py` prints `settings.max_rounds` itself: its text must say what the batch now allows, for example `rounds 3 + 2 escalated`.
- `REFS/topics/rounds-exception.md`: removed, with its entry in `topics.json` and its name in the "Rare cases" of `chief-of-staff.md`.
- One statement of the rule in `REFS/concepts.md`, "Escalation": the first trigger becomes "a round above `max_rounds`, any failure", acted on by the CR's Driver, and "escalation never grants a round" goes. "Once per CR" is reworded: an earlier escalation does not take away rounds 4 and 5; after the 5th the CR goes up as a question.
- `REFS/topics/cr-path.md` (the `round` line), `escalation.md`, `orders.md`, `order-verbs.md`, `refusals-to-say-more.md` (row G), `ask-lines.md` and `trouble-worker.md`: remove or correct what contradicts it; do not restate the rule in each.
- `docs/protective-rules.md`, row D25: "The two rounds after `max_rounds` are automatic, on the escalation model; every later grant is the user's", with its new quoted home.

### 2. A small fix that blocks delivery: ask, then decide alone

What the Foreman may decide this way, and nothing more: adding and starting one **repair CR** for a small security update or a small fix that was found, when delivering the batch's CRs needs it. The main case is a check that is red on several PRs for a cause outside their code.

Steps:

1. The Foreman establishes the cause from the hand-backs, the forge's checks and `diagnosis.md`. It edits no code and no PR.
2. It files the request with `$CHANTIER file`: the failing check, the PRs it blocks, the cause with its evidence, the fix, and what proves it. It moves it to `3-ready` with `$CHANTIER triage`; there the request serves as the specification, as `order add` already allows. One cause, one repair CR.
3. It asks the Chief of Staff: `$CHANTIER asks "question batch repair <folder>: <check> red on <crs>: <cause>"`, and sends the printed line. It keeps filling slots meanwhile.
4. The Chief of Staff answers: a yes is `order add --note <folder> --repair`; a no is an order note, and the Foreman abides by it. An answer such as "I am asking the user" is an answer too.
5. The Chief of Staff is blocked when no answer came within the wait (question Q1). The Foreman then decides alone: `$CHANTIER order add --note <folder> --repair --asked A-<k> --epoch <n>`.
6. It starts the repair CR in the first free slot, before any queued CR.
7. It says so to the user through the Chief of Staff, by an ask in plain words: `started <cr>: repair of <check>, decided without an answer to A-<k>`. The Chief of Staff tells the user when it is reachable. The ask is not a request for approval.

In direct mode the Chief of Staff is the steering session: no ask to itself, it adds the repair CR and tells the user.

The CLI:

- `order add --repair` places the CR below every CR of the chain that has not ended, so that it starts on the default branch (`CLI/stacks.py::stack_start` takes the nearest CR below). A release in the chain keeps its own rules: where it refuses the place, the refusal and the way out it prints stand.
- With `--epoch` (the Foreman's own order, recorded with actor `foreman` and done at once, like `order merged`), it is refused unless `--asked` names a recorded ask of this batch at least as old as the wait. The refusal says how long is left, or gives the `asks` line to send. The order's event keeps the ask's id.
- `next --epoch` prints a due line when such an ask passes the wait with no order since: the command of step 5.
- Files: `CLI/declare/orders.py`, `CLI/commands/orders.py` (`_check_own`, which today allows only `order merged` and `order add --fix-for`), `CLI/commands/orders_apply.py` (`_add`), `CLI/joining.py`, `CLI/status/due.py`.

In a stack, once the repair CR has its PR and is handed back ready, the existing insertion path applies: `take stack --note "insert: <repair> below <lowest cr>"`. The stack driver turns the PRs above back to drafts, restacks and rebuilds. The PRs above then get their CI on the repaired base. The user merges the repair first.

Cards: `foreman.md` ("You own") gets the rule in one or two sentences and points to a new topic, `REFS/topics/repair-cr.md` (trigger: "the same check red on several PRs, or a small fix the batch needs"; roles: foreman, chief-of-staff). `chief-of-staff.md`, "Settles alone", gets one line for the yes or no to a repair ask. `ask-lines.md` and `order-verbs.md` get the two new lines. `foreman.md` must not grow overall: cut as much as is added.

### 3. A chained CR starts without waiting for the CI below

Today a CR that waits on another through `after` can be taken only when that one is `ready`, `merged` or `done` (`CLI/rails.py::_met`).

- The wait is also met when the CR below is `working` or `blocked`, has a PR, and at its recorded pushed head has the Inspector's approval and a `VERIFIED` verdict, run there or carried there. Its CI may be running, red or not read.
- Not met, as today: a CR parked, held, handed over, cancelled, or carrying the changes of a CR that left; a later `NOT VERIFIED`; a head pushed since the verdict with nothing carried to it; a new round started since.
- A release's own waits do not change.
- The Inspector's approval is recorded today only as a free-text note (`r<n> inspector approved at <head>`, or `move … inspector approved at <head>`; `cr-path.md`). The rule reads that note in its fixed form. A review followed by a clean restack counts through the carried verdict.
- `_met` receives CR entries only. The fact is computed once from the events and given to every reader (`take`, `status`, `next`, the idle slot alarm, `environments`), so all give the same answer.
- The chained CR starts on the branch of the CR below, which `stack_start` already does.
- A red CI below is handled by the restack as today: the CR below is repaired, the stack driver restacks, and a working CR above gets its `rebase:` note.
- `take`'s refusal says the new condition: `it starts once each is approved and verified at its pushed head, handed back ready, or merged`.

Files: `CLI/rails.py` (`_met`, `waits_for`, `_refuse_unmet`) and the callers of `waits_for`; `REFS/topics/chain.md` (the sentence on `take`), and `stack-grows.md` where it states the old rule.

### 4. The Chief of Staff asks in text while a batch runs

- While a batch it opened is running, the Chief of Staff asks its questions as text in its reply and ends its turn. It uses no question form (`AskUserQuestion`, `ask_question`), since a form keeps messages from reaching it.
- With no batch running, nothing changes. Griller and Researcher sessions are separate sessions and keep the form.
- One sentence in `chief-of-staff.md`, next to the first `$CHANTIER host ask-questions`; the "Asks first" item 6 (a model outside the list) follows it. The `ask-questions` row of the three host files (`REFS/hosts/claude-code.json`, `copilot.json`, `t3code.json`) gets the same limit for the `chief-of-staff` role.

## Out of scope

- The alert after 30 minutes with no Driver: `2-backlog/P3/night-watch-independent`.
- Any change to who merges, publishes, drops or deletes: these stay the user's, also for a repair CR.
- The Chief of Staff deciding in the user's place on an explicit command: `2-backlog/P2/autonomy-command`.
- The order of the Driver's steps (CI before the Verifier): see question Q5.
- The Foreman writing code, editing a PR or running git beyond what its card allows.
- Rounds past the limit, more budget and more slots: the user's.

## Evidence

The checks on cards and topics read the shipped files at the head under test. The behaviour tests go in the existing files (`test_rail_refusals.py`, `test_takeable_grounds.py`, `test_order_after.py`, `test_stack_base.py`, `test_ready_line.py`), parametrized, within the project's time limit for `just test`.

- **C1**: On a prepared batch with the default `max_rounds`, `round` accepts rounds 4 and 5 with no order recorded, prints the `escalate:` line for both and not for rounds 1 to 3, and refuses round 6 with exit 5, naming the user's `order rounds`.
- **C2**: `order rounds <cr> --note 6` lets round 6 run, with the `escalate:` line; an `order rounds` value below the limit does not lower it.
- **C3**: With the budget spent, round 4 is refused for the budget, and the round count does not change.
- **C4**: A CR handed back `blocked rounds:` at 3 of 5 with no order since is named by `next --epoch` as cleared, with `escalate: rounds`, and `take` accepts it; at 5 of 5 it is not.
- **C5**: A CR that already holds an `escalated:` note still gets rounds 4 and 5.
- **C6**: `order add --repair --epoch` is refused with no `--asked`, with an unknown ask and with an ask younger than the wait, each refusal giving its way out and writing nothing; with an ask older than the wait it adds the CR, and the event keeps actor `foreman` and the ask's id.
- **C7**: Past the wait with no order since the ask, `next --epoch` prints the due line with the command; after a Chief of Staff's yes or no it does not.
- **C8**: In a stack of three open CRs, the repair CR is placed first, its `take` gives the default branch as its base, and the order of the others is unchanged.
- **C9**: The other own orders stay refused: `order rounds`, `order drop` and a plain `order add` with `--epoch`.
- **C10**: A chained CR can be taken when the CR below is `working` or `blocked`, approved and `VERIFIED` at its recorded head, with no CI read; its base is that CR's branch. The same holds with a carried verdict.
- **C11**: It is refused when the approval note is missing, when the verdict is missing, is `NOT VERIFIED` or is at another head, after a new round, and when the CR below is parked, held, handed over or cancelled. `status`, `next` and `take` agree in each case.
- **C12**: A release that waits on the same CR is not met by the new rule.
- **C13**: The shipped `foreman.md`, `chief-of-staff.md`, `chain.md`, `concepts.md` and `repair-cr.md` hold the new rules. No shipped card, topic or `topics.json` entry names the rounds exception. `docs/protective-rules.md` row D25 quotes text that exists.
- **C14**: The words of `foreman.md` and `chief-of-staff.md` together do not exceed those at the base commit; the PR body gives both counts.
- **C15**: The scenario plays one night with no answer from the Chief of Staff: a CR passes from round 3 to round 4 without a stop, a repair CR is asked for, added past the wait and started, and a chained CR starts above a verified CR whose CI is red.
- **C16**: `just check` and the long gate `scenario` pass as `AGENTS.md` asks for a change to the CLI and the cards.

Matrix of the model of rounds above `max_rounds`. Each line shows `round`'s output and the `=== start` block of `brief coder`:

- **M1**: host `claude`, shipped escalation list: rounds 4 and 5 on its `escalation:` line.
- **M2**: host `copilot`, shipped escalation list: the same.
- **M3**: host `t3code`, shipped escalation list: the same, with the offered models passed by `--offered`.
- **M4**: a list set in a `chantier.yaml`: the first usable model of that list.
- **M5**: no `escalation:` line: the rounds run on the ordinary model, and the note says `no escalation on this host`.
- **M6**: a list with no usable model: the CR stops with the existing question; no Coder starts.
- **M7**: `max_rounds` set to 2: rounds 3 and 4 are escalated, round 5 is refused.

## Never stop for a minor decision

Added on the user's words of 2026-12-31 (02-answers.md): the user keeps the merge, and the steering sessions push every change request's PR as far as it can go without asking.

- The Chief of Staff's and the Foreman's cards state it as a rule of its own: a step that delivers the batch and can be undone is decided, recorded and told in the next report, never asked. No stop and no wait for it.
- Still asked, or left to the user: merging, publishing, dropping, deleting, and whatever the floor names.
- What stopped batch-38 on that day is covered, each case named in the cards: a ready PR waiting in draft for a free slot (the Foreman raises the slots by one for that step and puts them back); the Chantier Board down (the Chief of Staff restarts it as it listened before, and says so); an extra round (M7).
- **C-autonomy**: the two cards hold the rule and the three cases; no other text of the steering cards asks the user for one of them.

## Questions settled by the Chief of Staff, 2026-12-31

The user asked for this change request to join the batch at once and for only the decisions that matter to be brought to them. Each proposal below is taken as settled, as are the defaults marked "to be confirmed" above; the user is shown them and may overturn any.

- Q1: the Chief of Staff counts as blocked after 20 minutes with no answer to the ask, read or not.
- Q2: the Chief of Staff may say yes to a repair change request alone.
- Q3: the rounds exception is removed.
- Q4: "two more rounds" beyond `max_rounds`.
- Q5: the Verifier's place does not change.
- Q6: the chained start applies only to `after`.
- Q7: in a parallel or series batch the repair change request starts on the default branch, the user merges it, and the others rebase on it.
- Q8: "in text" covers the Chief of Staff while a batch runs; a Griller session keeps the form.
