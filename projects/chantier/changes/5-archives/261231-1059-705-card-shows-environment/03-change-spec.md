# Show on a card the machine its change request runs on

machine: `mediacenter`, the user's Linux machine, to validate delegating to another environment

## Goal

On the batch's Kanban, the user sees at a glance which change requests run on another machine: the
card names that machine at its bottom right. A card with no machine name runs on the Board's own.

The skill also gains a T3 Code guide that takes a user through registering a new machine, built on
T3 Code's own documentation and on what the first set-up of `mediacenter` showed.

Paths below are from the root of the chantier repository. `<cli>` is
`skills/chantier/scripts/cli/src/chantier`, `<web>` is `<cli>/clients/web`, `<tests>` is
`skills/chantier/scripts/cli/tests`.

## What changes

### 1. The Board publishes the CR's machine

- `_row` in `<cli>/board/crs.py` adds one key, `environment`: the record's `CrEntry.environment`, a
  name, or `null` for a CR of the Board's machine. `take` already clears the field when the CR comes
  to the main machine, also when that machine is given by its described name (`main: yes`), so no
  other test of "elsewhere" is needed.
- The value does not depend on the CR's state: a finished CR keeps its machine's name.
- Only the name goes out: nothing of `places` (the paths on that machine).
- A CR that waits for a machine (`environment_wait`, from `take --later`) does not run there: its
  `environment` is not filled from the wait.
- `docs/server-api.md`, the `project.state` row, documents the key.

### 2. The Kanban card shows it

- `crCard` in `<web>/js/views/kanban-cards.js`: when `c.environment` is set, the card's bottom band
  shows the name as the last item of its right-aligned end (`end`, after the state icon and the
  cost). When it is not set, nothing is drawn: no word for the main machine, no empty gap. A card in
  `3-done` shows it like the others.
- The very small card of the compact view (`tiny`) does not show the machine and does not change.
- The empty `<span class="place"></span>` of the card's top row goes, with the file's header comment
  that announces it. The `.place:empty` rule of `<web>/css/widgets.css` stays: the panel's head and
  the shared item card use the class.
- The name is escaped text (the `html` helper), as the user wrote it, with a tooltip that says what
  it is. The tooltip is a new i18n key, `card.environment`, in `<web>/js/i18n/en.js` ("Runs on
  {name}") and `fr.js` ("Tourne sur {name}").
- A name may hold 64 characters: a long one is cut with an ellipsis, never wider than the card, and
  never hides the state icon or the cost. The full name stays in the tooltip.
- No new colour. `<web>/DESIGN.md` is read first and gets a short section on the machine's name
  beside "Waits on a card"; `docs/chantier-web.md` says it where it describes the Kanban's card.

### 3. The T3 Code guide to register a machine

A new topic file, `skills/chantier/references/topics/add-machine-t3code.md`, and its topic
`add-machine` in `skills/chantier/references/topics.json` (roles `chief-of-staff` and `foreman`;
trigger: the user wants to add or register a machine on T3 Code). The reading is one plain file for
every host, since only a T3 Code Foreman starts a Driver elsewhere; the text says so first.

It is written for the agent that guides the user: ordered steps, each saying where it is done (the
main machine, the new machine, the T3 Code app) and how to see that it worked. It links to T3 Code's
page for each T3 Code step instead of copying it, and adds only what chantier needs or what the first
set-up showed:

1. **T3 Code on the new machine**: install it and keep it running in the background
   (https://t3.codes/docs/install, https://t3.codes/docs/cli).
2. **Reach it**: two separate things. A machine linked to the main one shows under "Linked machines"
   on the Environments map, which lets agents delegate to it; it is not an environment of the app
   until it is added there, with the pairing link `t3 pair` prints on that machine
   (https://t3.codes/docs/remote-access).
3. **The provider**: Claude's official installer puts `claude` in `~/.local/bin`, which the PATH of
   T3 Code's background service does not hold: set the provider's binary path ("Command") in its
   settings (https://t3.codes/docs/providers-claude, https://t3.codes/docs/install).
4. **Sign-ins**: Claude and `gh` are signed in per Linux account, so with the account that runs
   T3 Code.
5. **The tools**: `uv`, `gh`, a git identity, git 2.39 or later, the chantier plugin at the Board's
   version, and the project's own build tools at the versions the project needs. For chantier's own
   repository these are `just` and `node`. A system package can be too old: `mediacenter` had node 12
   and git 2.30, and got node 24 and git 2.56 for the user's account.
6. **The project**: a clone of its code repository, known to T3 Code there.
7. **chantier**: in that clone, `chantier login <private link> --environment <name> --project <id>`.
   The guide repeats the existing warning that the connection is plain HTTP, for a trusted network
   only, by pointing to `help remote-driver`.
8. **Describe it**: its entry under `environments` in the surface's `chantier.yaml` (name, tags,
   slots; `help config`), under the same name as the login. `chantier environments` then shows it
   as logged in.

The agent never asks the user to paste a password, a token or the private link into a file or a
chat; the user types it on the new machine. The guide names no machine, address or account of the
user: `mediacenter` above is material for this specification, and the shipped text says "a machine".

Lines that lead to it:

- `skills/chantier/references/topics/remote-driver.md`, "The machine, once": one line, on T3 Code
  `help add-machine`; its list of what the machine needs gains git 2.39 or later.
- `skills/chantier/references/chief-of-staff.md`, "Rare cases": `add-machine` beside `remote-driver`.
- `docs/configuring-a-project.md`, "A Driver on another machine": git 2.39 or later and the four
  T3 Code links, so that a user reading alone finds them.

The two byte totals of `<tests>/test_help_topics.py` (`TOPICS_TOTAL`, `REFERENCES_TOTAL`) are raised
by what the text measures, with their one-line comment. The guide is kept short for that reason.

### 4. No path of the Board's machine for a Driver elsewhere

In the smoke test, a Driver on Linux ran `status` and read a `floor:` path of the Windows main
machine. The cause is `batch_line` in `<cli>/status/ready_line.py`, which prints the Board's own
`skill_dir()` whoever asks.

- When the command comes from a logged-in machine (`observation.environment()` is not `None`), the
  `batch:` line names no floor path. It says that the floor is in the reader's brief and keeps
  "after a compaction, run your brief again". On the main machine the line does not change.
- The check the user's notes ask for: every brief a CR Driver elsewhere and its workers get, and the
  `status` they run, name no path of the Board's machine: neither its clone and worktrees (what
  `test_every_path_of_a_brief_is_the_machine_s` in `<tests>/test_remote_brief.py` checks today) nor
  its plugin folder, nor the planning surface. Another such path the check finds in a brief or in
  `status` is fixed here.

### 5. `just check` passes on a machine whose git does not answer in English

On `mediacenter` (`LANG=fr_FR.UTF-8`), a full `just check` before this CR's work gave 5 failed and
5457 passed: `test_surface_init::test_the_remote_s_missing_things[unreachable]`,
`test_plansync_failing` (`git-dir-gone`, `dubious-ownership`),
`test_board_read_key::test_a_new_key_closes_nothing_but_old_links_stop_working` and
`test_release_tag::test_a_failed_commit_release_puts_the_version_back[staging]`. Git there answers
in French, which the output shows for at least three of them; the cause of the others is to be found.

- All five pass on that machine with its locale left as it is: the fix is in the repository, not in
  the machine's set-up.
- Where the CLI or `just release` reads git's output to decide something, the decision does not depend
  on git's language. This is a fault of the product too, not only of the tests.

## Decisions of the grill, and where they are

- The machine shows at the card's bottom right, only when the CR runs elsewhere: 1 and 2.
- A finished CR keeps its machine's name: 1 and 2. The compact view does not show it: 2.
- T3 Code specific text in the skill that walks the user through registering a machine, leaning on
  T3 Code's documentation and linking to it: 3.
- This CR runs on `mediacenter`, to validate delegating to another environment. If that fails, nobody
  brings it back to the main machine on their own: it stops there, and the user is asked.
- What the first set-up showed, and the prerequisites of the smoke test (node, git 2.39 or later): 3.
- A remote brief names no path of the Board's machine, and the `floor:` path fix is part of this
  CR: 4.
- The Windows `scenario` run is not waived. The steering session runs it on the main (Windows)
  machine, at the PR's head, before the CR is called ready to merge: C9.
- Allocation by machine load is out of scope.
- Destination: batch-38.

## Out of scope

- Choosing a machine by its load, or any change to how the Foreman chooses one or to the slots.
- The machine on other views (Graph, DAG, Timeline, Gantt, Time cards, Triage, the side panel).
- Installing or configuring anything on a machine for the user, and any call to T3 Code by the CLI.
- A new configuration key, written file or use of the network.

## Evidence

The checks read the shipped files at the head under test.

- **C1**: a test on the Board's rows gives `environment` for a CR taken with `--environment`, also
  once it is merged, and `null` for a CR never sent elsewhere, for one taken back to the main
  machine, and for one that only waits (`take --later`). The row holds no path of the other machine.
- **C2**: a test runs the shipped `crCard` under Node, as the `web_*.mjs` tests do. With an
  `environment`, the name is in the band's end, last, once, with its tooltip in English and in
  French, for a working and for a merged CR; without one, the card holds no machine markup and no
  empty `place`; a name with `<` and `&` is escaped; the `tiny` card never holds the name.
- **C3**: before and after captures of the batch's Kanban on the fictional demo, by
  `.agents/guidelines/screenshots.guidelines.md`, with one card elsewhere and one on the main machine.
  One capture has a 64-character name: it is cut, and the state icon and the cost are whole.
- **C4**: `chantier help add-machine` prints the guide on each of the three hosts, and
  `help --for chief-of-staff` and `help --for foreman` list it. A test checks that the shipped file
  holds the four T3 Code links, `t3 pair`, the "Command" setting, git 2.39, node and the
  `chantier login` line.
- **C5**: the guide was read against the four T3 Code pages as they are on the day of the review: each
  link opens, and each T3 Code command or setting it names is on its page. What only the set-up of
  `mediacenter` showed is listed as such in the Verifier's report.
- **C6**: a test runs `status` and every brief of `test_every_path_of_a_brief_is_the_machine_s` from
  a logged-in machine and finds no path of the main clone, its worktrees, the Board's plugin folder
  or the planning surface. It fails on the base for `status`. The main machine's `batch:` line is
  unchanged.
- **C7**: this CR's Driver ran on `mediacenter`: the batch's record names it as the CR's
  `environment` through to the hand-back, and the real Board's card for this CR shows it. The
  observation is written down with no picture, since a picture of the real Board could show private
  names.
- **C8**: `just check-changed <base>` passes on `mediacenter`, and the project's CI and long gate pass
  as `AGENTS.md` asks for a change to the CLI and the cards.
- **C9**: the long gate `scenario` passes on the main (Windows) machine at the PR's head, run by the
  steering session before the CR is called ready to merge. The CR's Driver does not owe this run.
- **C10**: a full `just check` passes on `mediacenter` at the PR's head, with its French locale
  unchanged, run there by the Verifier. This one run is owed on top of what `AGENTS.md` asks.
