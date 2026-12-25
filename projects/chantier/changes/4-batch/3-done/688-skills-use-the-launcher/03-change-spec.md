# The skills run the CLI through the launcher

From `intake/request.md` and `02-answers.md` (short name `launcher-skills`). For the running batch, batch-37.

## Goal

A session no longer works out by itself how to run chantier. Today each skill carries a paragraph of about 2.3 KB that explains the dev and plugin modes, and the agent applies it by reading. The launcher `skills/chantier/scripts/chantier.py`, shipped since v0.19.0, already decides the mode in code. After this change the skills call it at the session's start and use the line it prints.

The gain is first correctness: the mode comes from code, not from a reading of the rule. It is also less text at each skill load, in every project.

## Today

- The same `$CHANTIER` paragraph sits in `skills/{chantier,chief-of-staff,configure,griller,status}/SKILL.md`: five skills, not the four the request names.
- The launcher has the two modes of use this change needs, and neither has to change:
  - `--print [--project <folder>]` prints the exact `$CHANTIER` form, `--project "<folder>"` included when the project is in a planning surface. It equals the brief's `cli:` fact (`plugin_files.cli_command`).
  - `--sync [--project <folder>]` checks, names the holders and syncs only with none. It exits 0 with `in sync`, `synced`, `sync pending: held by …` or `plugin mode: no sync (only chantier's own checkout syncs)`. On an ordinary failure it gives uv's text and a non-zero code. It stops no process.
- `launch.launcher_line` and `launch.launcher_rule` give the launcher's command and its allow rule, but P10 has no row for them.

## What changes

### 1. The skills

In every `SKILL.md` that holds the `$CHANTIER` paragraph at this CR's base, one shorter paragraph replaces it, the same text in each. That is the five skills above, plus `skills/researcher/SKILL.md` if CR-676 is below this CR.

The paragraph says all of the following. The wording may be improved; the meaning may not change:

> `$CHANTIER` is the CLI. The launcher gives its form, once at the session's start: `uv run --script "<plugin root>/skills/chantier/scripts/chantier.py"`, `<plugin root>` being the real path of the folder two above this file's folder, absolute, with forward slashes, quoted, the same path as P10's rule holds. In a planning surface, add `--project "<the project's folder>"` after the flag, in both calls. (1) The steering session only, and never at a reload: run it with `--sync`. On `sync pending: held by …`, go on unsynced, read `sync-checkout.md`, and never stop a process for a sync. (2) Run it with `--print`: the line it prints is `$CHANTIER`, carried verbatim into every brief and command; another form misses the rule and meets the host's prompt. Any failure of the launcher or of `$CHANTIER`, at any call, is a stop: report its exact error (floor 4). `sync pending` is not a failure.

- **Twice per session, not at every command.** `$CHANTIER` stays the printed line, so briefs, commands and the existing P10 rules do not change.
- The agent no longer tests for `.git` or the project's name, and no skill spells out the dev or plugin form.
- A session that lost the line, after a compaction or a reload, runs `--print` again. It writes nothing.
- The rest of each skill stays. The reload sentences that keep "the `$CHANTIER` paragraph" still hold.

### 2. `skills/chantier/references/sync-checkout.md`

- Steps 1 to 4 become one call, the launcher with `--sync`, and what each result means: `in sync` and `synced` are done; `sync pending: held by …` is waited on, by trying again at each next turn but a reload; any other exit is an ordinary failure.
- The page is needed only when the sync is pending or at a later sync moment. A session whose sync is done at its start does not read it.
- These rules stay as they are: the sync moments, the eval's launch where a pending sync means the operator does not start, the 3-minute line, the offer to stop the session's own board and watcher and its conditions, never by PID, the restart after it, and what an ordinary failure means at each moment.
- The host row `name-env-holders` stays, read for the offer only. The launcher's line names a holder's PID, subcommand and project, but not the `--seat` that tells the session's own board from another's.
- After a stop on the user's yes, the page runs `--sync` again. It lists the holders itself and syncs only with none.

`references/topics/reload.md` says that a reload runs no `--sync`, and may run `--print`. The other pages that name the sync go through `help sync` and keep their text.

### 3. One new allow rule

The owner accepted it on 2026-12-24. It is written to the user's settings only on their yes, by the Chief of Staff's existing question (`help allow-rules`).

- **The rule:** `Bash(uv run --script "<plugin root>/skills/chantier/scripts/chantier.py" *)`, and its `PowerShell(…)` form, filled with the real path.
- **`commands/allow_samples.py`:** a row in the capability `batch`, for both modes, built from `launcher_line` and `launcher_rule`, and filled by `fill_rule` and `fill_sample`. `RECOMMENDED_ALLOW` follows.
- **`commands/permissions.py`:**
  - The broad rule `uv run --script * *` is now said to be replaced by this rule, in both modes, instead of "no chantier command needs it".
  - A launcher rule for another path is named stale under today's conditions: any other path in the plugin mode, a folder that no longer exists in the dev mode.
- **`references/hosts/claude-code.md`:** the row in the rules table, in the JSON block and in "Capabilities and their commands". Its risk is said plainly: the launcher runs any chantier subcommand, so the rule lets through what the `$CHANTIER` rule already does, plus the dev mode's sync.
- **`docs/proofs/claude-code.md`:** the same row, marked with what was really tried.
- **`references/topics/host-allow-broad.md`:** corrected where it speaks of the old `uv run --script` form.

**A missing rule does not stop the session.** The host asks, and the session goes on once the user accepts: two prompts at a steering session's start, one in any other. The first session after the update meets them in any case, since P10 names the rule only after the launcher has run. A refusal by the host is reported with its exact text, with no other way tried (floor 9).

The existing rules stay, the two `uv sync` ones included.

### 4. The project's rules and pages

- `AGENTS.md`, the bullet "The CLI is one Python package": it says that the skills run the launcher at a session's start, `--sync` then `--print`, and that `$CHANTIER` is the printed line. The mention of the "paragraph of about 2.3 KB in each of the four skills" goes. If `shorter-agents-md` lands first, the edit goes where that CR put the text.
- `CONTRIBUTING.md`: the places that describe how a session starts the CLI say the same.
- `docs/protective-rules.md`, row B19: its quotes from the skills follow the new text. The rule itself is unchanged.

### 5. Tests

- `test_launch_modes.py`: the skills hold one identical paragraph, which names the launcher, `--sync`, `--print`, the path rule and the stop, and spells out neither launch form. The sync phrases are asserted in `sync-checkout.md`.
- `test_cli_stop.py`, `test_plugin_files.py` (the check line quoted from the skills), `test_card_homes.py`, `test_allow_rules.py` and `test_cli_runs.py` follow the new text and the new row.
- `test_launch_modes.py` also requires "when the session's project is chantier" in `skills/chantier/SKILL.md`; that file leaves the list, the other three stay.
- No protection is dropped with a phrase: each sync rule a test held in the skills is held in `sync-checkout.md` or by `test_launcher.py`.

## Decisions kept

| From `02-answers.md` | Here |
| --- | --- |
| In batch-37, with the ten other CRs of the review | Destination above |
| Twice per session, not at every command | 1 |
| All the skills that carry the paragraph, `status` and `configure` included | 1 |
| `$CHANTIER` is the printed line; the brief's `cli:` line and the existing P10 rules do not change | 1, 3 |
| One new allow rule, on the user's yes (the owner, 2026-12-24) | 3 |
| A missing rule does not stop the session | 3 |
| One CR, which owes the long gate; advised on top of the stack | Order |

The owner answered on the allow rule and on the batch. The other details are the advisor's recommendations, applied on the owner's word "Recommandations des advisors"; no restatement of this CR was shown to them.

## Order

The advisor found no CR of the batch that edits these files. That is no longer so:

- **CR-676** (active) adds `skills/researcher/SKILL.md` with the same paragraph, and edits the router and `reload.md`. This CR goes above it.
- **`shorter-agents-md`** moves the AGENTS.md bullet that section 4 edits. Whichever comes second adapts.

## Out of scope

- Running the launcher at every command. It would add about 110 ms to each call and retire every existing rule.
- Any change to the launcher, the mode rule or the two launch forms.
- Removing the two `uv sync` rules from P10.
- The workers' cards and briefs: a worker gets `$CHANTIER` from its brief and never runs the launcher.
- Allow rules on Copilot and T3 Code, where P10 does not run.

## Evidence

Checks on a shipped file read it at the head under test.

- **C1**: Every `SKILL.md` that defines `$CHANTIER` holds the same paragraph. It names the launcher, `--sync` and `--print`, and contains neither `uvx --from` nor `uv run --no-sync --project`.
- **C2**: The size of each `SKILL.md` in bytes, before and after, in the PR. Each one is smaller by at least 1,200 bytes.
- **C3**: Dev mode, run for real: from chantier's checkout with `--project <surface>/projects/chantier`, `--print` gives the `cli:` fact of a brief of that project, character for character, and `<that line> seat` runs.
- **C4**: Plugin mode, run for real: for a project that is not chantier, `--print` gives the `uvx --from` form, equal to that project's `cli:` fact, and `--sync` prints the plugin mode's line and exits 0.
- **C5**: `sync-checkout.md` gives a next step for each result of `--sync` (in sync, synced, pending, failure) and keeps every rule listed as staying in section 2. The PR lists each rule with its line before and after.
- **C6**: P10, for each mode: with no chantier rule in the settings it names the launcher's rule with the real path; with `filled_allow()` it prints `P10 ok`; the filled rule matches both `… --sync --project "<folder>"` and `… --print`, in the Bash and PowerShell forms, and none of `PROBES`.
- **C7**: P10 names `uv run --script * *` as replaced by the launcher's rule, in both modes, and names a launcher rule of a removed folder as stale.
- **C8**: The host card's table, JSON block and capability table agree with `SAMPLES` (`test_cli_runs.py`).
- **C9**: Nothing writes the rule without the user's yes: the diff adds no write to a settings file, and `allow-rules.md` still asks first.
- **C10**: The reload texts run no `--sync`: `reload.md` and the reload sentences of the skills, quoted.
- **C11**: A new Claude Code session on the head under test starts a role with the new text and reaches its brief. The PR gives the commands it ran up to the first `$CHANTIER` one: `--print` once, and `--sync` once before it for the Chief of Staff. If no session can be started, it is said and left unproved.
- **C12**: `just check` green on Linux and Windows, and the long gate `scenario` green, with `launcher_modes` in it.

| Host and mode | What is expected | Point |
| --- | --- | --- |
| Claude Code, dev | `--print` gives the dev form; P10 names the rule | C3, C6 |
| Claude Code, plugin | `--print` gives the plugin form; P10 names the rule | C4, C6 |
| Copilot | same skill text; the user answers the host's prompt | C1 |
| T3 Code | same skill text, reached through the symlinks of `just install-t3code-skills`; the real path is typed; no rule is written | C1 |

## Questions for the Chief of Staff

1. **Who runs `--sync`?** The advisor's sentence reads "twice per session" for all the skills, but the present rule says "only the steering session syncs". This specification keeps the present rule: the Chief of Staff's session runs both calls, and a Griller, `status`, `configure` or the router runs `--print` only. Confirm, or should every dev-mode session sync at its start?
2. **Order in the stack:** confirm that this CR goes above CR-676, and say which of this CR and `shorter-agents-md` comes first.
