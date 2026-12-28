# Detect a declared planning surface when --project is missing

From `intake/request.md`, `01-intent.md` and `02-answers.md` (D1, D2). The CR was not grilled: D1 and D2 are the Chief of Staff's defaults, taken at the owner's request on 2026-12-23. They are not the owner's answers. The PR's description says so, so that the owner reviews them there.

## Goal

A project whose instructions say "I plan in that surface" no longer gets a batch in its own repository by mistake. On 2026-12-21, markdown-okf-schema-studio's `AGENTS.md` named its surface, the Chief of Staff ran every command without `--project`, `open` created batch-01 in the repository's `.agents/changes/`, and a Foreman started on it. The surface was at batch-15.

After this CR, `open` refuses in that case and prints the command to use. `preflight` and `brief` warn earlier.

## Today

- Only the Chief of Staff reads the pointer line (`skills/chantier/references/topics/session-start-surface.md`). `docs/planning-modes.md` says "The Chief of Staff reads it, the CLI does not."
- With no `--project`, `Repo.find` (`core/repo.py`) takes the repository as in-project and never looks at the instructions.

Code paths below are relative to `skills/chantier/scripts/cli/src/chantier/`.

## What changes

### 1. Reading the declaration

One new module, `commands/declared_surface.py`, used by the three commands.

- **When it applies:** the project found is in-project (`not repo.external`). With `--project`, or in a surface with a single project, it reads nothing and prints nothing.
- **Where it reads:** the file `project_instructions(repo)` returns, in its `## chantier` section, the `- planning: <url>, projects/<name>` entry. It uses the section and entry reading that `review_steps` already has in `plugin_files.py`, moved into a shared helper, not a second parser. `review_steps` keeps its output.
- **What counts as a declaration:** an entry of the documented form, a URL then `projects/<name>`. Any other text declares nothing, and behaviour is as today.

### 2. Finding the local clone

- Candidates are the folders beside the main checkout (`repo.root.parent`) that hold `projects/<name>/`. Only those are asked for their `origin`.
- A candidate matches when `origin_of_folder` equals `normalize_origin(<url>)` (both in `core/origin.py`), so https, ssh and a trailing `.git` compare equal.
- The search is read-only and local: no fetch, no clone, no forge call, no deeper search.
- The command to print is `cli_command()` for the project found in the surface, which already ends with `--project "<folder>"` and picks the dev or plugin form.

The text ends in one of three ways:

| Matches | End of the text |
| --- | --- |
| one | `use: <cli_command> <command>` |
| several | `several local clones, choose one:` then each `--project "<folder>"` |
| none | `no local clone beside <repo.root>: clone it or find its checkout, then pass --project "<its folder>/projects/<name>"` |

The CLI never switches to the surface by itself.

### 3. `open` refuses (D1)

In `open_batch` (`commands/opening.py`), before the configuration is read and before anything is written:

- **Condition:** a surface is declared, `--project` is absent and the in-project planning folder is empty.
- **Result:** exit 2 (`EXIT_PRECONDITION`), on stderr:

  `open: this project plans in the surface <url>, projects/<name> (<instructions file>), and its own .agents/changes/ is empty: no batch is opened there; <end of the text>`

- Nothing is created or changed, `.gitignore` included: the check runs on `Repo.find(readonly=True)`, and `ensure_gitignore` runs after it.

**Empty** means that the folder is absent, or holds no CR folder in any stage from `1-inbox` to `5-archives` and no trace of a batch (`4-batch/batch.json`, a record in `5-archives/batches/`, a `.batch-number`). Files the CLI leaves by itself (`.gitignore`, `STATUS.md`, `STATUS.json`, `seat.json`, locks, journals), empty stage folders and `6-trash` do not count as content. `5-archives/batches` is not a CR folder.

### 4. The way out (D2)

An in-project planning folder that is not empty is used as today: `open` opens the batch there, with the same output. No new option is added.

### 5. `preflight` and `brief` warn (D1)

Both warn when a surface is declared and `--project` is absent. The text is:

`this project plans in the surface <url>, projects/<name> (<instructions file>), and no --project was given; <end of the text>`

- **`preflight`** (`commands/preflight.py`): one more line, `P6 warn <text>`, after the existing P6 and P7 lines. A warning does not change the exit code or the last line.
- **`brief`** (`commands/brief.py`): `warning: <text>` on stderr, for every role. Stdout and the brief file stay identical byte for byte, because the parent copies stdout as the agent's prompt and `cli.py` cuts `brief`'s stdout at 10 lines.

### 6. Card, docs and rules

- `skills/chantier/references/topics/session-start-surface.md`: `preflight` and `brief` warn when the pointer is there and `--project` is missing, and `open` refuses on an empty folder; take the `--project` they print. The existing rule for a missing surface stays.
- `docs/planning-modes.md`, "Pointing a project to its surface": replace "The Chief of Staff reads it, the CLI does not" with what the three commands do.
- `CONSTITUTION.md`, "The commands": a short section, added to the index, saying that `open`, `preflight` and `brief` read the `planning:` entry and the `origin` of the sibling folders that hold `projects/<name>/`, read-only, with no network. The `brief` section names its warning.
- `AGENTS.md` does not change: no new written file, no new use of the network.

## Decisions

- **D1** (Chief of Staff's default): sections 1, 2, 3 and 5.
- **D2** (Chief of Staff's default): section 4.

## Out of scope

- Refusing or warning in any other command (`file`, `init`, `status`, `order`, `seat`…). The backlog's `2-backlog/P2/cli-refuses-a-run-without-project-when-a` asks for that.
- Moving a batch or CRs already created in the wrong folder.
- Creating or cloning a surface, or writing the `planning:` line (`1-inbox/initialise-a-new-project-on-a-planning-s`).

## Evidence

Tests call the CLI in-process on prepared states, parametrized, in one new file, `tests/test_declared_surface.py`.

`open`:

| Declared | `--project` | In-project folder | Expected |
| --- | --- | --- | --- |
| yes | no | absent | exit 2, folder still absent |
| yes | no | only the CLI's own files and empty stages | exit 2, tree unchanged |
| yes | no | a CR folder | opens as today |
| yes | no | a closed batch's record only | opens as today |
| yes | yes | absent | opens in the surface |
| no | no | absent | opens as today |

Also proved:

1. The refusal ends correctly for one, several and no local clone. The one-clone case has an ssh `origin` and an https URL in the instructions, and the printed command, run as printed, reaches the surface's project.
2. A sibling that holds `projects/<name>/` but has another `origin` is not offered.
3. `preflight` prints the `P6 warn` line with an unchanged exit code, and prints none with `--project` or with no declaration.
4. `brief` prints the warning on stderr, with the same stdout and brief file as without the declaration.
5. The declaration reader finds the surface in this repository's own `AGENTS.md`, read at the head under test, not from a copy.
6. The existing tests of `review_steps`, `test_session_folder.py`, `test_open_empty_batch.py` and `test_brief.py` pass.

Gates: the CR changes the CLI and a card, so it owes the long gate: the `just scenario (ubuntu-latest)` job green at the PR's head, and the Windows `scenario` run that `AGENTS.md` asks for according to the batch's mode.

## Questions for the Chief of Staff

1. **Is a folder that holds CRs but never had a batch "empty"?** D1 says "empty", D2 says "with history", and this case falls between the two. The specification takes "empty" literally, so CRs filed in the repository by mistake let `open` pass, with only the warnings. Since `open <cr>` needs a CR already in that folder, the refusal then covers only an `open` with no CR. Recommended: refuse whenever the folder has no trace of a batch and no archived CR, which also catches the mistaken filing. The cost is that a project that keeps a `planning:` line but really plans in its repository could not open its first batch until it removes that line.
2. **Do `preflight` and `brief` also warn when the in-project folder has history?** The specification says yes, because D1 puts no condition on the folder for the warnings. The other reading of D2 ("used as today") is silence there.
3. **What becomes of `cli-refuses-a-run-without-project-when-a` (P2)?** It asks every command to refuse, which goes further than D1. Recommended: keep it in the backlog, with a note that this CR delivers the reading of the declaration.
