# Run a CR's Driver on another machine, chosen by the Foreman

## Goal

Today every Driver runs on the user's main machine, the one that runs the Chantier Board. After
this CR the Foreman can start a CR's Driver on another machine the user has linked and described: a
Mac for an iOS project, a machine with a GPU, or simply one with free places. The whole Driver runs
there: its session, its worktree, its workers, its tests and its long gate. The Board and the
planning surface stay on the main machine.

With no environment described and no Driver elsewhere, chantier prints and does what it does today.

## How to read this

- **Environment**: a machine the user described, the main one included.
- **Main machine**: the one that runs the Board.
- **Elsewhere**: on an environment that is not the main machine.
- Code paths are under `skills/chantier/scripts/cli/src/chantier/`, cards under
  `skills/chantier/references/`. Line and function names were read at `98be76df`.
- The specification has four parts. A is the base; B and C need A. D is the Configuration page:
  nothing in A to C needs it, and this CR's Driver does not do it.

## Decisions of the user

From `02-answers.md`. A later answer replaces an earlier one.

| Decision | Answers |
|---|---|
| The whole Driver moves, not only its heavy commands | Q1 |
| The Foreman allocates. There is no automatic choice: it judges what the work needs, the tags and the free slots | Q2, Q43 (replaces Q7's candidates and Q38) |
| The user describes each environment: name, free tags in their own words, number of slots, and an optional free sentence the Foreman reads | Q41, Q42, Q43, Q46.3 |
| chantier ships no tag, hardcodes none and guesses none. Tags advise: nothing matches them, and no project or CR carries a mandatory tag | Q42, Q43 |
| Slots are a hard limit. Each environment's slots and the surface's limit on Drivers both count (2 + 2 + 1 slots with a limit of 4: at most 4 Drivers) | Q44, Q46.1 |
| When the only environment that fits is off or full, the CR waits, the Foreman tells the user why and goes on with the others. It tries no environment that does not fit | Q46.2, Q18 |
| The Foreman gives its reason, in one line, only when a Driver goes elsewhere | Q46.4 |
| The Griller writes a need it finds in the CR, in plain words | Q43 |
| The Driver's machine observes (head, clean, pushed, gate result) and the Board records; the worktree path is kept per environment | Q37.2 |
| `gate` and `push` work for a Driver logged in to the Board. `push` stays the one way to publish a branch, by the lease holder, and the Board runs no command in a worktree it does not have | Q5, Q37.2 |
| A tool produces the brief whole, the Driver fetches it itself, and the write guard knows the Driver's folders | Q37.3 |
| An unreachable Driver, a lease that lapses while it waits, and clocks that differ are seen and said | Q37.4 |
| State goes through chantier commands on the Board; `work/` stays on the Driver's machine, but for what the commands carry | Q3, Q4, Q8 |
| The code travels by its branch, and one Driver at a time holds a CR, which may move to another machine | Q12, Q13 |
| The spend of a Driver elsewhere counts in the batch's cost, from that machine's T3 Code store, read-only | Q6 |
| chantier's own part depends on no host's tools | Q15 |
| This is the code change itself, with no study first | Q36 (replaces Q16, Q35) |
| This CR and the Configuration page's redesign depend on each other in an order the two Grillers agree on. Proposed, not agreed yet: the redesign first, the page part as a small CR after it, the rest not waiting | Q47 |

Two answers need a word from the user before the work starts: Q9 and Q15 (questions 1 and 2).

**Everything below that this table does not say is the Spec-writer's choice of means**, to be
reviewed at the PR. The PR body lists the main ones.

## What the trial showed

A Windows Board with a Mac Driver (Q18 to Q34). Each failure has one root: the record holds one
worktree path, the main machine's, and the commands assume they run beside it.

| Seen | Cause in the code |
|---|---|
| The first Driver found nothing to read | `commands/brief.py` writes the brief on the Board's disk and prints `Read <path>` |
| A Coder was refused every write | the `writes:` line (`commands/facts.py`, `worker_writes`) named Windows paths |
| `gate` and `push` refused | `clients/remote.py`, `forward`, refuses both before sending anything |
| `verdict`, `ship`, `handback ready` could not work | they call `cr_worktree` (`commands/crs.py`) on the Board |
| Briefs copied by hand had mistakes in rounds 1, 3, 4 and 6 | no way to fetch one |
| 23 minutes lost, then a live Driver read as dead | nothing told the Foreman that the Driver had stopped to wait |

## Part A: a Driver works from another machine

### A1. A machine logs in under its name

`chantier login <private link> --environment <name> [--project <id>]`, run on the other machine from
its clone of the project's code repository.

- The profile (`clients/profiles.py`) keeps the name. An older profile without it still loads.
- The login tells the Board, by a new op `environments.register` (private key only), what the main
  machine must know to write for that machine: the clone's path, its worktrees folder
  (`Repo.worktrees`), its launch form (`cli_command`), its system and its chantier version.
- The Board keeps this in `chantier/environments.json` in its git folder, under a lock beside it.
  It holds paths of the user's machines, so it is never published. No key is stored in it.
- `--environment` outside a clone, or with a read-only link, is refused with nothing stored.
- `chantier logout` on that machine removes the entry; an unreachable Board does not block it.
- When the two chantier versions differ, `login` and `brief` print one line:
  `warning: this machine runs chantier <a>, the Board <b>: update the older one before a Driver works here`.

### A2. The record knows where the Driver is

`CrEntry` (`core/records.py`) gains `environment` (absent: the main machine) and `places`, the
worktree and the CR's files folder on each environment that held the CR. `worktree` stays the main
machine's path. `batch.json` is never published, so no path leaves the machines.

- `take <cr> --environment <name> --why "<reason>" --epoch <n>` records them. The environment must
  have logged in for this project; if not, exit 2 and nothing recorded:
  `<name> has not logged in for <project>: on it, in its clone, run chantier login <link> --environment <name> --project <project>`.
- Without `--environment`, or with the main machine's name, `take` works as today and needs no
  reason.
- Only a CR Driver goes elsewhere (a `change` or a `fix`). For a release, a study, a pruning CR,
  `take stack` and `order qa`, `--environment` is refused and the text says so (question 4).
- **A move.** `take` on another environment than the last one prints where the CR was and, from the
  last observation, what stays there:
  `moved from Mac: its worktree there holds work not pushed (head abc1234, 3 files changed, seen 12:40 UTC); it stays there`.
  Nothing is deleted there. The new Driver starts from the pushed branch, the record and the CR's files.
- **A wrong machine.** A command with `--lease` from an environment that does not hold the CR is
  refused, exit 3, nothing recorded: `CR-101 is with a Driver on Mac; this machine is <name>: stop`.
- **The main machine** may use its own worktree for that CR only once the Driver's lease has ended.
  This is how the stack driver restacks it: it creates the worktree at `worktree` from the pushed
  branch, then `push --unit stack`, `gate` and `ship` work as today.

A path of another machine is kept and printed as that machine gave it, with forward slashes. The
Board never opens it and never rewrites it with its own system's path rules.

### A3. The Driver fetches its brief

`brief` for a CR elsewhere builds every path for the machine that holds the CR: `writes:`,
`worktree:`, `clone:`, `folder:`, `work:`, `scratch:`, `specification:`, and the `cli:` line in that
machine's launch form.

1. On the main machine, `brief cr-driver <cr> --lease <n>` prints the short prompt with its first
   line, `writes:` and `worktree:` lines, and this last line instead of `Read <path>`:
   `Run this first, then read whole the file it names: <launch form there> brief cr-driver <cr> --lease <n> --batch <batch>`.
   The Foreman passes it unchanged, as for any Driver.
2. On the Driver's machine, that same command asks the Board, writes the brief in its own clone's
   git folder (`chantier/briefs/…`, as today) and prints the short prompt with the local path.
3. The Driver starts its workers with `brief <role> <cr>` in the same way. The write guard then
   reads folders that exist there, with no change to `hooks/`.

The Board's answer also carries the CR's files (`intake/`, `01-intent.md`, `02-answers.md`,
`03-change-spec.md`, `evidence/`, `prototypes/`, `delivery.md`). The client writes them beside the
worktree, in `<worktrees folder>/<batch>-<CR>-files/`, where `work/` is also created. This folder is
outside the clone and its git folder, so agents can write in it.

- `brief` and `round` refresh the files the Board owns. They never touch `work/`, nor an `evidence/`
  file changed on that machine.
- When the specification changed since the last copy, both print
  `specification changed since your last copy (<old sha7> -> <new sha7>): read it again`.
- The inspector's diff copy and the verifier's delta block (`commands/brief_once.py`) need the
  worktree and `work/`: the client adds them on its machine, with the same functions.
- On a move, the Board also gives the `work/pr-body.md` and `work/verify.md` it last received.

No planning folder is copied to the other machine.

### A4. The Driver's machine observes, the Board records

For a CR that runs on this environment, the client sends with each command one observation of the
worktree, always the same shape:

- the head, the branch, the `git status --porcelain` lines, the round's fingerprint (`rails_round.worktree_print`);
- the remote-tracking head of the CR's branch;
- the tips below the head: the remote's default branch, the PR's base and each `chantier/*` branch,
  with their distance to the head, so the Board can pick the base as `carry.head_base` does;
- this machine's time in UTC.

`cli.run` takes it as a new optional argument, checked by its model, and gives it to the child
process on its standard input, never on the command line. On the Board, one module
(`commands/place.py`, new) answers "head, clean, pushed, base" from the worktree when it is on this
machine, else from the observation. `crs.py`, `carry.py`, `delivery.py`, `driver_checks.py`,
`facts.py`, `facts_gate.py`, `rails_round.py`, `chain_check.py` and `status/advice.py` ask it instead of running git in
`c.worktree`. A command that needs an observation and has none says so; it never guesses.

**Reads that need the commits** (what a pass carries, merge commits, other CRs' commits, the
archive, the chain) run in the main machine's clone. When it lacks the head, the Board first runs
one `git fetch <remote> +refs/heads/<branch>:refs/remotes/<remote>/<branch>` for that CR's recorded
`chantier/*` branch. This is a new named git exception. A failed fetch refuses the command with
git's text and records nothing.

| Command | On the Driver's machine | On the Board |
|---|---|---|
| `round`, `phase`, `note`, `next`, `handoff` | the observation | as today, from the observation |
| `gate <cr> <name>` | 1. asks to begin; 2. runs the commands in the worktree, log in its `work/gates/`; 3. sends the result | begin: the lease, the names and commands from the project's configuration, the phase; end: the same `gate` events as today |
| `push <cr>` | 1. asks to begin; 2. checks clean and on the branch, then the one `git push --force-with-lease`; 3. sends the result | begin: the CR, its branch, the lease, the phase; end: the `push` event |
| `verdict` | the observation, `work/verify.md`, `evidence/` | the same checks (`Head:` line, a line per point), then the event |
| `ship` | the observation, `work/pr-body.md` | the same checks and forge read, then the event |
| `handback ready` | the observation, `work/pr-body.md`, `evidence/`, `delivery.md` | the same refusals, then the event |

- `verdict`, `ship` and `handback ready` need the head on the remote. If it is not there:
  `<cr>: head <sha7> is not on <remote>: push it (chantier push <cr> --lease <n>), then run this again`.
- `gate` works before the first push, as the Driver's path asks. The `off chain:` line then waits
  for the push; `ship` still refuses a head off the chain.
- The files a command carries are saved in the same place of the CR's folder on the main machine.
  Only those four names are accepted, with no `..`, no absolute path and no link. The Board takes
  at most 4 MB a request (`board/api/times.py`, `MAX_FRAME`): the client sends the two `work/` files
  first, then what fits, names the `evidence/` files left out and goes on. A `work/` file too large
  to send refuses the command. `note --draft <path>` carries that
  file too, since the user opens it on the main machine.
- A login with no environment name keeps today's refusal of `gate` and `push`, with one more way
  out: `or log in with --environment <name> from the clone that holds the worktree`.

**The long gate elsewhere.** `long_gate.parallel` protects a machine, so each machine counts its own
runs. Its locks and queue sit in that clone's git folder (`chantier/elsewhere/`), in arrival order.
`gate <cr> --stop` works there; `gate <cr> --first` on the main machine answers that the gate is on
`<name>`. While a gate runs or waits, its command renews the lease every 5 minutes, and `status`
says `gate running on <name>`.

**A result that cannot be sent.** The Board may be away when a long gate ends. The result is kept on
the Driver's machine and the command exits 4, naming what sends it:
`gate <cr> --resend --lease <n>`. The Board records a run once, whatever the number of sends. A push
done but not recorded keeps today's text (`pushed … but nothing was recorded`).

### A5. What is seen when things go wrong

The Board keeps the time of the last command heard from each environment and each CR's Driver.

| Case | What is said, in `status` and `next --epoch` |
|---|---|
| Working | `on Mac, heard 3 min ago` |
| Waiting for an answer, the lease run out | `on Mac, waiting: <what for>, since 12:10 UTC; lease not confirmed: it said it waits, it is not lost` |
| Silent, the lease run out | an item: `CR-101's Driver on Mac: not heard for 25 min, lease not confirmed since 12:10 UTC: message it; refused or no answer at the next wake: help remote-driver` |
| Clocks more than 60 s apart | `clock: Mac is 7 min ahead of the Board; lease times are the Board's`, in `status` and to the Driver |
| The Board does not answer | the client's error of today (`remote: … no Chantier Board answers …`), exit 4 |

- Every stamp in the record and every lease decision uses the Board's clock only. For a Driver
  elsewhere, each lease line also gives the time left: `live until 12:10:00 UTC, 9 min left`.
- "Waiting" comes from an open `wait` of the CR or from a `msg steering blocked` not read yet. A
  Driver elsewhere sends one of them each time it stops for a decision; its topic says so.
- `ready` and `blocked` hand-backs from elsewhere also append the journal line that wakes the
  Foreman's watcher, since the host's completion notice did not arrive in the trial.
- The end-of-batch cleanup (`commands/tidy.py`) cannot reach the other machine. It cleans the main
  one and prints a `kept:` line naming the environment and the two folders to remove there.

## Part B: environments described, limited and chosen

### B1. The description

A new key, `environments`, in the surface root's `chantier.yaml`, beside `surface`. A project that
plans in its own repository puts it in that repository's root file. Editing the file by hand is
enough: nothing here needs the Configuration page.

```yaml
environments:
  - name: Battle Station
    main: yes
    tags: [windows]
    slots: 2
  - name: Mac
    tags: [mac, gpu]
    slots: 1
    about: my laptop, often closed in the evening, no CUDA
```

- `name`: required, unique without regard to case. It is the name used at `login` and `take`.
- `slots`: required, a whole number, 0 or more. 0 keeps the description and sends no one there.
- `tags`: optional, any words. `about`: optional, one line.
- `main`: on one entry at most, the machine that runs the Board. With none marked, the main machine
  has no limit of its own.
- The shipped defaults set none of it. A new check file, `playbook/environments_check.py`, gives
  the refusals with file and line, in the style of `surface_check.py`. In a project's file on a
  surface, the key is refused as `surface` is.
- The surface's file is published with the surface: the help says to put no address, path or
  personal detail in it.

### B2. The limits

A new module, `core/environment_slots.py`, counts the workers of each environment over every open
batch of the surface, as `core/surface_slots.py` does: a CR in `working` counts on its environment;
on the main machine an open QA order counts too.

- `take`, and `order qa` for the main machine, need a free slot of the batch, of the surface
  (`surface.slots`, unchanged) and of the environment. The check and the write happen under one
  lock, so two projects cannot take the last slot.
- The refusal records nothing and names the others without choosing:
  `no slot on Mac for CR-101: 1 of 1 (okf-schema 1); other environments: Battle Station 1 of 2 free [windows]`.
- Slots lowered below what runs stop nobody; they only refuse the next `take`.
- There is no option to go over.

### B3. What the Foreman sees and does

- `chantier environments` (new, read-only) prints one line per environment: name, tags, slots held
  and free, the sentence, whether it has logged in for this project, when it was last heard. It
  recommends nothing. `next --epoch` ends with the same lines when a CR can be taken. With nothing
  described, the command says so and `next` prints nothing more.
- **The need.** When a CR needs something of a machine, the Griller writes it in the CR in plain
  words. The Spec-writer copies it under the specification's title as
  `machine: this application needs a GPU`, and `next --epoch` shows it beside the CR. It is a
  sentence to read: nothing compares it with a tag.
- **The choice.** The Foreman reads the need, tags, sentences and free slots, then runs `take`. For
  a Driver elsewhere `--why` is required, one line. `take` prints the ask to send, ready made:
  `started CR-612 -> Mac: needs the GPU`. On the main machine there is no reason and no line.
- **The wait.** When the only environment that fits is off or full, the Foreman runs
  `take <cr> --environment <name> --later --why "<reason>" --epoch <n>`. It takes no slot and starts
  nothing. It records that the CR waits for that environment and prints the ask:
  `CR-612 waits for Mac: off; needs Xcode`. The CR stays queued. `next` leaves it out of the CRs to
  take now and names the following ones. It names the CR again when a slot frees there, and at each
  heartbeat asks to check an environment that was off. Any later `take` of the CR ends the wait.
- In a series or stack batch, the order rules still decide whether a following CR can start.

### B4. Cards, help and hosts

- `foreman.md`: the choice, the wait and the one-line reason, in a few lines, with
  `help remote-driver` for the rest. "Only an unmet `after`, a hold or a park keeps a CR back" gains
  the wait for an environment, there and in `status/due.py`. `chief-of-staff.md` only if direct mode
  needs its own words.
- `griller-skill.md`, `griller.md`: write a machine's need in plain words. `spec-writer.md`: the
  `machine:` line.
- New topic `remote-driver`, for the Foreman, the Chief of Staff and the CR Driver:
  - what a machine needs once: a clone, `uv`, the forge's CLI logged in, the host with its models
    reachable, the plugin at the Board's version, the project's build tools, the project known to
    the host there, then `login --environment`;
  - the Driver's rules: fetch the brief first, say each stop, create the worktree from the pushed
    branch on a move, never discard unpushed work, what to do when the Board is away;
  - the Foreman's rules: a silent Driver, a machine that is off, a move.
- `cr-driver.md`: one line that points to it. Also corrected: `remote-login`, `lease`,
  `lost-silent`, `config`, `trouble-gate` (both hosts), `spec-writer-extras`, and "Words" in
  `concepts.md`.
- Host rows: a new capability `start-driver-elsewhere` on the three hosts. On T3 Code:
  `delegate_task` with `target.environmentId`, the environment whose name matches, found with
  `t3_environment_links`; the project must exist there (`t3_project_list`, else `t3_project_clone`
  then `t3_project_create`, on the user's yes); how to see that a machine is off. Its mark stays
  `untested` until C22. On Claude Code and Copilot: this host starts no Driver on another machine.
  The CLI itself names no host's tool.

## Part C: the spend and the context size of a Driver elsewhere

The Board cannot read another machine's T3 Code store or transcripts. So the Driver's machine reads
its own, read-only, with the code of `costs/` and `commands/cost/t3rows.py`, and sends figures only:
tokens per model and per agent, and the size of the Driver's context. No text of a session leaves
the machine.

- The client sends them with `round`, `gate`, `ship` and `handback`, for the thread it runs in and
  the agents that thread started. The Board keeps the last figures per thread in the batch's local
  record, prices them, and counts a thread once.
- `cost`, `close`, `status --refresh`, `pause` and the board's live figure include them, on the CR's
  line. A Driver whose figures never came is an `unknown:` part, so the total reads `at least`,
  never $0.00. What is spent after the hand-back is not seen; `close` says `as of the hand-back`.
- `round`, `note` and `phase` print the `context:` line from the size received; with none,
  `context: not measured`, as today.

## Part D: the Configuration page (proposed as a CR of its own, after the redesign)

**Not part of the work above.** The page is being redesigned in
`config-page-roles-as-flows-one-focused-c`; the split is proposed in Q47 and not agreed yet. This section says what the page must offer, and nothing
about how it looks.

- **What the user can set, for the whole surface**: the list of environments; for each, its name,
  tags, slots and free sentence; which one is the main machine; add one, change one, remove one.
- **What is written**: the `environments` key of the surface root's `chantier.yaml`, the same as by
  hand, comments and other keys kept, with B1's checks and refusals. It is saved alone, as the
  `surface` key is, and the planning sync publishes it. A change counts from the next `take`.
- **What the journal gets**: one `config@1` line per changed environment.
- It starts, stops and moves no Driver.

## Rules and documents that change

- `AGENTS.md`, "no setup" bullet: the files `chantier/environments.json` and its lock (Board), and
  on a Driver's machine the CR's files folder beside the worktree and `chantier/elsewhere/`; the
  Board's fetch; the statement that `push` never runs through a profile.
- `CONSTITUTION.md`: "Fifth exception" (the observation, the files, what still never runs on the
  Board), "`push`", "`login` and `logout`", "`brief`", "The git exceptions" (the fetch), and a new
  "`environments`" section with its reason: this CR's trial.
- `docs/server-api.md` (the op and `cli.run`'s argument), `docs/configuring-a-project.md`,
  `docs/hosts.md`, `docs/costs.md`, `docs/gates.md`, `docs/protective-rules.md`,
  `docs/proofs/t3code.md`, `CONTRIBUTING.md` where it lists what runs through a profile, and
  `scenario/README.md`.

## Out of scope

- Any automatic choice by load, and any rule that matches tags (Q43).
- Specification amendments against the round limit, taking over a CR by hand, the floor 10 incident
  (Q37). `surface.slots` itself: it exists, and is only counted beside the new limit.
- Installing chantier, tools or models on a machine, and waking a machine up.
- A copy of the planning surface on another machine, an MCP server, and T3 Code's file transfers.
- Showing environments in Chantier Web or `chantier live`.
- The small findings of the trial, done in CR-670.

## Evidence

Tests use temporary folders: a bare remote, the main machine's clone, a second clone with its own
configuration folder as the other machine, and the Board's real `cli.run`. New test files:
`test_remote_driver.py`, `test_environments.py`. A check on a card, a host row or the defaults reads
the shipped file at the head under test.

Part A:

- **C1**: `login --environment` stores the name and registers the machine on the Board. The entry
  holds no key and no published file holds a path. An older profile loads. The refusals store nothing.
- **C2**: `take --environment` records the environment and its paths. A machine that has not logged
  in, a release, a study, a pruning CR, the stack and a QA order are refused with nothing recorded.
- **C3**: the short prompt printed on the main machine names the fetch command. That command, run on
  the second machine, writes the whole brief there. Every path in it exists or is to be created
  there, and none is the main machine's. Checked for the CR Driver and each worker role.
- **C4**: the CR's files arrive beside the worktree. A changed specification is said, and `work/`
  and a locally changed `evidence/` file are kept.
- **C5**: one CR goes from `take` to `handback ready` from the second machine: `round`, `gate`,
  `push`, `ship`, `verdict`, `handback`. The events are the same as those of the same CR run on the
  main machine, but for the environment.
- **C6**: each refusal still holds elsewhere: a dirty worktree (`gate`, `push`, `verdict`), a wrong
  branch, a head not pushed, no gate pass, a verify note at another head or lacking a point, a merge
  commit, a head off the chain.
- **C7**: after a rebase elsewhere, a pass and a verdict carry, or do not, as they do on the main machine.
- **C8**: the Board stopped during a gate: exit 4, then `--resend` records the run once, a second
  `--resend` adds nothing.
- **C9**: the Board's fetch touches only the CR's remote-tracking branch, and a failed one records nothing.
- **C10**: a command from a third machine, or with an old lease, is refused with nothing recorded.
  A file name outside the four accepted, a `..` or a link is refused. With more `evidence/` than a
  request takes, the files left out are named and the command is recorded.
- **C11**: a move prints what stays behind and changes nothing on the first machine. After the
  hand-back, the main machine restacks and pushes the CR from its own worktree.
- **C12**: the five cases of A5's table, with a fixed clock, and the wake after a hand-back.

Part B:

- **C13**: B1's example is read as written, and each wrong form is refused with its file and line. A
  project's file on a surface is refused.
- **C14**: the limits, by `take` on a real record:

  | Environments | `surface.slots` | Result |
  |---|---|---|
  | none described | not set | output and record as today |
  | none described | 4 | as today |
  | 2 + 2 + 1 | not set | a full environment refuses, the others take |
  | 2 + 2 + 1 | 4 | the fifth Driver is refused by the surface |
  | one at 0 slots | not set | it takes no one |

- **C15**: two projects of a surface asking at once for the last slot of a machine: one gets it.
- **C16**: `environments` and `next --epoch` show the tags, sentence, slots and the `machine:` line,
  and recommend nothing. No code compares a tag with anything: shown by a tag and a need with the
  same word, which change neither the order nor the result.
- **C17**: `--later` takes no slot, `next` goes on with the following CR, and names the first again
  when a slot frees. `--why` is asked for elsewhere only, and the ask line is printed only then.
- **C18**: hosts, from the shipped rows: T3 Code names the target environment; Claude Code and
  Copilot say that they start no Driver elsewhere. The card bodies in `agents/` and
  `com.github.copilot/agents/` stay identical, and the briefs' byte figures are updated.

Part C:

- **C19**: a Driver elsewhere is priced on its CR's line, from a made-up T3 Code store on the second
  machine. With no figures, the total reads `at least`. A thread sent twice counts once.
- **C20**: what is sent holds no text of the session.

All:

- **C21**: the scenario gains a unit with a second machine (C5's path), and its existing remote unit
  still passes. Gates: the PR's `check` and `eval-dry-run` jobs, `just scenario (ubuntu-latest)`,
  and the Windows run of `scenario`, by the batch's shape. `just mod` is not owed: `hooks/` and
  `types/` do not change.
- **C22**: a real run, by hand: a Board on the user's Windows machine and a CR Driver on another real
  machine, started by a Foreman on T3 Code, from `take` to a ready hand-back, with one worker
  refused a write outside its folders. No brief is copied by hand and no `git push` is typed. The
  times and refusals go in `docs/proofs/t3code.md`, with no home path or user name. It needs the
  user (question 5); if it cannot be done, the PR says `UNVERIFIED` and the row stays `untested`.

## Questions for the Chief of Staff

1. **Network (Q9, left open "before any specification").** The other machine reaches the Board over
   plain HTTP: the private key and the CR's files cross the network in clear. This specification
   adds no protection. It works as it is on a trusted network, or through a VPN or a tunnel the user
   sets up, since a profile takes any address. Does the user accept that? This blocks the start.
2. **Files through the Board (Q15).** Q15 chose git for the surface's files. The trial then showed
   that the batch's state does not travel by git (Q21). The intent now keeps the surface on the main
   machine. So here everything goes through the Board, by chantier's own protocol, which still
   depends on no host. Does the user confirm that this replaces Q15? This also blocks the start.
3. **One CR or several?** The user chose one (Q36). It is large, so the recommendation is to cut it:
   A first, then B, then C, each with its own evidence, and D after the page's redesign if the other
   Griller agrees (Q47). A alone is already usable: the Foreman can send a Driver to a machine that
   logged in, with no slots yet.
4. **Which Drivers may go elsewhere?** Only CR Drivers here, the only case tried. Are a release, a
   study, a pruning campaign and a QA left for later?
5. **The real run (C22).** Which machine, the Mac or mediacenter, and when is it available?
6. **`evidence/` and `delivery.md`** go to the main machine with the verdict and the hand-back,
   because they are published with the CR. Q4 only spoke of `work/`. Is that right?
