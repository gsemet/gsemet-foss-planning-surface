# Board pane opens on /chantier-board only; welcome lists entry points

## Goal

Today the CR board pane opens by itself when the `chantier` or `chief-of-staff` skill loads. In a
session whose folder holds no `STATUS.json` (a planning surface's project, for instance) it then
shows "No chantier status here: STATUS.json not found." The user did not ask for a pane there.

After this CR:

1. The pane opens only when the user runs the `/chantier-board` command (and the same command
   closes it, as now). Loading a skill opens nothing.
2. The first-turn welcome of every role (the router, the Chief of Staff, a Griller) ends with the
   entry points to the board, so the user knows how to open each one:
   - under Claude Code, the command that opens the pane, `/chantier-board`;
   - the surface server's address, for the user's terminal client, `chantier live`;
   - the command that prints the web board's link and its key, `chantier webui`.

Requested by the user on 2026-11-23 (answer 1); filed for batch-33 on 2026-12-01 (answer 2).

## What changes

### 1. The mod: `hooks/register.tsx`

- Remove the opening of the pane from the `skill.prompt` hook (`register.tsx`, the hook that
  today reads `PANE_SKILLS` and calls `open($)` after `next(e)`), and the `PANE_SKILLS` constant
  (`['chantier', 'chief-of-staff']`) with it. A skill load no longer places a pane, whatever the
  skill.
- Keep in that hook, unchanged, what is not the pane: it returns the prompt unchanged, and it
  records the role skills in the `roles` list (`ROLE_SKILLS` = `chantier`, `chief-of-staff`,
  `griller`), which the `session.compact` hook reads to append the reload line. The automatic
  reload after a compaction must work as today.
- Rewrite the comment above the hook (it says "gets the pane, a griller does not"): it now says the
  hook records the role and opens nothing.
- Leave the `/chantier-board` command (`COMMAND`, `command.run`, `session.start` registration)
  as is: it opens the pane when closed, closes it when shown, with the same two answers.
  Leave the pane's own views as they are, the "No chantier status here: <index> not found." view
  included: a user who runs `/chantier-board` in a folder with no `STATUS.json` still gets it,
  because they asked for the pane.
- No new hook, no new command, no setting. The pane's drawing does not change.

### 2. The welcome: the cards

The first-turn welcome is the card topic `first-turn` (`skills/chantier/references/topics/first-turn-p1.md`
and `first-turn-p2.md`, named in `topics.json`, for the roles `chief-of-staff` and `griller`),
and the router's own first message, which asks the user which role they want in this session
(`skills/chantier/SKILL.md`, first bullet). Each ends with the entry points:

- **Chief of Staff and Griller**: `first-turn-p2.md` ends with one sentence, or a short list of
  three lines, that says the entry points. The Griller "gives the same introduction", so it
  gets them through the same card; the sentence about the seat table's message stays after or
  before it, in whichever order reads best, as long as the entry points close the welcome.
- **The router**: `skills/chantier/SKILL.md`'s first bullet, where the router asks the role,
  ends the question with the same three entry points (one sentence).
- The three entry points, in the user's language when the card text is given to the user:
  1. **Under Claude Code only**: "`/chantier-board` shows or hides the board pane." On any
     other host (Copilot) this line is left out, because the pane is a Claude Code mod and
     nothing of it exists there. The card reads the host from the host rows
     (`chantier host`, `skills/chantier/references/hosts/*.json`), as the other cards do; it
     names no host in the sentence itself.
  2. **The terminal client**: "`chantier live` is the terminal client of the surface server" and
     the server's address, read from what the CLI already writes without a key: the `server`
     entry of `STATUS.json`'s `services` (its `url`; `status/write.py`, `services_view`, and
     `tests/test_status_index_services.py` pin that no key is in it). With no server running,
     the line says so and names `chantier webui` as the command that starts one. `live` itself
     finds the recorded server, so the user types `chantier live` and nothing else.
  3. **The web board**: "`chantier webui` prints the web board's link with its key and starts
     the server when none runs."
- **The private link and the key are never written in the welcome.** A welcome goes into the
  transcript, and the key must never be written there (default of the night, see below). The
  welcome therefore names the command that prints the link; the user types it. The agent does
  not run `webui` to fill the welcome in, because `webui` starts a server when none runs and
  prints the private link: running it for a welcome would start a process and write the key
  into the transcript. Nothing in the CLI changes for this (`webui`, `live`, `serve` and their
  output are untouched).
- **A card sentence only where an old one becomes false** (default of the night): add the
  entry-points sentence, and change an existing sentence only if it says the skill load opens the
  pane. At the head under test, a search of `skills/`, `agents/` and
  `com.github.copilot/agents/` for those words must find none left (the Driver does it and lists
  what it found). No other card is reworded, no topic is added, `topics.json`'s wiring is
  unchanged.
- The welcome keeps the rule it already has: it is given once per session at the first turn,
  skipped as the card says today (the user knows chantier, or their first request is `init`).
  This CR does not change that rule (see the open question below).

### 3. The docs that say the pane opens with a skill

- `docs/boards.md`, "How to open it": it says "`/chantier-board` shows or hides it. Loading the
  `chantier` or `chief-of-staff` skill opens it too (not `griller`)." Keep the first sentence,
  drop the second, and say the first-turn welcome names the command.
- `README.md` (the paragraph under the web board's picture): "open it with `/chantier-board`, or
  by loading the Chief of Staff" becomes "open it with `/chantier-board`".
- `CONTRIBUTING.md`, the mod's paragraph (item 4): it lists the hooks `skill.prompt`, which stays
  true (the hook still exists and records the role); touch it only if the Driver finds a word that
  says the hook opens the pane.
- `docs/release-notes/` and `docs/proofs/` describe past versions and past trials: not edited.

## Decisions of `02-answers.md`

- **Answer 1 (the owner, 2026-11-23).** The pane opens only on the `chantier-board` command; the
  first-turn welcome of every role (router, Chief of Staff, Griller) ends with the entry
  points: under Claude Code the command that opens the pane; the surface server's address, for
  `chantier live`; and the web board's link with its key (`chantier webui`). Done by sections 1
  and 2.
- **Answer 2 (the owner, 2026-12-01).** This CR is for batch-33, the running batch. Its
  ordering is the defaults' last sentence below.
- **Defaults taken for the night (the Chief of Staff, on the owner's "Stop les questions"):**
  1. The welcome gives the address and the command that prints the private link, never the private
     link itself. Done by section 2.
  2. A card sentence only where an old one becomes false. Done by section 2.
  3. Tests are parametrized and go in existing files (below).
  4. The pane's PR screenshot rule applies (below).
  5. This CR goes after the pane CR for merged CRs, links and stats, which edits the same pane
     file (`hooks/register.tsx`): the Chief of Staff orders it (a dependency or a stack), and
     this CR rebases on it. Nothing in this spec asks the Driver to resolve it by merging.

## Out of scope

- The pane's content, layout and folds, and its "No chantier status here" view when the user runs
  `/chantier-board` in such a folder.
- The CLI (`webui`, `live`, `serve`, `status`): no new flag, no new command, no change of output.
  A command that prints the server's address without any key is not added (the keyless `url` of
  `STATUS.json` already holds it); an addition would need a measured cost.
- Closing the pane automatically, or opening it on some other event (a batch starting, a seat).
- Hosts: no pane on Copilot is added. The router's, the Chief of Staff's and the Griller's
  welcome there lists the two other entry points.
- The Foreman's, Drivers' and workers' prompts: they have no welcome.
- Old release notes and trial proofs.

## Evidence that proves it

All at the pushed head, reading the shipped files, not copies:

1. **Hook tests**, in `hooks/register.test.tsx`, parametrized, in the existing file:
   - the two tests that expect a skill load to open the pane ("the chantier skill opens the
     pane and returns its prompt unchanged" and "the chief-of-staff skill opens the pane, the
     griller skill does not") become one parametrized test over `chantier`, `chantier:chief-of-staff`,
     `chantier:griller`, `chantier:status` and `another`: the prompt comes back unchanged and
     `w.calls.open` stays `0` for each;
   - one assertion that a role skill load still records the role: after loading `chantier:griller`,
     a compaction ends with the Griller's reload line (the existing compaction tests, which load
     skills with `$.skill.prompt`, already do this and must pass unchanged);
   - the `/chantier-board` test (opens, then closes) passes unchanged.
2. **Cards**: a parametrized test in an existing card test file (one that already reads
   `skills/chantier/references/` and `SKILL.md`, such as `test_help_topics.py` or the one that
   holds the `first-turn` topic's pins) checks, on the shipped files at the head: the
   `first-turn` topic's last reading mentions `/chantier-board`, `chantier live` and
   `chantier webui`, and so does `skills/chantier/SKILL.md`'s role question; and none of the
   shipped cards or skills says a skill load opens the pane.
3. **No key in the welcome**: the same test checks that the entry-point sentences hold no
   `?k=` and no URL with a key, and that none asks the agent to run `webui` for the welcome.
4. `just check` passes on Linux, macOS and Windows, and `just mod` passes (a change to `hooks/`
   owes it, run by the agent itself; if it cannot run, the Driver stops and says so).
5. **The pane's PR screenshot rule applies** (`AGENTS.md`, default of the night): the PR's
   Deliverables carry one screenshot of the pane from a real Claude Code session running the
   PR's head, captioned with the head's SHA (seven characters); it shows `/chantier-board`
   opening the pane in a session where no skill was loaded for it. Until it is there, the
   PR's Known gaps names it ("no screenshot of the pane from a real session"), and the
   Chief of Staff asks the user for one. No image shows the user name or the home folder
   (floor 8).
6. The change under `hooks/` and the cards needs no `just eval-dry-run` (that is for the CLI's
   `src/` and the eval kit), and no long gate (`scenario`) beyond what `just check` covers; the
   Driver says so in the PR if the head touches nothing else.

## Open questions for the Chief of Staff

1. **Source of the address in the welcome.** The spec reads it from `STATUS.json`'s
   `services.server.url`. That file exists only in a folder with a planning folder; before
   `init`, or in a folder with none, the welcome has no address and says no server runs. Is that
   the answer, or does the owner want a keyless command that prints the address anywhere?
2. **The welcome's skip rule.** The entry points are part of the first-turn welcome, which is
   skipped when the user knows chantier or their first request is `init`. Should the entry points
   still be given in those two cases (a line at the end of the reply), or follow the welcome?
   The spec follows the welcome and changes nothing of the rule.
3. **Claude Code on T3 Code.** The pane is a Claude Code mod. Is the `/chantier-board` line also
   for a session on the T3 Code host, which runs the Claude Code harness (see
   `skills/chantier/references/hosts/t3code.json`), or for the `claude` host row only? The spec
   says "the host row of Claude Code" and leaves T3 Code out until answered.
4. **The router's welcome.** The router has no welcome card today, only the question that asks
   for the role. The spec ends that question with the entry points. If the owner wants the full
   introduction at the router too, that is a larger change and a question to the owner, not a decision
   here.
