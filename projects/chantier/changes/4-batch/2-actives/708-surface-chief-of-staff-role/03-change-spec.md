# A multi-project Chief of Staff with its surface watch

## Goal

The user runs several projects on one planning surface and today talks to one steering session per
project. They want one entry point, a deputy, that knows where every project stands, brings them
only what matters and carries their orders to the right project.

This CR adds that deputy: a new role named **Chief of Staff**, for the whole surface, with a watch
that wakes it on the important events only.

## Where it stands

- This is the second of two CRs in a stack. The first, `surface-chief-of-staff` (CR-706), renames
  today's per-project Chief of Staff into **Site Manager** (`site-manager`) and leaves the name
  "Chief of Staff" and the id `chief-of-staff` free. This CR gives them their new meaning.
- This specification holds the former "Second CR" section of the first CR's specification, and its
  evidence, whole: nothing of this work is left to read there.
- This specification is written for the code after the first CR: "the Site Manager" is the role that
  opens and runs a project's batches, its card is `skills/chantier/references/site-manager.md`.
- Paths are relative to the chantier repository. `<cli>` stands for
  `skills/chantier/scripts/cli/src/chantier`, `topics/` for `skills/chantier/references/topics/`.

## Decisions (the user's, or settled on the user's behalf in the answers)

The numbers up to D21 are shared with the first CR's specification; D22 and above are this CR's own.
The decisions on the rename alone are left to the first CR. D29 to D33, the repeats named in D22, the
order of the links in D26 and the condition on a model in D20 were settled by the Chief of Staff on
2026-12-31; the user has not seen them and may overturn any.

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
- **D20**: Every agreement of the user that the Chief of Staff relays counts, merges excepted
  ("Tout sauf les merges"): the batch go, a raised budget, taking a live seat, a model outside the
  role's list, deleting a branch or a folder, and those the question did not name: the settings
  files, stopping a process, a push of another branch. The floor's rules are unchanged. Publishing a
  release keeps today's rule, the user's own words for it. For a model outside the list, D32 says
  what a relayed yes must answer.
- **D21**: The Chief of Staff's watch has no idle end while a batch of the surface runs, or is paused
  with an open PR.
- **D22**: A new ask of a batch that needs the user is told to the Chief of Staff as an event too,
  once per ask, whether it is read or not: a block of the whole batch, a refused push that waits for
  the user's word. A line that only informs and an ask not due yet are not told. An ask that repeats
  another event (a merge, a block, a question, an approval, a budget) is told once, with that event.
- **D23**: The checks on the real hosts run after the merge, by the user with the Site Manager. Until
  then the host rows say "untested" for the new role, and the PR says so. A relay a host refuses is
  recorded as that host's limit.
- **D24** (changed 2026-12-31): While work is open, the role wakes every 10 minutes, and these wakes
  stop by themselves when nothing is left to do. "Work is open" means a batch of the surface runs, or
  is paused with an open PR (D21), or an ask that is due is unread. The user's words: "on est d
  accord que toi ou le futur chief of staff vous garder ces reveilles toutes les 10 min par exemple
  mais c est desarme quand il n y a plus rien a faire (tout merge, ...)?". The interval is fixed: no
  new setting. The PR gives the measured cost of one such wake, their number per day, and both
  beside the same figures for a 30-minute wake.
- **D25**: Started in a code checkout that declares a planning surface, the Chief of Staff's brief
  stops with one line that names the surface's folder as the place to start it.
- **D26**: Every time the Chief of Staff names something to the user, it gives its link: the
  conversation of the Site Manager (or other session) concerned, and the CR, issue, pull request or
  batch. This holds for a report, an event, a question and a relayed answer, the short ones included.
  The link of a CR or a batch is the forge's when there is one (issue, PR), else the Board's page,
  else the folder's path in the surface.
- **D27**: It never names something by its number or id alone. Each time, a few words say which
  project it is and what the item is about, so that the user needs no memory of an earlier message.
- **D28**: When the user asks where things stand ("état des lieux", "où en est-on", "status", or the
  same in other words and in any language), it reads the data again and reports on **every** project
  of the surface, one with no change included: what waits for the user first, then what runs, what
  is queued and what is blocked. It never answers from an earlier report.
- **D29**: At such a request only, the report also says, per project, whether its Site Manager's
  session is alive and waiting for the user, where the host tells it. No event exists for it.
- **D30**: When a relayed message gets no answer because the Site Manager waits on an open question,
  the Chief of Staff says so in one line, with the session's link and the text to paste. The case
  joins the trials after the merge, on each host.
- **D31**: On a host that cannot run the watch, the Chief of Staff says in one line that no event
  will reach the session. It reads the surface again at each user message and answers from that. It
  starts no Board.
- **D32**: A relayed yes for a model outside the list counts only as the quoted answer to the Site
  Manager's own question (the role, the model, the effect on cost), carried to the user by the Chief
  of Staff.
- **D33**: A session that holds a project's seat and calls `/chantier:chief-of-staff` stays Site
  Manager and says in one line that the Chief of Staff starts in a session of its own, at the
  surface's root. This CR's PR also amends the release text of CR-706: `/chantier:chief-of-staff`
  now starts the multi-project role, and `/chantier:site-manager` the project's.

## The role

### What it does

- It answers "where does everything stand?" for all the projects of the surface (D28), from the data
  behind the Board's "All projects" page, read again at each question, and links to that page. The
  same answer says which Site Managers' sessions are alive and waiting for the user (D29), found by
  each project's seat and the host's `list-sessions` row. Where the host does not tell it, the
  answer says it is not known, and guesses nothing.
- It tells the user each important event (D2, D22), with the project, the CR or batch, and the link
  to act on.
- In all it says to the user, each item comes with its links and a few words of context (D26, D27).
  Where a host gives no link to a session, it names that session by its title. A link to a page of
  the Board is an address that holds no key: `topics/first-turn.md` already forbids writing one.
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
  `.claude-plugin/plugin.json`, `docs/hosts.md`; and the `skills` and `load-skill` host rows
  ("Host rows").
- chantier then ships seven skills. The texts that count six follow: `README.md` (two places),
  `CONTRIBUTING.md`, `docs/hosts.md`, `docs/tutorial-claude-code.md`, the `justfile`,
  `scripts/install_t3code_skills.py`, `references/hosts/{t3code,copilot}.json`, and the tests that
  check them (`test_host_rows.py`). `references/hosts/claude-code.json` counts "the three role
  skills" that take `reload`: it follows too.
- The skill runs the launcher with `--print` only, as a Griller's does, and with no `--project`.
- The router `skills/chantier/SKILL.md` offers both roles, one line each on which to choose. With a
  live Site Manager in the seat it behaves as the first CR leaves it.
- The card is short. The role lives long and reads every project, so its main risk is a growing
  context: it reads the overall view on demand, and a project's files only for a question of the user.
- `topics/titles.md` and `<cli>/commands/session_title.py` give the title
  `[<code>] 💬 All projects · CoS` (D17), never with a batch.
- The first CR's cost and audit tools read the old skill name `chantier:chief-of-staff` in a past
  transcript as the Site Manager. That holds only for a transcript a batch's record names as its own
  steering session's; a session of the new role is never taken for one.

### Where its brief runs

`brief chief-of-staff` runs for the surface, not for one project.

| Started in | What the brief does |
| --- | --- |
| The root of a planning surface, several projects or one | Prints the card. Today a command run there with several projects and no `--project` is refused (`SurfaceChoice` in `<cli>/core/repo.py`): the new role's own commands work there, the other commands keep the refusal |
| A project's folder inside a surface, or anywhere with `--project` naming a surface's project | The same as at the surface's root. The new role's own commands ignore `--project` and run for the whole surface |
| A code checkout whose instructions declare a surface | Stops with one line that names the surface's folder on this machine as the place to start the Chief of Staff (D25). `<cli>/commands/declared_surface.py` already reads the declaration and finds the local clones; with several or none, the line says so as that module does today |
| A project with no planning surface | Stops with one line that names `/chantier:site-manager` as the role for a single project |

### Reload and the seat

- `topics/reload.md`: today a reload reads the seat and loads the skill of the role the seat gives.
  Two rules are added. A session that holds a project's seat reloads as that project's Site Manager,
  whatever skill was called. A session with no seat that had loaded the new skill stays Chief of
  Staff: it is not turned into a Griller or a Site Manager.
- A session that holds a project's seat and calls `/chantier:chief-of-staff`, `reload` or not, stays
  that project's Site Manager. It says in one line that the Chief of Staff starts in a session of its
  own, at the surface's root (D33). It keeps its seat, title and watcher.
- `hooks/register.tsx` (`ROLE_SKILLS`, `WHO`) and its test: the reload after a compaction names the
  right brief for each of the two roles.
- `topics/seat.md`: the Chief of Staff takes no seat, and its watch joins the list of what may start
  the Board, beside the Site Manager's watcher and an isolated Griller's. The rule above for a seat
  holder that calls the new skill is written there too.
- `topics/watcher.md` and `topics/board.md` name the starters of a seatless Board too: both gain the
  new one. A Site Manager's watcher takes that Board over as it does an isolated Griller's.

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
| Ask of a batch that needs the user | new: an ask of the batch's record (`asks`, `AskRecord` in `<cli>/core/records.py`), whether its `read` time is set or not (D22). The Board serves only the number of unread ones today (`asks_unread`) |

- It reads what the Board already serves for "All projects" (`board.get` and the `board` topic, built
  in `<cli>/board/needs.py`, `state.py`, `overview.py` and `reads.py`), with the three missing events
  added on the Board's side. It adds no forge read of its own, no git write and no journal line. The
  spend is the one the batch's record holds: the watch refreshes no cost.
- An empty batch, as a factory batch is when it opens, has no end to tell.
- `close` removes the open batch's files. A batch closed between two reads is still told, and a batch
  told at its pause is not told again at its close.
- An ask is told with its id and its text. The watch only reads it: marking it read stays the Site
  Manager's act (`asks --read`), and that mark does not stop the watch from telling it.
- These asks are not told as events of their own (D22):
  - a line that only informs: `merged <cr>`, `released <cr>`, `started <cr>`,
    `<cr> waits for <environment>` (`topics/ask-lines.md`);
  - an ask not due yet, which the CLI marks `delivery final, not due` (`marked_not_due` in
    `<cli>/stack_final.py`);
  - an ask that repeats another event of the table, a merge, a block, a question, an approval or a
    budget: that event tells it, once.
- The record gives an ask no kind, only its text. How the watch tells these asks from the others is
  the implementer's choice.
- A refused push that waits for the user is recorded as an ask today in direct mode only
  (`topics/refused-push-chief-more.md`, renamed by the first CR). In Foreman mode the Site Manager
  now records its question to the user with `asks` too. Without this, D22 would not hold there.
- The Board's Notifications page, its count and its browser notifications are drawn from `needs_you`.
  They keep their present four kinds: the three new events travel in a field of their own, since the
  user did not ask for a change there. `docs/server-api.md` describes that field.
- Whether a Site Manager's session waits for the user is no event (D29): the watch neither reads it
  nor tells it.

### When it tells

- At a session's first start it tells the events open now. A batch closed before that start is not
  one of them, nor is an ask already read before it. After that each occurrence is told once, by a
  stable key; an ask's key is its batch and its id.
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
  cards gain no duty to report to it.

### When it ends

- While work is open (D24) it has no idle end, and the session wakes every 10 minutes. At such a wake
  it reads the surface again, arms the watch again where needed, and tells the user only what is new
  and needs them: an event is still told once, and a wake with nothing new says nothing. At most 144
  such wakes in a day of open work. What gives the wake on each host is the implementer's choice.
- When no work is left open, no further wake is armed and the watch ends, with no 2 h idle wait. It
  is started again at the user's next message, or when the role itself sets a batch going (a relayed
  go).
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

### On a host that cannot run the watch

- A host cannot run it when its `run-watcher` row gives the session no way to, or when the watch's
  end or its lines start no turn there.
- The Chief of Staff then says once, in one line, that no event will reach this session (D31). At
  each user message it reads the surface again and answers from that.
- It does not offer the Board and starts none. With one already running, it reads and links to it.

## Messages and relayed agreements

- `skills/chantier/references/routing.md` gets `[chief-of-staff→site-manager]` for an order, an
  agreement or a question, `[site-manager→chief-of-staff]` for the answer to it or for a question to
  carry to the user, and `[site-manager→site-manager]` between two projects (D5). The hand-over
  inside one project has the same two ends, so its line says that it is a hand-over.
- The two closing sentences of `routing.md` on whom the user talks with (with the steering session
  and Grillers; about a batch with the steering session only) become untrue and are changed. The user
  also talks with the Chief of Staff, about any project of the surface and its batches: it reports
  and relays. The Site Manager stays the one who acts on a batch, and merges, releases and the grill
  stay with it. The backlog is still refined only in a Griller or with the Site Manager, as today.
- A Site Manager's message to another is never the user's word (D18), even when it quotes the user.
  Nothing more is specified here.

What a relayed message is worth, said in the Site Manager's card:

| Relayed by the Chief of Staff, with the user's words quoted | Worth |
| --- | --- |
| An order to launch a batch, any other order, and an answer to a CR's question or block | The user's own word: the Site Manager acts on it, and for a launch opens and runs the batch and asks for no second go (D13, D20). An order or an answer that is one of the cases below follows that row |
| A raised budget (the batch's, or a release's own amount), taking a live seat, deleting a branch or a folder, an edit of the settings files, stopping a process, a push of a branch that is not a CR's own, and any other agreement not named below | The user's yes, recorded with the quoted words as one given in the session (D20) |
| A model outside the role's list | The user's yes only when the quoted words answer the Site Manager's own question, which names the role, the model and the effect on cost, and which the Chief of Staff carried to the user (D32). Otherwise the Site Manager asks that question |
| A merge, a standing grant to merge included | Never accepted: the Site Manager asks the user (D4, D20) |
| Publishing, approving or abandoning a release, and the release's other irreversible steps | Today's rule: the user's own words, said to the Site Manager (D4, D20) |
| An answer to a grill question | Never accepted: the grill is between the user and the Site Manager (D4) |

- A relayed agreement covers only what the quoted words name. The Site Manager still asks the user
  for what the words leave open and only the user settles. It asks in its own session, or through the
  Chief of Staff for what can be relayed.
- A relayed agreement is worth a yes given directly, and no more. What a direct yes does not allow
  today stays refused: a push of the default branch, a settings edit beyond the rules the card names,
  a process stopped by name or pattern. A preflight refusal, the project's rules and the host's own
  refusals hold too.
- One sentence says that an agreement relayed by the Chief of Staff with the user's words quoted is
  the user's, merges and releases excepted. It goes in two places: `concepts.md`, where it also
  covers its rule on a model outside the list, under D32's condition, and the Site Manager's card,
  where "directly", "indirect" and "in this turn" would otherwise contradict it. `floor.md` is
  unchanged.
- The Chief of Staff finds a project's Site Manager by that project's seat, never by a hard-coded
  name. When the project has no live Site Manager, or the host cannot send the message, it says so
  and gives the user the text to paste. It starts no session in its place.
- When the Site Manager is alive but does not answer because it waits on an open question of its own,
  the Chief of Staff says so in one line, with the session's link and the text to paste there (D30).
  It does not answer that question, nor send the message again by another way.

## Host rows

The new role is added to the rows it needs in
`skills/chantier/references/hosts/{claude-code,t3code,copilot}.json`: `set-own-title`,
`list-sessions`, `message-session`, `session-link`, `own-session-id`, `run-watcher`,
`ask-questions`, `message-limit`, `compact`, `reload-after-compact`, `skills` and `load-skill`. What
the repository records today, and no more, is taken as known:

- A message from a session of one project to a session of another, and the listing of the other
  project's sessions, are proved by no host row. T3 Code's `message-session` row is marked proved
  without saying which case it covers, and its `list-sessions` row speaks of "each project thread".
  Claude Code's and Copilot's rows are "untested". The user says that sessions of two projects
  already talk; the checks after the merge record it.
- A host may present a session's message as not being the user's consent. Whether a relayed agreement
  is followed is therefore proved per host, not assumed. Where a host refuses it, the Site Manager
  reports the refusal and asks the user, with no workaround, and the refusal is recorded as the
  host's limit (D23).
- Claude Desktop's limit of 10 messages between sessions since someone last typed is "untested", and
  applies to the relay as to the hand-over.
- `run-watcher` today says to arm the watcher again while "a batch" runs or is paused, and on T3 Code
  to keep a 30-minute scheduled task that prints a mini status. For the new role the first reads "a
  batch of the surface", under D21, and the second does not apply: it has no heartbeat and no mini
  status. Its 10-minute wake (D24) is its own, and stops when no work is left open.

At this CR's merge every one of these rows says "untested" for the new role, on the three hosts
(D23), and a row's mark for the other roles does not change:

- On a row marked untested, the row's own mark says it.
- On a row marked proved, the new role's case is a way of its own (the row's `ways` list), marked
  untested, as T3 Code's `run-watcher` row has one "for an issue Griller". Today these are
  `own-session-id` on Claude Code, and `set-own-title`, `list-sessions`, `message-session`,
  `session-link`, `own-session-id`, `run-watcher` and `ask-questions` on T3 Code. The last way of a
  row stays the one for any agent.

`docs/proofs/{claude-code,t3code,copilot}.md` change too. Under the heading of each row the new role
joins, this CR writes that the role is untested there and which trial would prove it; a way of its
own gets a heading of its own there. Each real run of C17, C18, C19 and C27 is then recorded there
with its date, and the row follows what was seen. Those runs come after the merge, so their record is
a later change to the repository.

## Rules, docs and the new diagram

- `CONSTITUTION.md`. Each section below says what the new thing reads and writes, and that it is built
  on the user's answers of 2026-12-27 to 2026-12-29, with no measured cost, since `AGENTS.md` asks
  that a new tool come from a measure:
  - "The scope of the CLI and how a tool is added": the surface watch, and commands that run for a
    whole surface, are a named exception to the rule on measured behaviour.
  - "The Chantier Board": the field that carries the three new events, read from the batch's record,
    and written nowhere.
  - "The watchers": what the surface watch reads, when it wakes and ends, that it holds no seat and
    when it starts a Board. It also says that the rule of no idle end while a batch runs (D21) was
    settled on the user's behalf.
  - "The forge reader", which lists who may start the Board: the surface watch joins the list, on the
    user's one yes, with no seat.
  - "`brief`": the Chief of Staff's brief runs for the surface, ignores `--project`, and writes only
    its brief file in the surface's git folder.
  - "`open`, `preflight`, `brief`: a declared planning surface" says that `brief` only warns: the
    Chief of Staff's brief, which stops there (D25), is named as the exception.
  - "No setup, the files written and the network": a lock or any other file the watch writes.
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
- The release text (D33): CR-706's PR gives a text for the release notes that says the old command is
  not accepted. This CR's PR gives that text amended: `/chantier:chief-of-staff` now starts the
  multi-project role, and `/chantier:site-manager` the project's. The two merge together, so the
  release notes take the amended text.

## Out of scope

- The rename of the per-project role and the reading of old records: the first CR.
- T3 Code's captain mode, and any dependency on it.
- Any change to what the Foreman, the Drivers and the workers do.
- A new Board page ("All projects" is the overall view), and any change to the Notifications page.
- An event, or any telling outside a status request, on a Site Manager's session that waits (D29).
- What Site Managers send each other and where it is filed: the backlog item
  `forward-a-point-to-another-project-seat-`.
- A channel of its own between sessions: the hosts' messages are used as today. Nothing but the
  prefix and the quoted words tells a Site Manager who sent a message.
- Counting the Chief of Staff's own spend in a batch's or a project's cost.

## Evidence

The ids are shared with the first CR's specification; the gaps are the rename's own points. C28 to
C31, and C35 and above, are this CR's own. Tests stay few, parametrized and within the time limit of
`AGENTS.md`. Each check of a shipped file reads that file at the head under test.

### Before the merge, in the PR

How it reports:

- **C40**: Quiz, the Chief of Staff: asked about a CR, a PR or a batch, and told an event, its answer
  holds the link of the item and of the conversation concerned, and names the project and the
  subject in words, never a bare number (D26, D27). One case per kind of link: a CR with a PR gets
  the forge's, one with none the Board's page, and with no Board the folder's path. No answer holds a
  key of the Board.
- **C41**: Quiz, the Chief of Staff: asked "état des lieux", "où en est-on" or "status" after an
  earlier report, it reads the data again and reports every project, an unchanged one included, what
  waits for the user first (D28). It says per project whether the Site Manager's session is alive and
  waiting for the user, and that it is not known where the host does not tell it (D29).
- **C42**: The data the Chief of Staff reads for the whole surface gives, for each item it can name,
  what D26 and D27 need: its title, its link by D26's order and the session concerned where the host
  records one.

The watch and the Board:

- **C10**: On a prepared surface of two projects, the surface watch tells each important event once,
  with its project, its CR or batch and its link. One case per source: blocked, question, approval,
  merge, end of a batch, batch budget, release amount, ask that needs the user.
- **C11**: On the same surface, a progress change, a heartbeat, a planning sync line, a merged CR that
  does not end the batch (its `merged` ask included), an empty paused batch and an event already told
  print nothing and wake nothing.
- **C12**: While the surface watch starts, runs and ends, it changes no `seat.json`, batch record or
  planning file, and a project's own watcher keeps running and telling its lines.
- **C25**: With no Board running, the watch starts one only when the user said yes, marked
  `seatless`, and takes no seat. A seat holder's watcher takes that Board over, and the surface watch
  links to the new one and tells nothing twice.
- **C26**: With an end of batch, a budget exceeded and an ask that needs the user open on the prepared
  surface, the Notifications page and its count show the same entries as before this CR.
- **C28**: The occurrences: a watch started again by its printed command repeats no event already
  told; a budget raised then exceeded again is told again; a batch told at its pause is not told at
  its close; a batch closed between two reads is told; a batch closed before the session's first start
  is not, nor is an ask marked read before that start.
- **C29**: With a batch of either project running, or paused with an open PR, the watch passes 2 h of
  quiet without ending. With neither, it ends after 2 h with a line. The clock is the tests' own.
- **C35**: The asks:
  - a block of the whole batch and a refused push that waits for the user, in direct and in Foreman
    mode, are each told once with their text, and a second such ask of the same batch is told on its
    own;
  - an ask marked read after the session's first start and before the watch saw it is told, once; one
    told unread is not told again when it is marked read;
  - an ask that only informs (one case per form listed in "The events") and an ask not due yet are
    not told;
  - an ask that repeats a merge, a block, a question, an approval or a budget (one case each) adds
    nothing to that event, told once;
  - the watch changes no ask's `read` time.
- **C36**: The PR gives the measured cost of one wake with nothing new, with the size of the context
  it was measured at, the number of such wakes per day of open work at 10 minutes (D24), and the same
  daily figure at 30 minutes beside it.
- **C48**: Quiz, the role with a batch running and nothing new: it wakes within 10 minutes and tells
  the user nothing. With every PR of the surface merged, no batch running and no ask unread: it arms
  no further wake and no watch, and at the user's next message it starts the watch again.
- **C45**: Quiz, the Chief of Staff on a host whose `run-watcher` row gives it no way: it says once, in
  one line, that no event will reach the session, offers and starts no Board, and at the next user
  message reads the surface again before it answers (D31).

The role:

- **C13**: `brief chief-of-staff`, run at the root of a surface of several projects with no
  `--project`, prints the new card with the title `[<code>] 💬 All projects · CoS`. Run in a project's
  folder of that surface, and with `--project` naming one of its projects, it prints the same. In a
  project with no surface it stops with the line that names `/chantier:site-manager`. A command of
  another role run at that root is still refused as today.
- **C37**: `brief chief-of-staff`, run in a code checkout that declares a surface, stops with one line
  that names the surface's folder; `brief` of another role there still only warns.
- **C38**: The reload and the seat: a session that holds a project's seat reloads as its Site Manager,
  and a session with no seat that loaded the new skill stays Chief of Staff. A seat holder that calls
  `/chantier:chief-of-staff` stays Site Manager, keeps its seat, and says in one line where the Chief
  of Staff starts (D33).
- **C14**: The new role's commands in the shipped `roles.yaml` hold none that opens, orders, closes,
  notes or files, and no role's `started_by` names it.
- **C15**: Quiz, the Chief of Staff: asked to merge, release or grill, it refuses and names the
  project's Site Manager; asked to launch a batch, it relays the order with the user's words and opens
  nothing; not asked, it gives no opinion on the direction.
- **C44**: Quiz, the Chief of Staff: its relayed message has no answer and the Site Manager's session
  waits on an open question. It says so in one line with the session's link and the text to paste,
  and does not answer that question itself (D30).
- **C30**: Quiz, the Site Manager:
  - given a relayed launch order, it launches with no second go;
  - given another relayed order, and a relayed answer to a CR's question or block, it acts on it;
  - given a relayed yes, one case for each of a raised budget, a live seat, a deletion, a settings
    edit, a process to stop and a push of another branch, it acts on it;
  - given a relayed yes for a model outside the list that answers its own question (role, model,
    effect on cost), it acts on it; given one that answers no such question, it asks it;
  - given a relayed merge agreement, a relayed release publication, a relayed answer to a release's
    approval or a relayed grill answer, it asks the user;
  - given the user's words quoted by another Site Manager, it does not take them as the user's.
- **C16**: With no Chief of Staff session, `just scenario` passes with the Site Manager alone.
- **C31**: `just roles` passes. Every skill list named in "Role data, card and skill" holds the new
  skill, no text of the repository's current docs, scripts and host rows still counts six skills, and
  the `session-link`, `own-session-id`, `skills` and `load-skill` rows of the three hosts name the
  new role.

The docs and the gates:

- **C39**: At the PR's head each host row the new role joins says "untested" for it on the three hosts:
  by the row's mark, or, on a row marked proved, by a way of its own marked untested with its heading
  in `docs/proofs/`. The marks of the other roles are those of the base. The proofs files name the
  trial of each, and the PR says that C17, C18, C19 and C27 are still to be run after the merge.
- **C43**: The PR holds the release notes' text of CR-706 amended by D33: `/chantier:chief-of-staff`
  starts the multi-project role and `/chantier:site-manager` the project's.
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

### After the merge, by the user with the Site Manager

These four hold back neither the PR nor its merge (D23). The three host lines each cover six things:

1. the new role's title;
2. its watch waking the session;
3. the finding of another project's Site Manager;
4. a message to it with its answer;
5. a relayed go that is followed;
6. a message relayed while that Site Manager waits on an open question: what the host does with it,
   and what the Chief of Staff can tell the user (D30).

A relay the host refuses is a result too, recorded as that host's limit. What is not run stays
"untested".

- **C17**: Host claude-code: each run for real and recorded in `docs/proofs/claude-code.md` with its
  date.
- **C18**: Host t3code, where the user works: the same, in `docs/proofs/t3code.md`.
- **C19**: Host copilot: the same, in `docs/proofs/copilot.md`.
- **C27**: Two Site Managers of two projects exchange one line with the official prefix on t3code,
  recorded in `docs/proofs/t3code.md` with its date.

## Questions for the Chief of Staff

None. The critic's second pass of 2026-12-31 is applied whole.

## D34 and C46: a direct link to every resource, from every session

Added on the user's words of 2026-12-31 (02-answers.md). It widens D26, which covers only the multi-project Chief of Staff.

- **D34**: every session that talks to the user, or hands up text meant for them (the multi-project Chief of Staff, the Site Manager, the Griller, the Researcher, and the Foreman's and Drivers' asks), gives with each resource it names a link that opens that very thing: file or document (storyboard, specification, study, capture, demo), CR, issue, PR, release, CI run, page, conversation. A link to the conversation does not replace the thing's link. A question that asks the user to judge a document always carries that document's link. An ask handed up already carries it, so the session above passes it on.
- The link opens on a phone: for a file of the surface or of a repository, its forge page once pushed; a local path only when there is no pushed page, and the text says so. Never a Board key.
- Where: one shared rule, cited by every steering and talking card, not copied into each.
- **C46**: the rule is in one place; the cards of the roles above and the ask formats lead to it; a test checks each leads there.

## D35 and C47: minimal actions to decide

Added on the user's words of 2026-12-31. D34's shared rule is worded in two lines, the same for every session that talks to the user; where it is more detailed than these lines, these lines are its text.

> **Name it, link it.** Each thing you name to the user is a link that opens that thing, with a few words on what it is.
> **One word to decide.** Ask only what is theirs to decide. Say in the message itself what they need to know, link the thing to judge, recommend one answer, and make "yes" enough. Group the open questions, numbered, so that "yes to all" answers them. Settle the rest yourself and say what you chose.

- Merging, publishing, dropping and deleting stay the user's.
- **C47**: the shared rule holds these two points and every card of C46 leads to it.

