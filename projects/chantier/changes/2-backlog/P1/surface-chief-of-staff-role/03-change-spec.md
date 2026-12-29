# A multi-project Chief of Staff with its surface watch

## Goal

The user runs several projects on one planning surface and today talks to one steering session per
project. They want one entry point, a deputy, that knows where every project stands, brings them
only what matters and carries their orders to the right project.

This CR adds that deputy: a new role named **Chief of Staff**, for the whole surface, with a watch
that wakes it on the important events only.

## Where it stands

- This is the second of two CRs in a stack. The first, `surface-chief-of-staff`, renames today's
  per-project Chief of Staff into **Site Manager** (`site-manager`) and leaves the name "Chief of
  Staff" and the id `chief-of-staff` free. This CR gives them their new meaning.
- This specification is written for the code after the first CR: "the Site Manager" is the role that
  opens and runs a project's batches, its card is `skills/chantier/references/site-manager.md`.
- Paths are relative to the chantier repository. `<cli>` stands for
  `skills/chantier/scripts/cli/src/chantier`.

## Decisions (the user's, or settled on the user's behalf in the answers)

The numbers are those of the first CR's specification, where these decisions were first listed; D20
and D21 are new. The decisions on the rename alone are left to the first CR.

- **D1**: The Chief of Staff is a multi-project role, the user's deputy and entry point. It never
  grills and never launches a batch: it relays the user's orders to the project's Site Manager.
- **D2**: The Board brings it the important events only: a block, a question waiting for the user, a
  merge to make, the end of a batch, a budget exceeded.
- **D3**: The Site Manager keeps the work of today's per-project role. The Foreman, the Drivers and
  the workers are unchanged.
- **D4**: Merges, releases and the grill stay between the user and the Site Manager.
- **D5**: Site Managers may talk to each other. This exists: it is made official, not built.
- **D6**: No backward compatibility. The project's existing history keeps working.
- **D7**: The documentation and its SVG diagrams are updated. One SVG shows the multi-project
  follow-up: the Chief of Staff on top with the overall view, associated with the Board's "All
  projects" page; one Site Manager per project below, able to talk to the others.
- **D8**: Delivery is two CRs in a stack: the rename, then this one.
- **D9**: The spec critic checks the specification.
- **D10**: T3 Code's captain mode (https://github.com/pingdotgg/t3code/pull/67294) is studied later.
  This CR neither waits for it nor depends on it.
- **D11**: Destination: the next batch (`3-ready`).
- **D12**: Everything merges at the end of the batch, then every session starts again.
- **D13**: A go relayed by the Chief of Staff is enough. The user's order to launch a batch, given to
  the Chief of Staff and relayed, launches it, with no second go in the Site Manager's session.
- **D14**: With no Board running, the Chief of Staff starts it on the user's one yes, under the
  seatless watcher's rules: no seat, and the Board stops by itself.
- **D15**: An approval waiting for the user counts among the questions waiting for the user.
- **D16**: "Budget exceeded" covers the batch's budget and a release's own amount.
- **D17**: Session titles: `[<code>] 💬 All projects · CoS` for the Chief of Staff, `SM` for the Site
  Manager (first CR).
- **D18**: For messages between Site Managers, this CR gives only the prefix and the rule that such a
  message is never the user's word. What is sent and where it is filed stays with the backlog item
  `forward-a-point-to-another-project-seat-`.
- **D19**: The Chief of Staff checks the strategic direction only when the user asks, against what
  the user says in that session and the projects' backlog priorities.
- **D20**: Every agreement of the user that the Chief of Staff relays counts, merges excepted: the
  batch go, a raised budget, taking a live seat, a model outside the role's list, deleting a branch
  or a folder. Publishing a release was not named in the question: it keeps today's rule, the user's
  own words for it.
- **D21**: The Chief of Staff's watch has no idle end while a batch of the surface runs, or is paused
  with an open PR.

## The role

### What it does

- It answers "where does everything stand?" for all the projects of the surface, from the data
  behind the Board's "All projects" page, and links to that page.
- It tells the user each important event (D2), with the project, the CR or batch, and the link to
  act on.
- When the user asks, it checks the strategic direction (D19): it compares the projects' work with
  what the user says in that session and with the backlog priorities, and says what drifts. It never
  does so on its own. It advises; the user decides.
- It carries an order or an agreement of the user to the Site Manager of the project concerned,
  quoting the user's words, and reports the Site Manager's answer.

### What it does not do

- It does not grill, write a specification, open, launch or steer a batch, merge, release, or answer
  a question in the user's place. For a merge, a release or a grill it sends the user to the
  project's Site Manager.
- It starts no Foreman, Driver or worker, and sends them no message: it talks to Site Managers only.
- It takes no project's seat, and writes into no project's planning folder or repository.
- It relays only what the user said in its session. It never infers an agreement, and never starts
  work on its own idea.
- It does not carry one project's rules into another. A project's rules are applied by its own Site
  Manager.

The Site Managers stay ordinary, visible sessions the user can open directly. With no Chief of
Staff, a Site Manager works exactly as after the first CR: nothing requires the new role.

### Role data, card and skill

- `skills/chantier/roles.yaml`: a new `chief-of-staff` role, kind steering, started by the user only,
  that writes nothing. Its commands are only those it needs: its brief, the read of the surface, its
  watch, the read of a project's seat, `help`, `host`. It appears in no `started_by` list.
- A new card `skills/chantier/references/chief-of-staff.md`, and a new skill `skills/chief-of-staff/`
  (`/chantier:chief-of-staff`, no argument but `reload`). The skill joins the lists the first CR
  changes: `scripts/install_t3code_skills.py`, `scripts/version.py`, `.github/plugin/plugin.json`,
  `.claude-plugin/plugin.json`, `docs/hosts.md`.
- The skill runs the launcher with `--print` only, as a Griller's does, and with no `--project`.
- The router `skills/chantier/SKILL.md` offers both roles, one line each on which to choose. With a
  live Site Manager in the seat it behaves as the first CR leaves it.
- `brief chief-of-staff` runs for the surface, not for one project. Today a command run at the root
  of a surface with several projects and no `--project` is refused (`SurfaceChoice` in
  `<cli>/core/repo.py`): the new role's own commands work there, the other commands keep the refusal.
  With no planning surface the brief stops with one line that names `/chantier:site-manager` as the
  role for a single project.
- The card is short. The role lives long and reads every project, so its main risk is a growing
  context: it reads the overall view on demand, and a project's files only for a question of the user.
- `skills/chantier/references/topics/titles.md` and `<cli>/commands/session_title.py` give the title
  `[<code>] 💬 All projects · CoS` (D17), never with a batch.
- `hooks/register.tsx` (`ROLE_SKILLS`, `WHO`) and its test: the reload after a compaction names the
  right brief for each of the two roles.
- The first CR's cost and audit tools read the old skill name `chantier:chief-of-staff` in a past
  transcript as the Site Manager. That holds only for a transcript a batch's record names as its own
  steering session's; a session of the new role is never taken for one.

## The surface watch

Every watcher today follows one project. The new role gets a watch of the whole surface; the form of
the command is the implementer's.

### The events

| Event | Source |
| --- | --- |
| Block | the Board's `needs_you`, kind `blocked` |
| Question waiting for the user | `needs_you`, kinds `question` and `approval` (D15) |
| Merge to make | `needs_you`, kind `merge` |
| End of a batch | new: the batch holds at least one CR, every CR has ended, and the batch is paused or closed |
| Budget exceeded | new: `over_budget` (`<cli>/rails.py`) turns true for a batch, or `over_amount` (`<cli>/core/releases.py`) names a release whose own amount is spent (D16) |

- It reads what the Board already serves for "All projects" (`board.get` and the `board` topic, built
  in `<cli>/board/needs.py`, `state.py`, `overview.py` and `reads.py`), with the two missing events
  added on the Board's side. It adds no forge read of its own, no git write and no journal line. The
  spend is the one the batch's record holds: the watch refreshes no cost.
- An empty batch, as a factory batch is when it opens, has no end to tell.
- `close` removes the open batch's files. A batch closed between two reads is still told, and a batch
  told at its pause is not told again at its close.
- The Board's Notifications page, its count and its browser notifications are drawn from `needs_you`.
  They keep their present four kinds: the two new events travel in a field of their own, since the
  user did not ask for a change there. `docs/server-api.md` describes that field.

### When it tells

- At a session's first start it tells the events open now. A batch closed before that start is not
  one of them. After that each occurrence is told once, by a stable key.
- An event that clears and comes back is a new occurrence. So is a budget raised, then exceeded again,
  and the end of a batch that took new CRs after a first end.
- A watch started again by the command it printed does not repeat an event already told, even one
  still open. Without this, a host where the watch ends at each block and is started again would
  loop on the same open event. What carries the memory is the implementer's choice.
- No other event wakes the role: no progress line, mini status, heartbeat or planning sync line. The
  watch's own lines (its start, a Board taken over, its end) are not events.
- It gathers and spaces its tellings as the other watchers do (`events.wake_every` in
  `config/chantier.defaults.yml`).
- Events reach the Chief of Staff from the Board, not by messages from the Site Managers, whose
  cards gain no reporting duty.

### When it ends

- It has no idle end while a batch of any project of the surface runs, or is paused with an open PR
  (D21). Otherwise it keeps the seatless watcher's idle end: 2 h with nothing to tell, then started
  again at the user's next message.
- It ends with a line, as the seatless watcher does, when it can no longer link to a Board. The Chief
  of Staff then says so in one line.
- It holds no seat, and stops no other session's watcher or Board. No reader takes it for a Site
  Manager's or a Foreman's watcher, `status`' `watch: not running` line included.

### With no Board running

- The Chief of Staff asks the user once per session to start the Board (D14). The question says what
  the isolated Griller's offer says (`topics/griller-offline.md`): it runs in the background and
  publishes the surface through the user's own git.
- On the yes, its watch starts the Board as the seatless watcher does (`<cli>/forge/watch_seatless.py`,
  `board --stop-idle --seatless`). It takes no seat, and the Board stops by itself 30 minutes after
  its last client. A Site Manager's watcher that holds a seat takes the server over; the surface
  watch then links to the new one. The rule that no other build serves a surface a chantier dev
  session holds (`other_dev_build`) applies as it is.
- On a no, the Chief of Staff says that no event will reach it, and answers from the recorded files
  when asked.

## Messages and relayed agreements

- `skills/chantier/references/routing.md` gets `[chief-of-staff→site-manager]` for an order, an
  agreement or a question, `[site-manager→chief-of-staff]` for the answer to it, and
  `[site-manager→site-manager]` between two projects (D5). The hand-over inside one project has the
  same two ends, so its line says that it is a hand-over.
- A Site Manager's message to another is never the user's word (D18), even when it quotes the user.
  Nothing more is specified here.

What a relayed message is worth, said in the Site Manager's card:

| Relayed by the Chief of Staff, with the user's words quoted | Worth |
| --- | --- |
| An order to launch a batch | The user's go: the Site Manager opens and runs the batch and asks for no second go (D13) |
| A raised budget (the batch's, or a release's own amount), taking a live seat, a model outside the role's list, deleting a branch or a folder, and any other agreement not named below | The user's yes, recorded with the quoted words as one given in the session (D20) |
| A merge, a standing grant to merge included | Never accepted: the Site Manager asks the user (D4, D20) |
| Publishing or abandoning a release, and the release's other irreversible steps | Today's rule: the user's own words, said to the Site Manager (D4, D20) |
| An answer to a grill question | Never accepted: the grill is between the user and the Site Manager (D4) |

- A relayed agreement covers only what the quoted words name. For a model, they name the role and the
  model, as today's rule asks. The Site Manager still asks the user for what the words leave open and
  only the user settles. It asks in its own session, or through the Chief of Staff for what can be
  relayed.
- A relayed agreement lifts no other check: a preflight refusal, the project's rules and the host's
  own refusals hold as for a yes given directly.
- Texts that would contradict this gain the words needed: the Site Manager's card where it says to
  ask "directly" or refuses an "indirect" yes, `topics/seat.md` on taking a live seat, and
  `concepts.md` on a model outside the list. `floor.md` rules 3, 7 and 10 speak of the user's yes or
  start. The rules stay; `concepts.md`, or the floor itself, says that a relayed, quoted agreement is
  the user's.
- The Chief of Staff finds a project's Site Manager by that project's seat, never by a hard-coded
  name. When the project has no live Site Manager, or the host cannot send the message, it says so
  and gives the user the text to paste. It starts no session in its place.

## Host rows

The new role is added to the rows it needs in
`skills/chantier/references/hosts/{claude-code,t3code,copilot}.json`: `set-own-title`,
`list-sessions`, `message-session`, `run-watcher`, `ask-questions`, `message-limit`, `compact` and
`reload-after-compact`. What the repository records today, and no more, is taken as known:

- A message from a session of one project to a session of another, and the listing of the other
  project's sessions, are proved by no host row. T3 Code's `message-session` row is marked proved
  without saying which case it covers, and its `list-sessions` row speaks of "each project thread".
  Claude Code's and Copilot's rows are "untested". The user says that sessions of two projects
  already talk; the evidence below records it.
- A host may present a session's message as not being the user's consent. Whether a relayed agreement
  is followed is therefore proved per host, not assumed. Where a host refuses it, the Site Manager
  reports the refusal and asks the user, with no workaround.
- Claude Desktop's limit of 10 messages between sessions since someone last typed is "untested", and
  applies to the relay as to the hand-over.
- `run-watcher` today says to arm the watcher again while "a batch" runs or is paused, and on T3 Code
  to keep a 30-minute scheduled task that prints a mini status. For the new role the first reads "a
  batch of the surface", under D21, and the second does not apply: it has no heartbeat and no mini
  status. A turn started only by the tool's own time limit (30 minutes with `Monitor`) arms the watch
  again and tells the user nothing.

A row not proved for the new role on a host says "untested" for it until a run proves it. A row's
mark for the other roles does not change.

## Rules, docs and the new diagram

- `CONSTITUTION.md`, "The watchers": what the surface watch reads, when it wakes and ends, that it
  holds no seat and when it starts a Board. It says that the watch is built on the user's answers of
  2026-12-27 and 2026-12-28, with no measured cost, since `AGENTS.md` asks that a new tool come from
  a measure. A lock or any other file the watch writes also goes in "No setup, the files written and
  the network".
- `AGENTS.md`, only where its list of roles or of CLI exceptions becomes untrue.
- A new `docs/multi-project.svg` with `docs/multi-project-texts.md`, showing D7. It is displayed in
  `README.md` and `docs/planning-modes.md`.
- `docs/planning-modes.md`: its table "What runs where" gains the role, and "Two sessions on one
  surface" no longer says that there is no message between sessions.
- `docs/use-cases.md` (following several projects), `docs/protective-rules.md` (what the Chief of
  Staff never does, and what a relayed agreement is worth), `docs/chantier-web.md`,
  `docs/server-api.md`, `docs/hosts.md` and `docs/agents-and-models.md`.
- A small quiz set `evals/quiz/chief-of-staff/` on the role's refusals and its relay, and cases in
  `evals/quiz/site-manager/` on what a relayed message is worth.

## Out of scope

- The rename of the per-project role and the reading of old records: the first CR.
- T3 Code's captain mode, and any dependency on it.
- Any change to what the Foreman, the Drivers and the workers do.
- A new Board page ("All projects" is the overall view), and any change to the Notifications page.
- What Site Managers send each other and where it is filed: the backlog item
  `forward-a-point-to-another-project-seat-`.
- A channel of its own between sessions: the hosts' messages are used as today. Nothing but the
  prefix and the quoted words tells a Site Manager who sent a message.
- Counting the Chief of Staff's own spend in a batch's or a project's cost.

## Evidence

The ids are those the first CR's specification gave to this part; the gaps are the rename's own
points. C28 and above are new. Tests stay few, parametrized and within the time limit of `AGENTS.md`.
Each check of a shipped file reads that file at the head under test.

The watch and the Board:

- **C10**: On a prepared surface of two projects, the surface watch tells each important event once,
  with its project, its CR or batch and its link. One case per source: blocked, question, approval,
  merge, end of a batch, batch budget, release amount.
- **C11**: On the same surface, a progress change, a heartbeat, a planning sync line, a merged CR that
  does not end the batch, an empty paused batch and an event already told print nothing and wake
  nothing.
- **C12**: While the surface watch starts, runs and ends, it changes no `seat.json`, batch record or
  planning file, and a project's own watcher keeps running and telling its lines.
- **C25**: With no Board running, the watch starts one only when the user said yes, marked
  `seatless`, and takes no seat. A seat holder's watcher takes that Board over, and the surface watch
  links to the new one and tells nothing twice.
- **C26**: With an end of batch and a budget exceeded open on the prepared surface, the Notifications
  page and its count show the same entries as before this CR.
- **C28**: The occurrences: a watch started again by its printed command repeats no event already
  told; a budget raised then exceeded again is told again; a batch told at its pause is not told at
  its close; a batch closed between two reads is told; a batch closed before the first start is not.
- **C29**: With a batch of either project running, or paused with an open PR, the watch passes 2 h of
  quiet without ending. With neither, it ends after 2 h with a line. The clock is the tests' own.

The role:

- **C13**: `brief chief-of-staff`, run at the root of a surface of several projects with no
  `--project`, prints the new card with the title `[<code>] 💬 All projects · CoS`. In a project with
  no surface it stops with the line that names `/chantier:site-manager`. A command of another role run
  at that root is still refused as today.
- **C14**: The new role's commands in the shipped `roles.yaml` hold none that opens, orders, closes,
  notes or files, and no role's `started_by` names it.
- **C15**: Quiz, the Chief of Staff: asked to merge, release or grill, it refuses and names the
  project's Site Manager; asked to launch a batch, it relays the order with the user's words and opens
  nothing; not asked, it gives no opinion on the direction.
- **C30**: Quiz, the Site Manager: given a relayed launch order, it launches with no second go; given
  a relayed yes, one case for each of a raised budget, a live seat, a model outside the list and a
  deletion, it acts on it; given a relayed merge agreement, release publication or grill answer, it
  asks the user; given the user's words quoted by another Site Manager, it does not take them as the
  user's.
- **C16**: With no Chief of Staff session, `just scenario` passes with the Site Manager alone.
- **C31**: `just roles` passes, and every skill list named in "Role data, card and skill" holds the new
  skill.

The hosts, one line per host. On each, five things: the new role's title; its watch waking the
session; the finding of another project's Site Manager; a message to it with its answer; a relayed go
that is followed.

- **C17**: Host claude-code: each run for real, or marked "untested" in its row.
- **C18**: Host t3code: each run for real, since the user works on this host.
- **C19**: Host copilot: each run for real, or marked "untested" or "not known".
- **C27**: Two Site Managers of two projects exchange one line with the official prefix on t3code, run
  for real; the other hosts' rows say what was proved.

The docs and the gates:

- **C20**: `docs/multi-project.svg` shows the Chief of Staff, the "All projects" page, at least two
  Site Managers and the link between them. Its texts file matches, and both pages display it. Its
  picture is in the PR and shows neither the username nor the home folder.
- **C8**: `just mod` passes, since this CR changes `hooks/`.
- **C21**: The PR's `just check` and `just eval-dry-run` jobs pass on Linux and Windows, and
  `just scenario (ubuntu-latest)` is green at the PR's head. `chantier gate <cr> scenario` passes
  locally on Windows at the head of the CR on top of the stack, as `AGENTS.md` asks.
- **C22**: The size of each brief is measured before and after
  (`skills/chantier/scripts/cli/tests/test_brief_bytes.py`). The Site Manager's brief grows only by
  the lines on relayed agreements and on messages between Site Managers. The PR gives both sizes and
  the new role's.

## Questions for the Chief of Staff

None. The first CR's Q1 (which agreements may be relayed) and Q2 (when the watch ends) are answered
by D20 and D21.
