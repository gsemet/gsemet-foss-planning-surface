# A CR's Driver works from another machine, from take to hand-back

## Goal

Today every Driver runs on the user's main machine, the one that runs the Chantier Board. After this
CR the Foreman can start a CR's Driver on another of the user's machines, and that Driver goes the
whole way: brief, rounds, long gate, push, PR, verdict, ready hand-back. Its session, worktree,
workers and tests are there. The Board and the planning surface stay on the main machine.

With no Driver elsewhere, chantier prints and does what it does today.

This is the first of five CRs. The four others need it, and it needs none of them:

| CR | What it adds |
|---|---|
| `a-driver-elsewhere-holds-when-things-fail` | several long gates on one machine, sending a result again, a silent Driver, clocks, what to clean up there |
| `describe-environments-foreman-chooses` | names, tags, slots, the Foreman's choice, a CR that waits for a machine |
| `cost-of-a-driver-elsewhere` | the spend and context size of that Driver |
| `environments-in-the-configuration-page` | the section of the page |

## Words

- **Main machine**: the one that runs the Board.
- **Elsewhere**: on another machine that logged in to the Board under a name, its **environment**.
- Code paths are under `skills/chantier/scripts/cli/src/chantier/`, cards under
  `skills/chantier/references/`. Lines and names were read at `98be76df`.

## Decisions of the user

The answers are in `02-answers.md`; a later one replaces an earlier one.

| Decision | Answers |
|---|---|
| The whole Driver moves, not only its heavy commands | Q1 |
| The Driver's machine observes (head, clean, pushed, gate result) and the Board records. The worktree path is kept per environment | Q37 |
| `gate` and `push` work through the login. `push` stays the one way to publish a branch, by the lease holder, and the Board runs no command in a worktree it does not have | Q5, Q37 |
| A tool produces the brief whole, the Driver fetches it, and the write guard knows the Driver's folders | Q37 |
| The CR's files and the batch's state go through the Board; only the code goes through git | Q49 (replaces Q15) |
| `work/` stays on the Driver's machine, but for what the commands carry | Q4 |
| One Driver at a time holds a CR, which may move to another machine; its code travels by its branch | Q12, Q13 |
| The connection to the Board is accepted as it is on a trusted network. Elsewhere the user sets up a VPN or a tunnel. The documentation says so clearly | Q48 (closes Q9) |
| In a stack, a Driver may go elsewhere when the main machine can build and test the project, since the stack is put together and tested there. Work the main machine cannot build runs in a parallel or series batch, and the Foreman says so at the start. The Foreman judges; the CLI compares nothing | Q52.1 |
| Five CRs; this one is the whole path that works, with the real run | Q50, Q52.2 (replace Q36's single CR) |
| The real run is on mediacenter. Preparing it needs the user's yes at that time | Q51 |
| chantier's own part depends on no host's tools | Q15, kept by Q49 |

Defaults the user was told and did not change: only CR Drivers go elsewhere for now (release, study,
pruning and QA later); `evidence/` and `delivery.md` come back to the main machine, since they are
published with the CR.

**Everything else below is a choice of means**, by the Griller (Q52) or the Spec-writer, to review at
the PR. The PR body lists the main ones.

## What the trial showed

A Windows Board with a Mac Driver (Q18 to Q34). Most failures had one root: the record holds one
worktree path, the main machine's, and the commands assume they run beside it.

| Seen | Cause in the code |
|---|---|
| The first Driver found nothing to read | `commands/brief.py` writes the brief on the Board's disk and prints `Read <path>` |
| A Coder was refused every write | the `writes:` line (`commands/facts.py`, `worker_writes`) named Windows paths |
| `gate` and `push` refused | `clients/remote.py`, `forward`, refuses both before sending anything |
| `verdict`, `ship`, `handback ready` could not work | they call `cr_worktree` (`commands/crs.py`) on the Board |
| Briefs copied by hand had mistakes in four rounds | no way to fetch one |

## What changes

### 1. A machine logs in under its name

`chantier login <private link> --environment <name> --project <id>`, run on the other machine from
its clone of the project's code repository.

- The profile (`clients/profiles.py`) keeps the name and the clone's path. An older profile without
  them still loads.
- A new op, `environments.register` (private key only), tells the Board the clone's path, its
  worktrees folder (`Repo.worktrees`), its launch form (`cli_command`), its system and its chantier
  version. The Board keeps this in `chantier/environments.json`, in its git folder, under a lock
  beside it. The file is never published and holds no key.
- Names compare without regard to case.
- `--environment` with no clone found, or with a read-only link, is refused with nothing stored.
  `logout` removes the entry; a Board that does not answer does not block it.
- When the two versions differ, `login` and `brief` print one line:
  `warning: this machine runs chantier <a>, the Board <b>: update the older one before a Driver works here`.

**Which project a command is for.** On such a machine, a command typed in the registered clone, one
of its worktrees or a CR's files folder is for the project logged in, whatever the clone's folder is
called (`clients/remote.py`, `picked`). Today the id comes from the folder's name.

**A clone whose `AGENTS.md` names a surface that is not on that machine** is the normal case here:
chantier's own clone on mediacenter is one. `login` finds the clone read-only, writes no planning
folder and no `.gitignore` in it, and is not refused. The neighbour
`2-backlog/P2/cli-refuses-a-run-without-project-when-a` wants such a run refused without
`--project`: whichever lands second keeps `login`, and every command the login takes, out of that
refusal.

### 2. The record knows where the Driver is

`CrEntry` (`core/records.py`) gains `environment` (absent: the main machine) and `places`: for each
environment that held the CR, its worktree and its files folder. `worktree` stays the main machine's
path.

- `take <cr> --environment <name> --epoch <n>` records them. A name that has not logged in for this
  project is refused, exit 2, nothing recorded:
  `<name> has not logged in for <project> (logged in: <names or none>): on it, in its clone, run chantier login <link> --environment <name> --project <project>`.
  Any name that logged in is taken.
- Without `--environment`, `take` works as today.
- `--environment` is for a CR of kind `change` or `fix`. For a release, a study, a pruning CR,
  `take stack` and `order qa` it is refused, and the text says that only a CR Driver goes elsewhere.
- **A move.** `take` on another machine than the last one prints what stays behind, from the last
  observation:
  `moved from Mac: its worktree there holds work not pushed (head abc1234, 3 files changed, seen 12:40 UTC); it stays there`.
  Nothing is deleted there.
- **A wrong machine.** A command with `--lease` from an environment that does not hold the CR is
  refused, exit 3, nothing recorded: `CR-101 is with a Driver on Mac; this machine is <name>: stop`.
- **The main machine** may use its own worktree for that CR only once the Driver's lease has ended.
  This is how the stack driver restacks it: it creates the worktree at `worktree` from the pushed
  branch, then `push --unit stack`, `gate` and `ship` work as today.
- `status` and `next` show `on <name>` on the CR's row.

**No path of another machine is published or shown to a read-only key.** `batch.json` is never
published, but a CR's `STATUS.md` goes into its archive and `lifecycle/moveout.py:129` writes
`worktree` into `formerly.json`, which is published. So:

- `formerly.json` keeps `worktree` as today and never holds `places` or `environment`;
- the closed batch's record (`history.py`, `cr_entry`) holds neither;
- `STATUS.md` and `STATUS.json` say `on <name>` in place of the worktree's path;
- the Board's API gives the name only.

A path of another machine is kept and printed as that machine gave it, with forward slashes. The
Board never opens it.

### 3. The Driver fetches its brief

For a CR elsewhere, `brief` builds every path for the machine that holds it: `writes:`, `worktree:`,
`clone:`, `folder:`, `work:`, `scratch:`, `specification:`, `project instructions:` and the `cli:` line.

1. On the main machine, `brief cr-driver <cr> --lease <n>` prints the short prompt, ending with this
   line instead of `Read <path>`:
   `Run this first, then read whole the file it names: <launch form there> brief cr-driver <cr> --lease <n> --batch <batch>`.
   The Foreman passes it unchanged, as for any Driver.
2. On the Driver's machine, that command asks the Board, writes the brief in the clone's git folder
   (`chantier/briefs/…`, as today) and prints the short prompt with the local path.
3. The Driver starts its workers with `brief <role> <cr>` in the same way. The write guard then
   reads folders that exist there, with no change to `hooks/`.

The Board's answer also carries the CR's files: `intake/`, `01-intent.md`, `02-answers.md`,
`03-change-spec.md`, `STATUS.md`, `evidence/`, `prototypes/`, `delivery.md`, and the surface's own
instructions file when it has one. The client writes them in
`<worktrees folder>/<batch>-<CR>-files/`, where `work/` is also created. This folder is outside the
clone and its git folder, so agents can write in it.

- `brief`, `round` and `handback` refresh the files the Board owns, `STATUS.md` included, since the
  Driver commits it in the archive. They never touch `work/`, nor an `evidence/` file changed there.
- When the specification changed since the last copy, `brief` and `round` print
  `specification changed since your last copy (<old sha7> -> <new sha7>): read it again`.
- The inspector's diff copy and the verifier's delta block (`commands/brief_once.py`) need the
  worktree and `work/`: the client adds them, with the same functions.
- On a move, the Board also gives the `work/pr-body.md` and `work/verify.md` it last received.
- `rules` runs on the Driver's machine, on its clone, and names files that exist there.

**The neighbour `1-inbox/worker-start-in-one-command`** changes the same commands: `brief <role>` and
`round` record the phase, the `workers:` line prints exact `--provider` and `--offered` values, and
`handback` prints how to end the turn. If it lands first, keep all three elsewhere: the Board
records the phase once, when it serves the brief to the Driver's machine; the Foreman's own
`brief cr-driver` on the main machine and what the client adds locally record nothing. If this CR
lands first, that one finds the recording in one place, the Board's side of `brief`.

### 4. The Driver's machine observes, the Board records

With each command for a CR it holds, the client sends one observation of the worktree, always the
same shape:

- the head, the branch, the `git status --porcelain` lines, the round's fingerprint
  (`rails_round.worktree_print`);
- the remote-tracking head of the CR's branch;
- the tips below the head (the remote's default branch, the PR's base, each `chantier/*` branch) with
  their distance to it, so the Board picks the base as `carry.head_base` does.

`cli.run` takes it as a new optional argument, checked by its model, and gives it to the child
process on its standard input, never on the command line. On the Board one module, `commands/place.py`
(new), answers "head, clean, pushed, base" from the worktree when it is on this machine, else from
the observation. The commands ask it instead of running git in `c.worktree`.

**Reads that need the commits** (what a pass carries, merge commits, other CRs' commits, the archive,
the chain) run in the main machine's clone. When it lacks the head, `verdict`, `ship` and `handback`
first run one `git fetch <remote> +refs/heads/<branch>:refs/remotes/<remote>/<branch>` for that CR's
recorded `chantier/*` branch: a new named git exception. A failed fetch refuses the command with
git's text and records nothing.

| Command | On the Driver's machine | On the Board |
|---|---|---|
| `round`, `phase`, `note`, `next`, `handoff` | the observation | as today, from the observation |
| `gate <cr> <name>` | 1. asks to begin; 2. runs the commands, log in its `work/gates/`; 3. sends the result | begin: the lease, the names and commands from the project's configuration, the phase; end: the same `gate` events as today |
| `push <cr>` | 1. asks to begin; 2. checks clean and on the branch, then the one `git push --force-with-lease`; 3. sends the result | begin: the CR, its branch, the lease, the phase; end: the `push` event |
| `verdict` | the observation, `work/verify.md`, `evidence/` | the same checks (`Head:` line, a line per point), then the event |
| `ship` | the observation, `work/pr-body.md` | the same checks and forge read, then the event |
| `handback ready` | the observation, `work/pr-body.md`, `evidence/`, `delivery.md` | the same refusals, then the event |

- `verdict`, `ship` and `handback ready` need the head on the remote. If it is not there:
  `<cr>: head <sha7> is not on <remote>: push it (chantier push <cr> --lease <n>), then run this again`.
- **The order of gate and push does not change.** `gate` works before the first push. A pass at a
  head the main clone cannot read is recorded, but never carries: after a rebase the gate runs
  again, and the text says why (`<sha7> cannot be read`).
- The `off chain:` line waits for the push; `ship` still refuses a head off the chain.
- The carried files are saved in the same place of the CR's folder on the main machine. Only those
  four names are accepted, with no `..`, no absolute path and no link. The Board takes at most 4 MB a
  request (`board/api/times.py`, `MAX_FRAME`): the client sends the `work/` files first, then what
  fits, names the `evidence/` files left out and goes on. A `work/` file too large refuses the
  command. `note --draft <path>` carries that file too.
- A login with no environment name keeps today's refusal of `gate` and `push`, with one more way
  out: `or log in with --environment <name> from the clone that holds the worktree`.

**Reads that skip in silence today.** Several places do nothing when the worktree folder is missing.
For a CR elsewhere it is always missing, so none may pass unchecked:

| Where | Today, folder missing | For a CR elsewhere |
|---|---|---|
| `commands/no_pr.py:30`, `handback --no-pr` | uncommitted work is not checked, only warned | the observation: uncommitted work refuses |
| `commands/driver_notes.py:113`, `phase rebase` | no state recorded | the head and its base are recorded from the observation |
| `commands/driver.py:250`, `round` | no fingerprint, so a real round can be refused as one where nothing happened | the fingerprint comes from the observation |
| `commands/tidy.py:55`, the cleanup | the moved-head check is skipped, then `already gone` is printed | neither: `cleanup: <cr> ran on <name>: its worktree there is not checked and not removed` |
| `facts.py:205`, `facts_gate.py:76`, `chain_check.py:115`, `status/advice.py:55` | `not created yet`, no carried pass, no chain line, no step | the observation; with none received yet, `not seen yet on <name>` |
| `closing.py:201`, `release.py:142` (`cancel`) | nothing listed, no process stopped | the text names the machine and says that nothing there was removed or stopped |

A command that needs an observation and has none says so; it never guesses.

### 5. What a long gate elsewhere does until the next CR

`a-driver-elsewhere-holds-when-things-fail` adds the queue, the stop and the sending again. Until
then, nothing is lost in silence:

- One long gate at a time on a machine elsewhere, held by a lock in that clone's git folder
  (`chantier/elsewhere/`). A second one is refused, exit 2:
  `a long gate of <cr> runs on this machine: run this again when it ends`. Gates on the main machine
  keep their own slots and queue.
- `gate` begins with the lease held for 90 minutes, the longest hold.
- `gate <cr> --stop` for a CR elsewhere is refused with the way out: end the `gate` command you
  started, by its id; it then records nothing.
- When the Board does not answer at the end, the command exits 4 with each command's result, the
  log's path and `NOT RECORDED on the Board: when it answers, run the gate again`. When `push` was done but
  could not be recorded, today's text is kept, and running `push` again records it.

### 6. Cards, help and hosts

- New topic `remote-driver`, for the Foreman, the Chief of Staff and the CR Driver. The later CRs add
  their own lines. Here:
  - what a machine needs once: a clone, `uv` that can install packages, the forge's CLI logged in,
    the host with its models reachable, the plugin at the Board's version, the project's build
    tools, the project known to the host there, then `login --environment`;
  - the network: plain HTTP, the private key and the CR's files in clear; a trusted network, else a
    VPN or a tunnel the user sets up;
  - the Foreman: a Driver goes elsewhere on the user's word, until environments are described; what
    a stack needs (Q52.1), said at the batch's start;
  - the Driver: fetch the brief first; on a move, create the worktree from the pushed branch, and
    when an older worktree is there, bring it to that branch only if it is clean and all pushed; at
    each stop and at the hand-back, also message the Foreman's session by the host's means, since the
    host's own completion notice did not arrive in the trial.
- `cr-driver.md`: one line that points to it when the prompt starts with a command to run.
  `foreman.md`: one line that points to it.
- Corrected where this CR makes them wrong: `remote-login` (`--environment`, `gate` and `push`),
  `lease` ("local to the batch's machine"), `lost-silent` (a Driver elsewhere is reached by a
  message), `trouble-gate` on both hosts (`--stop`), and "Words" in `concepts.md` (main machine,
  environment, elsewhere).
- Host rows: a new capability `start-driver-elsewhere` on the three hosts.
  - T3 Code: `delegate_task` with `target.environmentId`. The Foreman ties the name to the machine of
    the same name in `t3_environment_links`, and asks the user when none or several fit. The project
    must exist there (`t3_project_list`, else `t3_project_clone` then `t3_project_create`, on the
    user's yes). The mark becomes `proved` only with C14.
  - Claude Code and Copilot: this host starts no Driver on another machine.
  - The CLI itself names no host's tool.

## Rules and documents that change

- `AGENTS.md`, "no setup" bullet: `chantier/environments.json` and its lock (the Board's git folder);
  on the Driver's machine the CR's files folder and `chantier/elsewhere/`; the name and clone in the
  profile; the Board's fetch.
- `CONSTITUTION.md`: "Fifth exception" (the observation, the carried files, what still never runs on
  the Board), "`push`" (no longer "never through a profile"), "`login` and `logout`", "`brief`", "The
  git exceptions" (the fetch). Reason to cite: the trial.
- `docs/server-api.md` (the op, `cli.run`'s argument), `docs/hosts.md`, `docs/gates.md`,
  `docs/proofs/t3code.md`, `docs/configuring-a-project.md` (a Driver on another machine, with the
  network's warning), `docs/protective-rules.md` where a row names a changed text, `CONTRIBUTING.md`
  where it says what runs through a profile, and `scenario/README.md`.

## Out of scope

- What the four other CRs add. Until the cost CR, that Driver's spend reads as unknown and the
  batch's total `at least`, as for any thread that cannot be read.
- Any automatic choice of a machine; a Driver other than a CR Driver elsewhere.
- Specification amendments against the round limit, taking over a CR by hand, the floor 10 incident.
- Installing chantier, tools or models on a machine; waking one up.
- A copy of the planning surface elsewhere, an MCP server, T3 Code's file transfers.
- Showing the machine in Chantier Web or `chantier live`.

## Evidence

`tests/` keep the refusals and texts, in-process, in one new file `test_remote_driver.py`: a bare
remote, a main clone, and a second clone with its own configuration folder as the other machine. The
whole path runs in the scenario. A check on a card, a host row or a rule reads the shipped file at
the head under test.

In `tests/`:

- **C1**: `login --environment` registers the machine; the entry holds no key; an older profile
  loads; each refusal stores nothing. In a clone whose `AGENTS.md` names an absent surface, `login`
  works and writes nothing in the clone. A clone whose folder is not named like the project still
  reaches it.
- **C2**: `take --environment` records the machine whatever the case of its name. A machine not
  logged in, a release, a study, a pruning CR, the stack and a QA order are refused, nothing recorded.
- **C3**: in the brief fetched on the second machine, for the CR Driver and each worker role, every
  path is that machine's and none is the main one's. `rules` names files that exist there.
- **C4**: the CR's files arrive, `STATUS.md` included. A changed specification is said. `work/` and a
  changed `evidence/` file are kept.
- **C5**: refused elsewhere as on the main machine: a dirty worktree (`gate`, `push`, `verdict`), a
  wrong branch, a head not pushed, no gate pass, a verify note at another head or lacking a point, a
  merge commit, a head off the chain.
- **C6**: one case for each row of "Reads that skip in silence today".
- **C7**: a failed fetch records nothing; a good one moves only the CR's remote-tracking branch.
- **C8**: a command from a third machine or with an old lease, a file name outside the four, a `..`
  and a link are refused, nothing recorded. With more `evidence/` than a request takes, the files
  left out are named and the command is recorded.
- **C9**: section 5: the second gate, `--stop`, and a Board that stops answering during a gate and
  during a push; each gives its text and exit code, and running it again records it.
- **C10**: no path of the second machine, and no `places`, in `formerly.json` after a drop to the
  backlog, in the closed batch's record, in `STATUS.md`, or in what the read-only key can read.
- **C11**: the three hosts' `start-driver-elsewhere` rows: T3 Code names the target environment,
  Claude Code and Copilot say they start none. The card bodies of `agents/` and
  `com.github.copilot/agents/` stay identical, and the byte figures of the briefs are updated.

In the scenario, a new unit with a second machine:

- **C12**: one CR goes from `take` to `handback ready` from there. Its events equal those of the same
  CR run on the main machine, but for the machine. After a rebase, a pass and a verdict at a pushed
  head carry as they do there; a pass at a head never pushed does not, and the text says why.
- **C13**: a move prints what stays behind and changes nothing on the first machine. After a
  hand-back in a stack batch, the main machine restacks and pushes the CR from its own worktree.
  The existing remote unit still passes, its `gate` refusal with the new words.

By hand:

- **C14**: the real run, on mediacenter (Linux), with a Foreman on T3 Code on the user's Windows
  machine and the evals' sandbox project. It uses a throwaway surface and Board at the PR's head,
  never the user's Board or running batch. Before it, the Driver asks for the user's yes, through the
  Foreman, to prepare mediacenter and to open that Board on the local network. One CR goes from
  `take` to a ready hand-back, workers included, and a Coder's write outside its folders is refused.
  No brief is copied by hand and no `git push` is typed. Times and refusals go in
  `docs/proofs/t3code.md`, with no user name or home path. If it cannot be done, the PR says
  `UNVERIFIED` and the row stays `untested`.

Gates:

- **C15**: the PR's `check` and `eval-dry-run` jobs, `just scenario (ubuntu-latest)`, and the Windows
  run of `scenario` by the batch's shape. `just mod` is not owed: `hooks/` and `types/` do not change.

## Questions for the Chief of Staff

None.
