## Summary

`chantier --help` printed one brace of 57 command names, and a role had no way to see which of them it runs. The help now groups the commands in six named groups, and `chantier help --for <role>` starts with the role's own commands. Twelve commands that were a second name for the same code get one new, grouped spelling (`board watch`, `triage --abandon`, ...); every old name still runs exactly as before.

## Deliverables

Output at the head, of the three commands the change is about.

`chantier --help`: a `<command>` placeholder, six groups (session, backlog, batch, steering, unit, board), then the old names with their new spelling:

```text
usage: chantier [-h] [--version] [--project PROJECT] [--profile PROFILE]
                [--skill SKILL]
                <command> ...

The chantier team's CLI.

positional arguments:
  <command>          one of the commands below

options:
  -h, --help         show this help message and exit
  --version          show program's version number and exit
  --project PROJECT  the project's folder in a planning surface
                     (`<surface>/projects/<name>`, or the bare name); omitted:
                     the project's own .agents/changes/, or the surface's only
                     project
  --profile PROFILE  the profile (`chantier login`) that runs this command on
                     its server, or `local` to run it here; omitted: the
                     default profile, for the projects it was logged in for
  --skill SKILL      the chantier skill's folder, needed when this code runs
                     from uv's cache (a plugin install); omitted:
                     CHANTIER_SKILL_DIR, else the folder this code lives in

session:
  preflight           check P1, P4–P8, P10 and P12; exit 2 if any fails (P10
                      only warns)
  init                create the empty stage folders of the planning folder
                      and its .gitignore; changes nothing else
  seat                the repository's Chief of Staff session: show, take or
                      leave the seat
  rules               the project's instruction file and the files it links
  playbook            the agent and model each role runs, from chantier.yaml
                      (or, with --batch, as the batch opened); exit 2 if the
                      file is invalid
  host                how this host does a capability, from the plugin's host
                      rows; with no capability, every row
  help                print a help topic whole, the rare case a refusal or a
                      line named; with no topic, list them; --for lists one
                      role's; reads only the plugin's cards, needs no batch
                      and no project
  brief               write one role's start brief (its card, the floor, its
                      unit's facts, its host rows (a worker's whole, the other
                      roles' by name)) in the git folder and print the short
                      prompt that points at it; it records nothing and renews
                      no lease
  access              explain, read-only, why this session may or may not
                      write the planning folder, claim a CR or push its
                      branch; it changes nothing and renews no lease

backlog:
  file                file a request in the inbox
  triage              move an inbox, backlog or 3-ready CR to a priority of
                      the backlog, to 3-ready, or back to the inbox; or mark a
                      grilled CR for the running batch; --abandon and
                      --restore run abandon and restore
  summary             the CR's condensed JSON (title, summary, origin, labels,
                      group): lint lists what is missing or late, set stores
                      what an agent wrote, label and group link CRs
  validate            check the whole planning folder: stages, CR folders,
                      outside archives' names, summary.json's format, missing
                      or late summaries, broken links, a planning surface's
                      chantier.yaml naming a long gate's command (ignored: a
                      gap); exit 0 with gaps, 3 on errors, 1 when it cannot
                      run

batch:
  open                open a batch: each prepared CR gets its folder, and a
                      branch and worktree name; with no CR the batch is born
                      paused
  order               the user's word, recorded at once; the Foreman does what
                      needs its hands
  status              one line per CR, the open orders (untouched, then
                      applied), the unread asks; --refresh: the live facts;
                      its line says `heartbeat N min` (since the last
                      `--refresh --epoch`), `never` or `stopped`
  asks                the Foreman's asks still unread; with text, record one
                      (a readiness ask marks the CR's earlier unread one
                      read); in a stack batch, a per-CR ready-to-merge is
                      refused while another CR of the stack has an open PR or
                      a stacked CR is open; a CR not in the stack's chain asks
                      alone; --outside-stack "O-<k>: <why>" records it on an
                      open order on that CR that carries the user's word
  cost                price the Foreman's transcript and its subagents
  retro               draft: the retro's draft points from the batch's events
                      (asks, blocks, refusals, Driver restarts, red gates,
                      cost outliers), each with `home:`, `count:` and `why not
                      code:` for the author; printed, or appended to
                      `retro.md` with `--write` when it has no draft section;
                      it files no point
  close               refused while anything of the batch runs (a held agent,
                      the current Foreman included, whose transcript shows it
                      still runs, or that cannot be read); the session's other
                      subagents and replaced Foremans are listed, never a
                      block; prints the final cost and what deleting a paused
                      batch would remove; --yes deletes it; --stopped NAME
                      passes a held agent that stopped without its hand-back,
                      on the user's word
  cancel              stop a dropped CR's processes, mark it cancelled and
                      move it where its drop order said

steering:
  foreman             the Foreman claims its epoch (set) and records its
                      transcript
  next                read-only advice: with `--epoch`, what the steering
                      session has due; with `<cr>`, that CR's next step; with
                      neither, the Chief of Staff's view. It records nothing,
                      renews no lease and reads no forge
  judge               the steering session's ask to the user for a CR handed
                      back, worded from the record (its readiness word, gaps,
                      gate, waits, owed items); `--record` records it as
                      `asks` does; it decides no merge and no take-back
  conflicts           the Foreman's early conflict check of a parallel batch,
                      at a ready hand-back: the CR against each other ready PR
                      on the default branch, by `git merge-tree` only; notes
                      each conflict on the CR and prints the one ask to send
  agents              map a CR (or stack) to its agent id
  msg                 a Driver tells the batch's steering session (the
                      Foreman, or the Chief of Staff in direct mode) through
                      its watcher: anomaly and blocked wake it, a note waits
                      for its next wake; msg --read: the steering session's
                      unread messages (runs inbox)
  stack               the stack's order, as its driver set it
  forge-stack         create: the stack batch's stack as it stands (the bottom
                      CRs with a PR, drafts on top), on GitHub its native
                      stack, on GitLab the chain of MRs each targeting the one
                      below, bottom to top, a release above the CRs it waits
                      for; show: read it back, one line per failed check (exit
                      2), else `stack #N ready to merge:`; rebuild: make the
                      forge's stack match the record (GitHub unstacks,
                      retargets and creates again, GitLab retargets); unstack:
                      dissolve the open stacks that hold the batch's PRs and
                      retarget each open PR to the base the record gives; any
                      mode
  pause               pause the batch once its work is done: refused while
                      anything is live or already paused; prints the cost to
                      date

unit:
  take                a Driver takes the CR (or `stack`): the slot, then its
                      facts
  round               count a round of the CR (exit 5 past the budget or the
                      limit); its facts
  note                a line in the CR's record, shown in its STATUS.md
  phase               record the step the CR is at, shown by the status, the
                      board and the pane
  gate                run the long gate, by the names chantier.yaml's
                      long_gate.commands gives, in the CR worktree, as many at
                      once as chantier.yaml's long_gate.parallel (1 by
                      default), the others wait their turn: the next merge's
                      first, then those moved first, then arrival order;
                      --stop stops this CR's running one; --first --epoch
                      moves a waiting one first
  push                push the CR's own recorded `chantier/*` branch from its
                      worktree with `git push --force-with-lease`: chantier's
                      own update of the CR's branch after a rebase, declared
                      legitimate by this command, with the lease held; never
                      another branch, never `--force`, never `--no-verify`, no
                      forge call
  ship                record the PR the Driver opened or updated, with its
                      base and draft state read from the forge; say what is
                      off; in a stack or series batch, refused (nothing
                      recorded) for a CR whose branch does not hold the
                      recorded head of the CR below it
  verdict             the Verifier's verdict on the CR's worktree head:
                      VERIFIED or "NOT VERIFIED"
  handback            a Driver's end: ready <link> or blocked <reason>
  handoff             the CR's facts, for any agent; changes nothing (with
                      --lease: renews it)
  lease               a unit's lease: `lease <unit>` shows it, `lease <unit>
                      renew --lease <n>` renews it, `lease <unit> hold --lease
                      <n> [--minutes N]` keeps it live for N minutes (1 to 90,
                      45 by default) and runs nothing
  wait                a CR's typed waits: list, `<cr> add <type>`, `<cr> clear
                      <id>`
  release             release driver: start an attempt, go for an irreversible
                      action, published

board:
  board serve         serve the board's API and the web client (or another UI:
                      --ui) on this machine (on the local network with --host
                      or chantier.yaml's board.host: network), behind a key;
                      --restart: stop the running board cleanly, after its
                      writer's last cycle, then serve on this build
  board webui         print the web board's link, with its key; start the
                      surface server, detached, when none runs (it stops by
                      itself 30 minutes after its last client)
  board live          watch a running board live in the terminal, read-only
                      toward it: counts, projects and Drivers, the flow of
                      events, the tasks with their lease time left; a mouse
                      drag resizes the side columns, kept in live.json
  board login         log in to a chantier server (the link `chantier webui`
                      prints): afterwards every command for the projects named
                      runs on that server; with no link, list the profiles;
                      --profile NAME names the profile (default `default`)
  board logout        forget a profile (the default one, or the one --profile
                      NAME names): commands run here again
  board watch         wait in the background for the events of this project,
                      subscribed to the surface server (chantier serve): the
                      forge's (merges, CI red on a PR ready to merge), the
                      board's writes (backlog, configuration) and the issue
                      events an outside poller writes, with or without a
                      batch; with no server running it starts one, detached,
                      when the project's seat is this session's, else it ends
                      and says why; every event is addressed (its audience:
                      project, role:<name>, cr:<id>, session:<key> or user)
                      and a watcher reads the lines for it: the project's, its
                      own session's and each --for value; 20 s after the last
                      new event for it that wakes, and no sooner than
                      events.wake_every after its start or its last telling,
                      it tells the events it gathered and ends, or with
                      --stream prints them with a still watching line and runs
                      on; it ends when the project's seat is another
                      session's, and, while no batch runs and none is paused
                      with an open PR, 2 h after the latest of its start, its
                      last event that wakes and the last moment such a batch
                      ran or was paused so; run by the session that the
                      running or paused batch records as its Foreman, it is
                      the Foreman's watcher: it reads only that batch's merge,
                      red-CI and wait-met lines, starts no server (it ends at
                      once when none runs), and never ends on the seat but
                      when the batch records another Foreman or closes; the
                      server alone reads the forge, every 20 s while observed;
                      --once --after SEQ prints the journal's lines for it
                      past SEQ and exits
  sync                the surface's writer: show its state, or `now` to ask
                      for a cycle at once
  journal             append one event an outside poller read on a tracker to
                      this project's journal: only issue@1, only for an issue
                      a CR's issue: line names; --json - reads the payload
                      from stdin; journal interests: what the CRs wait for
                      (runs interests)

old names, still accepted:
  abandon <item>             = triage <item> --abandon
  restore <item> [--slug S]  = triage <item> --restore [--slug S]
  park <cr>                  = order park <cr>
  inbox [--read SEQ|all]     = msg --read [SEQ|all]
  interests                  = journal interests
  log <cr>                   = handoff <cr> --log
  serve                      = board serve
  webui                      = board webui
  live                       = board live
  login                      = board login
  logout                     = board logout
  watch                      = board watch
```

`chantier help --for cr-driver`: the role's commands, then its topics:

```text
commands: take, round, note, phase, gate, push, ship, handback, handoff, lease, wait, msg, next, host, help
session-shell: a shell call that chains, assigns, waits, backgrounds or changes folder; a file write; a text for the forge; a step that is the user's
lease: a `--lease` refusal, `claim lost`, a lease `not confirmed`, a wait over 3 minutes
refused-push: `push <cr>` exit 4, a force push or rebase the host refuses
refused-push-answer: the `take` note after a push that was refused
restart: a `take` note `resume:`, `rebase:` or `context:`
steering-messages: a message from or to the steering session
trouble-worker: a worker refused, ended, out of format or too long; a dirty coder
trouble-remote: a remote command or a CI job that fails on the infrastructure
trouble-gate: a long gate to stop
trouble-git: a git command run in the wrong place
ci: CI runs on the pushed head
ci-no-check: the forge lists no check
ci-beside-gate: a pipeline job named as the long gate, the `ci: beside the long gate` line
conflicts: a `ship` refused, a carry, a resolved conflict, the early push
conflicts-early-push: a rebase of a CR with a PR that needs a long gate
conflicts-local-gate: a rule that asks a local run
handback-other: a hand-back out of the ordinary
handback-refused: a hand-back that is refused
handback-gate-draft: `--no-gate`, a waived long gate, a PR in draft
closing: the pushed-head `VERIFIED`, a context near 115,000 tokens
pr-extras: `archive: in the PR at <path>`, images
pr-images: an image to keep or upload
retake: a first `take` that shows a `PR:` link, a `rebase:` note
retake-stack: a CR placed on another CR's branch
retake-notes: a note `unhold:`, `rebase: <cr> dropped`, `rebase: mode`, `folded:`
cr-workers: starting a worker, its prompt, its reply
cr-rounds: a round, a matrix, the board's write paths, an `APPROVE`, a `FIX-REQUIRED`
cr-review-step: an extra review step of `Team:` to brief
cr-ship: the commit, the checks before the first push, a matrix probe, the PR, `ship`, the `verifier`
cr-handback: the ready hand-back
cr-prompt: a worker's prompt lines, `phase`, a reply to check
host-subagent-signs: what the host says of a subagent
```

`chantier help --for chief-of-staff`:

```text
commands: init, playbook, brief, open, order, status, asks, note, triage, close, cancel, foreman, next, msg, host, help
session-shell: a shell call that chains, assigns, waits, backgrounds or changes folder; a file write; a text for the forge; a step that is the user's
lease: a `--lease` refusal, `claim lost`, a lease `not confirmed`, a wait over 3 minutes
refused-push: `push <cr>` exit 4, a force push or rebase the host refuses
merge: an `order merged`, a CR ready to merge, a merge recorded
take-back: a CR to take back: a note, a round, a hand-back that sends it back
main-checkout: the main checkout after a merge, a sync of the checkout
sync: a merge recorded, the main checkout behind
merge-under-grant: the user's grant to merge a CR or a release
long-gate: a CR that owes the long gate, a gate to run or read
local-gate: a ready ask, a local-gate clause, a `judge` that names it
orders: an open order of the Chief of Staff
drop: an order that drops a CR, a dropped CR's PR
cleanup: the end of a batch's last CR, a worktree to remove
chain: a CR that waits on another, a chain, an `after`
escalation: a model to escalate, an escalation order
lost-driver: a `working` CR whose Driver ended or went silent
lost-restart: a Driver to restart after a loss
lost-context: a Driver's `blocked context:` hand-back
lost-outside: a Driver stopped from outside
hold: an order to hold a CR or the batch
park: an order to park a CR
mode-switch: an `order mode` switch
conflict-check: a parallel batch's ready CRs with PRs: `conflicts`
release-take: the release CR to take
release-tag: a release to tag
retro: the batch's end, a retro to draft
retro-critic: a retro's critic to start
wakes: a wake, a note, a watcher line
handover: a handover to or from another session
writer-off: the surface's writer not running or stopped
stack: a stack batch: `status` shows `shape stack`
stack-grows: a take of the stack, a `deliver by` note
stack-deliver: a `deliver by <time>` order note
stack-drop: a drop or a heavy CI in a stack
stack-checks: the stack on the forge to check
stack-merge: a merge recorded in a stack batch
refused-answer: the answer to a refused push or rebase
refused-rebase: a Driver's `rebase <branch> <base>` line
refused-push-judgement: a refused force push to judge
refused-push-route: a legitimate refused force push to run
stack-asks: a stack driver's `hand-back ready to merge <stack link>`
stack-ends: a stack driver ended: blocked context, a local gate failed, a conflict
wakes-forge: a `forge saw …` line, a `checks red` line
refused-push-run: a refused push judged legitimate, to run
refused-push-gate: a refused push: the gate check, a push not legitimate
retro-critic-write: a retro critic's verdicts to write
stack-takes: a working CR placed on another, the final-order take
lost-silent: a Driver with no pong, or ended with no hand-back recorded
stack-outside: `--outside-stack`, a ready CR refused behind a draft, a `shape:` note
refused-rebase-run: a refused rebase judged legitimate, to run
release-stale: a release CR waiting, stale or with a defect found
long-gate-waiver: `long gate waived (O-<k>)` in a hand-back
merge-github: a merge on GitHub of a PR in a native stack
park-back: a parked CR back, or dropped with dependents
grill-series: a series of questions to the user, a CR's answers
grill-options: the options of a question, a recommended answer
grill-backlog: filing, moving, triaging or grouping a CR; the backlog's labels
grill-restate: before asking 'grilled enough?', a restatement
grill-specify: the spec-writer or the spec-critic to start, a specification to apply
grill-critic: an impactful CR's specification
grill-critic-steps: a spec-critic's report to apply
where-cr-goes: 'grilled enough': the destination of a CR
grill-surface: a CR of another project of the surface, a relay
grill-outside-pr: 'archive <link>', a PR follow-up on a ticket
ticket-summary: a CR with an `issue:` line, a summary for a ticket
ticket-summary-post: the user's yes to post a drafted text on a ticket
session-start: a session's first turn, a failed P6 or P7
session-start-surface: no `--project`, a `planning:` pointer in AGENTS.md
seat: `seat` output, a role question, 'become chief of staff' or 'griller'
first-turn: a session's first message to the user
reload: 'chantier reload', a skill argument `reload`, a host reload
titles: a role set or changed, a session to rename
writer: a `writer:` line, a journal `sync-*` line
board: the board, the surface server, `serve`, a `board` line
board-restart: `board runs another build`, a new key, a restart
watcher: a `watch: not running` line, the session's first yes
watcher-lines: a `watch:` start or end line
watcher-events: a watcher's notification or end, a `forge saw` line
watcher-board: a `board wrote (...)` line
watcher-pull: no watcher can wake the session, `watch --once`
remote-login: 'board on my phone', `webui`, `chantier login`
allow-rules: a P10 warn line, the allow-rules question
allow-rules-more: a broad or stale rule, a no, a refused settings edit
forge-permissions: P9 at a first turn or step 1 of a batch (GitHub)
forge-permissions-say: what the first message says of the forge
config: `chantier.yaml`, `playbook`, a role's agent or model
project-rules: a session's start, a long gate to name
refusals-to-say: the user asks for what the CLI will refuse
refusals-to-say-more: a release word, a CR with no specification, rounds, an unpriced model
delivery-time: a plan, a report, a sentence that says when work will be done
trials: step 1 of a batch, a permission trial
batch-plan: the user's go to run CRs, up to `open`
batch-plan-show: the plan shown at the go, an empty batch, a waiver
batch-plan-mode: the mode question, the steering mode, a forced `foreman` or `direct`
batch-plan-cut: a time given by the user, a wait between CRs
foreman-start: `open`, the Foreman to start
steering-reports: `status`, a Progress report, a delivery slip
refused-push-chief: `[foreman→chief-of-staff] push <branch> ...`, a Driver's `push` line in direct mode
refused-push-chief-more: a push judged not legitimate, a host refusal of your push
refused-rebase-chief: `[foreman→chief-of-staff] rebase <branch> <base>`
ask-lines: an ask you word yourself, `asks "<text>"`
order-verbs: the user's word to turn into an `order`
order-drop: a CR to take out of the batch, an `order drop` destination
chain-conflict: `chain <cr> after <cr>`, `conflict <cr> with <cr>`
rounds-exception: a CR blocked `rounds:` on a red the batch caused
driver-question: `ask ... blocked <cr> question`, `fix:`, `refused <cr>`, a typed wait, `parked`
merge-words: a PR to name to the user, a `handed back:` line
merge-gaps: a `ready-to-merge` ask with gaps, a local gate clause, a screenshot gap
merge-recorded: a `forge saw merged` line, 'I merged #n'
merge-series-stack: a series or stack batch's merge, `order mode`, a mismatched ask
merge-stack-ready: `stack-ready-to-merge`, a refused `forge-stack rebuild`
stack-changes-chief: a drop from a stack, a hold, an insert into a stack ready to merge
batch-pause: `final <STATUS.md path>`, the last CR ended
retro-route: the retro to offer, a point's route, a list of changes of your own
retro-route-chantier: a `chantier` point the user wants posted as an issue
batch-close: 'close the batch', the close offer
batch-close-stopped: `close` refused for a held agent, `--stopped`
recovery: a stale heartbeat, an app restart, a Foreman not answering
direct-mode: `open --direct`, a switch to direct mode
direct-mode-switch: a switch of a batch between Foreman and direct mode
direct-mode-epoch: a claim of your number as Foreman, `--epoch`
direct-mode-accept: a request while a direct batch runs, the pause in direct mode
release-chief: a release CR to file or join, `order add --release`
release-chief-approve: a `ready-to-merge` ask of a release PR, `order approve`
release-chief-auto: 'auto' during a release, `order grant`
release-chief-after: a refused publication, a refused main-checkout step, `release published`
seat-handover: 'hand the batch to another session', `your turn, you are the Chief of Staff`
demo: the last PR of a stack ready to merge, 'demo'
host-allow-broad: a broad rule, a moved path
host-allow-add: the host refused your edit of the settings, or the file is not JSON
host-allow-add-lines: the command lines to give for the allow rules
host-refused: a command the host refuses whatever the rules
host-compact: a compaction, a compacting setting
host-sessions: a session to start, a session's class
host-remote: a session to start from Remote Control
host-subagent-signs: what the host says of a subagent
host-auto-fix: an Auto-fix event
host-turn-end: the host's notice of a turn's end
host-driver-silence: a silent Driver
host-heartbeat: the heartbeat to arm
init-checks: the tour's checks of the gates
init-tools: the tour's checks of the allow rules and the forge's tools
status-notes: a report's conditional Notes lines
```

| the old name still runs | its new spelling |
|---|---|
| `abandon`, `restore` | `triage --abandon`, `triage --restore` |
| `park` | `order park` |
| `inbox` | `msg --read` |
| `interests` | `journal interests` |
| `log` | `handoff --log` |
| `serve`, `webui`, `live`, `login`, `logout`, `watch` | `board serve`, `board webui`, `board live`, `board login`, `board logout`, `board watch` |

Choices: a new spelling is rewritten to its old command before parsing, so it runs the old handler with the same arguments and is recorded, refused and forwarded under the old name (the six server commands stay refused through a profile and the board's command runner); the groups and the old-names block live in one constant, and a test holds that every command the parser accepts is in exactly one of them; each role's command list is data in `roles.yaml`, checked against what its card names.

## Blast radius

Grade: 1. The old names and every printed line are untouched; the change adds spellings, a help layout and a data field. A `git revert` restores the previous help.

## Autonomous decisions

- The chief-of-staff list also holds `asks` and `host`, and the griller list `host`: their cards run those commands, and the new test requires every command a card names.
- A fold flag mixed with other choices, or abbreviated (`triage x --aband`), is refused with the usage instead of guessed.

## Known gaps

- No card, topic, host row or printed line uses the new spellings yet; they keep the old names, which still run (a later step).
- The test that reads each role card's commands also accepts the first word of a folded spelling (`msg` for `msg --read`), which is looser than "by its new spelling"; the shipped lists themselves are exact.
- `just test` was not timed against its budget on this machine (the full suite took 221 to 604 s under load).

<details>
<summary>Details</summary>

## Changes

- `near_misses.py`: the twelve folds, rewritten before parsing (the epoch move still applies); `commands/registry.py`: the six groups, the old-names block and the epilog lines; `declare/board.py`: `board` with six actions that are the real parsers of the old commands; `cli.py`: the grouped root help.
- `roles.yaml` and `roles_data.py`: a required non-empty `commands` list per role; `commands/help.py`: `help --for` prints it first.
- Tests: a parametrized fold test over the twelve pairs, the group test, the roles' command lists against their cards, the help lines, and the narrowed `chantier board` rule.

## Human decisions

- Only the folds that are a second name for the same code are in this step; `access`, `phase` and new commands wait for later steps.
- `msg --read` with no value lists unread messages and `msg --read SEQ|all` marks them read; `access` is listed with the session commands, `phase` and `release` with the unit commands.
- `help --for` lists a fold by its new spelling while the cards keep the old names.

## Impacts

Developers and agents see grouped help and a per-role command line. Nothing else changes: no command line the CLI prints is different.

## Test plan

- [x] New or changed tests (they fail on the previous code): `test_command_folds.py` (new), `test_roles_data.py`, `test_help_topics.py`, `test_command_names.py`, `test_near_misses.py`, `test_serve_webui.py`
- [x] Local gates at `6a1820e`: `just check` pass (3143 passed, 39 skipped), `just eval-dry-run` pass (26 of 26 cases); `just roles` pass (run before the commit, same tree)
- [x] Evidence: `chantier --help`, `help --for cr-driver`, `help --for chief-of-staff` at `6a1820e` (pasted in Deliverables; run on the same tree before the commit)
- [x] Review: approved at `6a1820e` (body re-inspection approved at `f95efe1` over the same uncommitted tree, committed as `6a1820e`)
- [x] Verified at `6a1820e`
- [x] CI green at `6a1820e`: `just check` (macOS, Ubuntu, Windows), `just eval-dry-run` and `just scenario` (Ubuntu) pass

## Internal references

CR-521 group-chantier-help-and-list-each-role-s (help-lists-role-commands), batch-33; work files in the CR folder: `work/help-root.txt`, `work/help-cr-driver.txt`, `work/help-cos.txt`, `work/coder/r1.md`.

</details>
