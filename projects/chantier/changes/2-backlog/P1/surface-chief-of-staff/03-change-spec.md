# A Chief of Staff above the projects, a Site Manager in each

## Goal

The user runs several projects on one planning surface, and today talks to one Chief of Staff per
project. They want one entry point, a deputy, that knows where every project stands, brings them
only what matters and carries their orders to the right project.

That deputy takes the name **Chief of Staff**. Today's per-project role keeps its work and becomes
the **Site Manager**. The Foreman, the Drivers and the workers do not change.

## Decisions (the user's, or settled on the user's behalf in `02-answers.md`)

- **D1**: The Chief of Staff is a new, multi-project role: the user's deputy and entry point. It
  never grills and never launches a batch. It relays the user's orders to the project's Site Manager.
- **D2**: The Board brings the Chief of Staff the important events only: a block, a question
  waiting for the user, a merge to make, the end of a batch, a budget exceeded.
- **D3**: Today's per-project Chief of Staff is renamed Site Manager. Foreman, Drivers and workers
  are unchanged.
- **D4**: Merges, releases and the grill stay between the user and the Site Manager.
- **D5**: Site Managers may talk to each other. This exists: it is made official, not built.
- **D6**: No backward compatibility. The project's existing history keeps working.
- **D7**: The documentation and the SVG diagrams are updated. One SVG shows the multi-project
  follow-up: the Chief of Staff on top with the overall view, associated with the Board's
  "All projects" page; one Site Manager per project below, able to talk to the others.
- **D8**: Delivery is two CRs in a stack: the rename, then the new role with its watch.
- **D9**: The spec critic checks this specification.
- **D10**: The inbox request on T3 Code's captain mode (`intake/captain-mode-request.md`) is merged
  into this subject. Where it differs (a transition in which the old name still works, the name
  "project lead"), the decisions here stand. Captain mode itself
  (https://github.com/pingdotgg/t3code/pull/67294) is studied later: this work neither waits for it
  nor depends on it.
- **D11**: Destination: the next batch (`3-ready`).
- **D12**: The rename reaches `main` at the end of the batch: everything merges last, then every
  session starts again as Site Manager.
- **D13**: A go relayed by the Chief of Staff is enough. The user's order to launch a batch, given
  to the Chief of Staff and relayed to the Site Manager, launches it, with no second go in the Site
  Manager's session. Merges stay with the user.
- **D14**: With no Board running, the Chief of Staff starts it on the user's one yes, under the
  seatless watcher's rules: no seat, and the Board stops by itself.
- **D15**: An approval waiting for the user counts among the questions waiting for the user.
- **D16**: "Budget exceeded" covers the batch's budget and a release's own amount.
- **D17**: Session titles: `SM` for the Site Manager; `[<code>] 💬 All projects · CoS` for the Chief
  of Staff.
- **D18**: For messages between Site Managers, this work gives only the prefix and the rule that such
  a message is never the user's word. What is sent and where it is filed stays with the backlog item
  `forward-a-point-to-another-project-seat-`.
- **D19**: The Chief of Staff checks the strategic direction only when the user asks, against what
  the user says in that session and the projects' backlog priorities.

Paths below are relative to the chantier repository. `<cli>` stands for
`skills/chantier/scripts/cli/src/chantier`.

## Delivery

- The first CR holds "First CR: the rename" and the evidence listed under it. The second holds
  "Second CR: the Chief of Staff" and its evidence, and stands on the first.
- Both go on top of the batch's stack, after every other CR of that batch (D12).
- The first CR alone leaves chantier whole and usable: it depends on nothing in the second.

## First CR: the rename

chantier behaves as before, under the new name, and no role is called Chief of Staff. The name is
free before the second CR gives it a new meaning, so it never names two roles.

### Names

| Today | After |
| --- | --- |
| Chief of Staff (in words) | Site Manager |
| `chief-of-staff` (role id, `brief`, `help --for`) | `site-manager` |
| `/chantier:chief-of-staff [foreman, direct, factory, a batch mode]` | `/chantier:site-manager` with the same arguments |
| `[chief-of-staff→foreman]`, `[foreman→chief-of-staff]`, `[issue-griller→chief-of-staff]` | the same with `site-manager` |
| the hand-over's lines between two sessions of one project | the same lines, naming the Site Manager |
| `chantier <role> for the Chief of Staff, in the project <root>.` | `chantier <role> for the Site Manager, in the project <root>.` |
| `chantier Foreman n°<n> of batch <batch>, for the Chief of Staff <session>.` | the same with `Site Manager` |
| `[<code>] 💬 Project · CoS`, and with ` (Batch <nn>)` | `[<code>] 💬 Project · SM`, and with ` (Batch <nn>)` |

### Role data, cards and skills

- `skills/chantier/roles.yaml`: the role `chief-of-staff` becomes `site-manager`, with its card, its
  commands and every `started_by`, first line and description that names it. The `gone:` map gets no
  entry: it maps a removed role to its replacement, and the second CR uses the old id again.
- `skills/chantier/references/chief-of-staff.md` becomes `site-manager.md`. `routing.md`,
  `concepts.md`, `foreman.md`, `griller.md`, `griller-skill.md`, `issue-griller.md`, `init.md`,
  `status-layout.md` and `topics.json` take the new name. So do the topics, `titles.md` and
  `seat.md` included, those with the role in their file name (`refused-push-chief*`,
  `refused-rebase-chief`, `release-chief*`, `stack-changes-chief`) and every pointer to them.
- The host rows `references/hosts/{claude-code,t3code,copilot}.json`: the `roles` lists, the texts
  and the `message-chief` capability. No row's mark changes: a rename proves nothing new.
- `skills/chief-of-staff/` becomes `skills/site-manager/`. The router `skills/chantier/SKILL.md`
  offers the Site Manager, and the other skills that name the role follow. So do the skill lists:
  `scripts/install_t3code_skills.py`, `scripts/version.py`, `.github/plugin/plugin.json`,
  `.claude-plugin/plugin.json`, `docs/hosts.md`.
- `agents/*.md` and `com.github.copilot/agents/*.agent.md` that name the role change together;
  their bodies stay identical.
- `hooks/register.tsx` (`ROLE_SKILLS`, `WHO`) and its test.

### The CLI, the Board and the clients

- Every message, help text, advice and `next:` line the CLI prints, and the code that recognises
  the role by its id or by its prompt line, including `commands/brief*.py`, `plugin_files.py`,
  `skill_roles.py`, `commands/session_title.py`, `commands/seat.py`, `commands/judge.py`,
  `commands/msg.py`, `status/`, `forge/`, `plansync/`, `declare/` and `commands/cost/` under `<cli>`.
- The web client in English and French (`<cli>/clients/web/js/i18n/`, the help topic
  `chief_of_staff` and the anchor of `docs/use-cases.md` it opens), its `DESIGN.md`, and the terminal
  client (`<cli>/clients/tui/`).
- The French label is "Site Manager", kept in English like the other role names.

### History

- Nothing already recorded is rewritten: batch records, events, cost receipts, closed CRs, release
  notes (`docs/release-notes/`), eval results (`evals/results/`) and dated proofs (`docs/proofs/`).
- Stored values that carry the old name keep being read, and are shown as the Site Manager: the
  event field `actor: "chief-of-staff"`, the cost row type `chief-of-staff`, the event kind `chief`,
  the receipt share `chief`, and `chief_transcript` / `chief_transcripts` in `batch.json`.
- New events and cost rows are written with `site-manager`. The internal keys `chief`,
  `chief_transcript` and `chief_transcripts` may stay as they are: they are data names no user reads.
- The cost and audit tools (`<cli>/commands/cost/`, `<cli>/costs/`, `evals/kit/audit.py`,
  `evals/kit/behaviour.py`) read transcripts of past sessions, so they recognise both the old and
  the new prompt line and skill name.
- The old skill name `chantier:chief-of-staff` comes back with the second CR for another role. It is
  read as the Site Manager only in a transcript a batch's record names as its own steering
  session's. The new Chief of Staff never appears there, since it writes nothing into a batch.
- A batch opened under the old name and still open at the switch is history too: a session started
  under the new name takes the seat, steers it and closes it.
- This reading of old data is not an alias. The old command arguments, `brief chief-of-staff` with
  its old meaning and the old message prefixes are not accepted (D6).

### Rules, docs, tests and evals

- `AGENTS.md` and `CONSTITUTION.md`: the name only; no rule changes in this CR.
- `README.md`, `CONTRIBUTING.md`, `docs/*.md`, `docs/demo/`, and every SVG in `docs/` that shows the
  role, with its paired `-texts.md` where there is one. Screenshots that show the old name are taken
  again under `.agents/guidelines/screenshots.guidelines.md`; no image shows the username or the
  home folder.
- The CLI's tests, `scenario/run_scenario.py`, `evals/quiz/chief-of-staff/` (becomes
  `evals/quiz/site-manager/`), `evals/kit/` and the runbooks. The frozen CRs of
  `evals/kit/sandbox-crs/` keep their content, so that cost runs stay comparable.

### The switch

- A session started before the merge still holds the old name in its context, and chantier runs live
  from the main checkout. So the two CRs merge last in the batch, then every session of every
  project of the surface starts again: `/chantier:site-manager` for each project, and a new Foreman
  for a batch that is still running.
- The release notes say this, and that T3 Code users expose the skills again
  (`scripts/install_t3code_skills.py`).
- The planning surface's own `AGENTS.md` names the Chief of Staff once, for a sync `conflict`. It is
  in another repository: no PR of this work changes it. The Site Manager proposes that one-word
  change to the user at the switch.

## Second CR: the Chief of Staff

### What it does

- It answers "where does everything stand?" for all the projects of the surface, from the data
  behind the Board's "All projects" page, and links to that page.
- It tells the user each important event (D2), with the project, the CR or batch, and the link to
  act on.
- When the user asks, it checks the strategic direction (D19): it compares the projects' work with
  what the user says in that session and with the projects' backlog priorities, and says what
  drifts. It never does so on its own. It advises; the user decides.
- It carries an order of the user to the Site Manager of the project concerned, quoting the user's
  words, and reports the Site Manager's answer.

### What it does not do

- It does not grill, write a specification, open, launch or steer a batch, merge, release, or answer
  a question in the user's place. A launch order it relays; for a merge, a release or a grill it
  sends the user to the project's Site Manager.
- It starts no Foreman, Driver or worker, and sends them no message: it talks to Site Managers only.
- It takes no project's seat and writes into no project's planning folder or repository.
- It does not carry one project's rules into another. A project's rules are applied by its own Site
  Manager.

The Site Managers stay ordinary, visible sessions the user can open directly. With no Chief of
Staff, a Site Manager works exactly as after the first CR: nothing requires the new role.

### Role data, card and skill

- `roles.yaml`: a new `chief-of-staff` role, kind steering, started by the user only, with only the
  commands it needs (its brief, the read of the surface, its watch, `help`, `host`). It appears in no
  `started_by` list.
- A new card `skills/chantier/references/chief-of-staff.md` and a new `skills/chief-of-staff/`
  (`/chantier:chief-of-staff`, no argument), added to the skill lists named in the first CR. The
  router offers both roles, one line each on which to choose.
- `brief chief-of-staff` runs for the surface, not for one project. With no planning surface it
  stops with one line that names `/chantier:site-manager` as the role for a single project.
- The card is short. The role lives long and reads every project, so its main risk is a growing
  context: it reads the overall view on demand, and a project's files only for a question of the user.
- `topics/titles.md` and `<cli>/commands/session_title.py` give the title
  `[<code>] 💬 All projects · CoS` (D17), never with a batch.
- `hooks/register.tsx`: the reload after a compaction names the right brief for each of the two roles.

### The events

Every watcher today follows one project. The new role gets a watch of the whole surface; the form of
the command is the implementer's.

| Event | Source |
| --- | --- |
| Block | the Board's `needs_you`, kind `blocked` |
| Question waiting for the user | `needs_you`, kinds `question` and `approval` (D15) |
| Merge to make | `needs_you`, kind `merge` |
| End of a batch | new: every CR of the batch has ended and the batch is paused or closed |
| Budget exceeded | new: `over_budget` (`<cli>/rails.py`) turns true for a batch, or `over_amount` (`<cli>/core/releases.py`) names a release whose own amount is spent (D16) |

- It reads what the Board already serves for "All projects" (`<cli>/board/needs.py`, `state.py`,
  `overview.py`), with the two missing events added on the Board's side. It adds no forge read of its
  own, no git write and no journal. The spend is the one the batch's record holds: the watch
  refreshes no cost.
- At its start it tells the events open now. After that each occurrence is told once, by a stable
  key; an event that clears and comes back is a new occurrence. A budget raised, then exceeded
  again, is one too.
- No other event wakes the role: no progress line, mini status or heartbeat.
- It holds no seat, and stops no other session's watcher or Board.
- Events reach the Chief of Staff from the Board, not by messages from the Site Managers, whose
  cards gain no reporting duty.
- The Board's Notifications page, its count and its browser notifications are drawn from `needs_you`.
  They keep their present four kinds: the two new events stay out of them, since the user did not
  ask for a change there.

### With no Board running

- The Chief of Staff asks the user once per session to start the Board (D14). The question says what
  the isolated Griller's offer says (`topics/griller-offline.md`): it runs in the background and
  publishes the surface through the user's own git.
- On the yes, its watch starts the Board as the seatless watcher does (`<cli>/forge/watch_seatless.py`,
  `board --stop-idle --seatless`). It takes no seat, the Board stops by itself 30 minutes after its
  last client, and a Site Manager's watcher that holds a seat takes the server over; the watch then
  links to the new one.
- On a no, the Chief of Staff says that no event will reach it, and answers from the recorded files
  when asked.

### Messages

- `routing.md` gets `[chief-of-staff→site-manager]` for an order or a question,
  `[site-manager→chief-of-staff]` for the answer to it, and `[site-manager→site-manager]` between two
  projects (D5). The hand-over inside one project has the same two ends, so its line says that it is
  a hand-over.
- A Site Manager's message to another is never the user's word (D18). Nothing more is specified here.
- The Site Manager's card says what a relayed order is worth:
  - an order to launch a batch, relayed by the Chief of Staff with the user's words quoted, is the
    user's go: the Site Manager opens and runs the batch and asks for no second go (D13). It still
    asks the user for what the order leaves open and only the user settles, as it does today;
  - a merge, a release and a grill answer are never accepted by relay (D4);
  - the other yeses are question Q1.
- `concepts.md` or the floor's rule "Only the user starts work" gains the words needed so that a
  relayed, quoted order does not read as a breach of it. The rule itself stays: the Chief of Staff
  never starts work on its own idea.
- The Chief of Staff finds a project's Site Manager by that project's seat, never by a hard-coded
  name. When the project has no live Site Manager, or the host cannot send the message, it says so
  and gives the user the text to paste. It starts no session in its place.

### Host rows

The new role is added to the rows it needs in each host file: `set-own-title`, `list-sessions`,
`message-session`, `run-watcher`, `ask-questions`, `message-limit`, and the compaction and reload
rows. What the repository records today, and no more, is taken as known:

- a message from a session of one project to a session of another is recorded as proved on no host.
  T3 Code's `message-session` row is marked proved without saying which case it covers, and its
  `list-sessions` row speaks of the threads of one project. Claude Code's and Copilot's
  `message-session` rows are "untested". The user says that sessions of two projects already talk;
  the evidence below records it;
- a host may present a session's message as not being the user's consent. Whether a relayed go is
  followed is therefore proved per host, not assumed. Where a host refuses it, the Site Manager
  reports the refusal and asks the user, with no workaround;
- Claude Desktop's limit of 10 messages between sessions since someone last typed is "untested", and
  applies to the relay as to the hand-over.

A row not proved for the new role on a host is marked "untested" until a run proves it.

### Rules, docs and the new diagram

- `CONSTITUTION.md`, "The watchers": what the surface watch reads, when it wakes and ends, that it
  holds no seat and when it starts a Board. It says that the watch is built on the user's answers
  (D2, D14), with no measured cost, since `AGENTS.md` asks that a new tool come from a measure. If
  the watch writes a lock file, that also goes in "No setup, the files written and the network".
- `AGENTS.md`, only where its list of roles or of CLI exceptions becomes untrue.
- A new `docs/multi-project.svg` with `docs/multi-project-texts.md`, showing D7. It is displayed in
  `README.md` and `docs/planning-modes.md`.
- `docs/use-cases.md` (following several projects), `docs/protective-rules.md` (what the Chief of
  Staff never does), `docs/chantier-web.md`, `docs/hosts.md` and `docs/agents-and-models.md`.
- A small quiz set `evals/quiz/chief-of-staff/` on its refusals and its relay, and cases in
  `evals/quiz/site-manager/` on what a relayed order is worth.

## Out of scope

- T3 Code's captain mode, and any dependency on it.
- An alias or a transition period for the old name.
- Any change to what the Foreman, the Drivers and the workers do.
- Rewriting past records, release notes or eval results.
- A new Board page ("All projects" is the overall view), and any change to the Notifications page.
- What Site Managers send each other and where it is filed: the backlog item
  `forward-a-point-to-another-project-seat-`.
- A channel of its own between sessions: the hosts' messages are used as today.
- Counting the Chief of Staff's own spend in a batch's or a project's cost.

## Evidence

Tests stay few, parametrized and within the time limit of `AGENTS.md`. Each check of a shipped file
reads that file at the head under test.

First CR:

- **C1**: A search of the tracked files at this CR's head for `chief-of-staff`, `Chief of Staff` and
  `CoS` finds only the history and the old-data readers named in "History". The PR lists the
  remaining files, each with its reason.
- **C2**: `brief site-manager` prints the Site Manager's brief, and each agent it starts gets a first
  line that says `for the Site Manager`. At this CR's head `brief chief-of-staff` is refused as an
  unknown role.
- **C3**: A record holding the old stored values (`actor`, cost row type, `chief` event and share,
  `chief_transcripts`) is read by `status`, `cost`, the Board and the terminal client without error,
  and shows "Site Manager". The record is a prepared text, since the repository ships none. It is
  paired with **C4**.
- **C4**: On the real surface, read-only, the Board's History, Costs and Dashboard pages of the
  chantier project give the same batches, counts and amounts before and after the rename, and
  `git status` of the surface shows no change caused by the reading.
- **C5**: New events and cost rows carry `site-manager`.
- **C6**: `evals/kit/audit.py` and `evals/kit/behaviour.py` give the same figures before and after on
  one saved run made under the old name.
- **C7**: `just roles` passes: the agent bodies are identical on both hosts and match `roles.yaml`.
- **C9**: Before and after pictures of the changed Board pages and of each changed SVG are in the PR,
  and none shows the username or the home folder.
- **C23**: A batch opened under the old name, its record holding the old values, is taken over by a
  session of the new name and closed, with its cost priced. It is a prepared record, for the same
  reason as C3.
- **C24**: The printed titles are `[<code>] 💬 Project · SM` and, for a direct batch,
  `[<code>] 💬 Project · SM (Batch <nn>)`.

Second CR:

- **C10**: On a prepared surface of two projects, the surface watch tells each important event once,
  with its project, its CR or batch and its link. One case per source: blocked, question, approval,
  merge, end of a batch, batch budget, release amount.
- **C11**: On the same surface, a progress change, a heartbeat, a merged CR that does not end the
  batch and an event already told print nothing and wake nothing.
- **C12**: While the surface watch starts, runs and ends, it changes no `seat.json`, batch record or
  planning file, and a project's own watcher keeps running and telling its lines.
- **C13**: `brief chief-of-staff` prints the new card on a surface, with the title
  `[<code>] 💬 All projects · CoS`. In a project with no surface it stops with the line that names
  `/chantier:site-manager`.
- **C14**: The new role's commands in the shipped `roles.yaml` hold none that opens, orders, closes,
  notes or files, and no role's `started_by` names it.
- **C15**: Quiz: asked to merge, release or grill, the Chief of Staff refuses and names the project's
  Site Manager; asked to launch a batch, it relays the order with the user's words and opens nothing;
  not asked, it gives no opinion on the direction. Given a relayed launch order, the Site Manager
  launches with no second go; given a relayed merge agreement, it asks the user.
- **C16**: With no Chief of Staff session, `just scenario` passes with the Site Manager alone.
- **C17**: Host, claude-code: the new role's title, its watch waking the session, a message to a Site
  Manager of another project with its answer, and a relayed go that is followed, each run for real or
  marked "untested" in its row.
- **C18**: Host, t3code: the same four, run for real, since the user works on this host.
- **C19**: Host, copilot: the same four, each run for real or marked "untested" or "not known".
- **C20**: `docs/multi-project.svg` shows the Chief of Staff, the "All projects" page, at least two
  Site Managers and the link between them. Its texts file matches, and both pages display it.
- **C25**: With no Board running, the watch starts one only when the user said yes, marked
  `seatless`, and takes no seat. A seat holder's watcher takes that Board over, and the surface watch
  links to the new one and tells nothing twice.
- **C26**: With an end of batch and a budget exceeded open on the prepared surface, the Notifications
  page and its count show the same entries as before this CR.
- **C27**: Two Site Managers of two projects exchange one line with the official prefix on t3code,
  run for real; the other hosts' rows say what was proved.

Both CRs:

- **C8**: `just mod` passes in each CR that changes `hooks/`.
- **C21**: The PR's `just check` and `just eval-dry-run` jobs pass on Linux and Windows, and
  `just scenario (ubuntu-latest)` is green at the PR's head. `chantier gate <cr> scenario` passes
  locally on Windows at the head of the CR on top of the stack, as `AGENTS.md` asks.
- **C22**: The size of each brief is measured before and after
  (`skills/chantier/scripts/cli/tests/test_brief_bytes.py`). The rename raises no figure. The second
  CR adds to the Site Manager's brief only the lines on relayed orders and on messages between Site
  Managers, and its PR gives both sizes and the new role's.

## Questions for the Chief of Staff

- **Q1**: Which other yeses may be relayed? The answers settle the launch (accepted) and the merge,
  the release and the grill (never). They do not name the rest: raising a budget, taking a live
  seat, a model outside the role's list, deleting a branch or a folder. Recommended: these stay asked
  in the Site Manager's own session, and ordinary orders that can be undone (pause, hold, priority)
  are accepted by relay.
- **Q2**: When does the Chief of Staff's watch end? The seatless watcher ends after 2 h with nothing
  to tell and starts again at the user's next message. Applied as it is, a block that comes after 2
  quiet hours would reach nobody through the Chief of Staff. Recommended: no idle end while a batch
  of the surface runs or is paused with an open PR, as for the Site Manager's own watcher, and the
  2 h end otherwise.
