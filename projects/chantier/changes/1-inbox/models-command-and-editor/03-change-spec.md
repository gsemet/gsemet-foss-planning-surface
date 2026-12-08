# chantier models command and the board's model list editor

## Goal

The user reads and sets each role's model list without writing yaml by hand: with a command,
`chantier models`, and on the web board's Configuration page, where a role's models are added,
removed and reordered.

Second half of `model-lists-per-role` (CR-584, `depends.json`), which delivers the list format, the
shipped lists, the choice of a model and the read-only display of a list. This CR is stacked above
it, both in batch-34, and no release holds CR-584 without this one.

**Read the code at CR-584's head.** This specification was written while CR-584 was being coded
(main at `076a3dce`). Names it takes from CR-584's specification (the `list` field, "applies at the
next start", the removal of the `fallback` files) are read as built; where the built code differs,
the behaviour below stands.

## Decisions (02-answers.md, by point)

1. A CLI command reads and sets the model lists (model-lists-Q2).
2. This CR holds `chantier models` and the board's list editor; both CRs are in batch-34, and no
   release holds the first without this one (model-lists-Q6).
3. With no external planning surface, `models set` writes the code repository's root
   `chantier.yaml`; the user commits it; the command's write rule in `AGENTS.md` names it
   (models-Q1).
4. Scope: the command reads and sets a role's list; on the board the user adds, removes and reorders
   a role's models (models-Q2).
5. The published API stays protocol 1; an agent runs the command's write only on the user's word.

A role's lists are its `model` list and, where CR-584 gives it one, its `escalation` list: both the
command and the board cover both.

## What changes

Paths under `skills/chantier/scripts/cli/src/chantier/` unless said.

### 1. The command `chantier models`

```text
chantier models [<role>] [--host claude|copilot|t3code]
chantier models set <role> <model> [<model> ...] [--escalation] [--host <host>]
chantier models set <role> --inherit [--escalation] [--host <host>]
```

- New `commands/models.py` and `declare/models.py`, registered in `cli.py` (`_MODULES`,
  `FULL_OUTPUT`) and in `commands/registry.py` (`GROUPS`, group `session`, next to `playbook`). It
  needs no batch, seat, epoch or lease. `--host` defaults to the detected host
  (`plugin_files.detect_host`).
- Roles are read as data from the plugin's files, as `playbook` does; the CLI names no role in its
  code.

**Read** (`models`, or `models <role>`):

- A first line naming the host, then per role its `model` list in order and the layer that set it
  (`defaults`, `surface`, `surface project`, `repository`), and its `escalation` list the same way
  on a role that has one:

  ```text
  models (t3code)
  coder: claude-sonnet-5-5, gemini-4-carbon, gpt-6.1-sol (defaults)
  coder escalation: claude-opus-5-5, gemini-4-neon, gpt-6.2-astra (defaults)
  ```

- A role on the user's own agent with no model reads `(its file's)`, as `brief` does.
- It shows the configured lists, read now. It chooses no model and takes no `--offered`:
  `playbook` stays the place that shows the chosen one.
- An invalid configuration prints the problem lines and exits 2, as `playbook` does.
- It writes nothing.

**Set**:

- `set` replaces the whole list of one role on one host, in the order typed. One model is written as
  a list of one or as one value, either of which CR-584 reads the same. `--escalation` sets the
  escalation list instead of `model`. `--inherit` removes the key from the file written, so the
  weaker layers apply again; it takes no model.
- The file:
  - with an external planning surface, the project's file in the surface
    (`projects/<name>/chantier.yaml`, or the `.yml` present), the one the board writes;
  - with none, the code repository's root `chantier.yaml` (or the `.yml` present), in the main
    checkout (`repo.root`), also when typed from a worktree. The command commits nothing.
  - The file is created with the changed key only when absent. Both names present: refused, nothing
    written.
- The write keeps the file's other keys, its comments and its byte-order mark, with LF line endings,
  as the board's does (`playbook/edit_text.py`; a list is written as a block sequence), under the
  store's lock. It writes no other file.
- It checks exactly what the board's save checks, by the same function: CR-584's rules (not empty,
  each a model of that host, none twice, `inherit` alone, `escalation` only where the shipped
  defaults carry one) and the existing ones (unknown role). A refusal prints the problem lines with
  file and line and writes nothing. The literal model `default` is refused with a line naming
  `--inherit`. A problem in another layer's file neither blocks the write nor is caused by it; it is
  printed after.
- Output, short:

  ```text
  wrote <file>
  coder: gemini-4-neon, claude-opus-5-5 (surface project)
  applies at the next start
  ```

  - the list line is the one in effect after the write, with its layer;
  - when a stronger layer holds the key, one line `overridden by <path>`; no second file is edited;
  - with no surface, one line saying the file is in the code repository and is the user's to commit;
  - a start the configuration then refuses on that host (the user's own agent with a model on
    Copilot) prints its refusal line, as the board shows it;
  - the context-limit warnings are not repeated here.
- The command appends no line to `forge-journal.jsonl` and records nothing in a batch: lists are
  read live (CR-584).
- Through a profile (`chantier login`), `models` runs on the server like any command
  (`core/remote_wire.py` is not changed): `set` then writes the file on the server's machine, the
  code repository's root file included when there is no surface. A read-only profile is refused as
  today.

**The shared write.** `playbook/edit.py` (`edit_surface_file`, `_target`, `_writable`,
`_candidate`) is generalised so one function checks and writes either the surface's project file or
the repository's root file, the latter judged as the `repository` layer. The board still writes only
the surface's file: with no surface the page stays read-only, as today. The command's write in the
surface calls `check_publish(config=True)` and `store.write_config`, as the board's does; the
repository's root file is outside the store and is written directly.

### 2. The board's list editor

Read `clients/web/DESIGN.md` first and keep it true.

- Models tab (`clients/web/js/views/config.js`; the editor may live in its own `config-models.js`
  with `css/views/config-models.css`; strings in the `en` and `fr` files): each `model` cell, and
  each `escalation` cell the view allows, is an ordered list editor, a one-entry value included. It
  replaces CR-584's read-only list and the single control.
  - Each entry: its position, the model, move up, move down, remove, as plain `btn` controls with an
    `aria-label` and `title`.
  - Add: on Claude Code, a select of the catalogue's models not already listed; on T3 Code, a typed
    identifier (`<model>` or `<provider>/<model>`); on Copilot, either a catalogue model or a typed
    identifier, since CR-584 accepts any well-formed one there.
  - Editing starts from the list in effect when the project's file holds none: the first change
    writes the whole resulting list into the project's file. The cell then shows the project's own
    list, and the weaker layers' list greyed with its layer; "use the inherited value" removes the
    key.
  - Remove is disabled on the last entry: an empty list is never written.
  - The list in effect and its layer stay shown (`.eff`), as do `overridden by`, the refusal lines
    and the escalation notes. A session row (`foreman`) edits its `model` list and has no
    escalation. With no surface, every control is disabled.
- Each control sends the project's whole new list through the view's `judge` (a dry run, then
  **Save**), like the other changes of the tab. After a refused change the cell shows what the page
  still holds.
- It stays usable at phone width.

### 3. The published API (protocol 1)

`playbook/edit.py`, `board/config_api.py`, `board/api/protocol.py` where it types the arguments,
`docs/server-api.md`.

- `config.put`: for `model` and `escalation`, `value` is a text (as today), a list of one or more
  texts, or `null` to inherit. An empty list is a bad request. `agent` stays a text or `null`. The
  `fallback` change stays refused as CR-584 refuses it.
- `config.get`: beside CR-584's `list` (the list in effect), the editor reads the list each layer
  holds, the surface project's above all. If CR-584's view does not give it, add it as a new field;
  no field changes its meaning and none is removed.
- A save that changes a list anywhere (an order, a second entry) appends one `config@1` line for
  that key, `old` and `new` being the whole lists joined by ", " (`config_api._held` compares the
  list, not its first entry). The board's journal line words the list the same way. Its wording of
  when it applies stays CR-584's "applies at the next start".

### 4. Rules, cards and documentation

- `AGENTS.md`:
  - the write rule ("chantier writes only in the planning folder ...") names `models set`: the
    project's `chantier.yaml` in an external surface's project folder, and, with no surface, the
    code repository's root `chantier.yaml`, which chantier neither commits nor pushes; through a
    profile, the same file on the server's machine;
  - the CLI's scope names `models` as an exception: built on the user's answers model-lists-Q2, Q6,
    models-Q1 and Q2 (2026-12-08), with no measured cost; an agent runs `models set` only on the
    user's word;
  - the board's rules say it edits each role's model and escalation lists.
- `references/topics/config.md`: name the command; `models set` is run only on the user's word.
  Add the same limit wherever CR-584's cards send an agent to edit the lists. Keep the added text
  short; move pinned byte figures only as needed. `/chantier:configure` keeps writing by the
  agent's own file edit, as CR-584 leaves it (see the question below).
- The command's help text says it sets the user's configuration.
- `docs/agents-and-models.md` (the command, its two files, its output; that setting a list replaces
  the shipped one, so later shipped changes no longer reach that role until `--inherit`),
  `docs/web-board.md` (the editor), `docs/server-api.md`, `docs/protective-rules.md` where it lists
  what chantier writes, and `README.md` or `CONTRIBUTING.md` only where they say the lists are set
  by yaml alone.
- `clients/web/DESIGN.md`: the Models tab paragraph describes the list editor.

## Out of scope

- The list format, the shipped lists, the choice of a model, `brief`'s start block, host rows
  (CR-584).
- Editing `agent`, `effort`, `skills`, `tools`, prices or limits by command.
- Editing a single entry by command (add, remove, move): `set` gives the whole list.
- A command writing another layer than the one named above (the surface's root file, or the
  repository's file when there is a surface).
- Making the board editable without a planning surface.
- Showing the chosen model on the board or in `models`; showing or editing effort on the board.
- Checking that an identifier exists on a host or provider.
- A new protocol version.

## Evidence

- `just check` (Linux, macOS, Windows) and `just eval-dry-run` in the worktree; the pipeline's
  `just scenario (ubuntu-latest)`; the local `scenario` long gate as the project's rules ask by
  batch mode.
- Tests (`skills/chantier/scripts/cli/tests/`), few and parametrized, reading the shipped
  `config/chantier.defaults.yml` at the head under test:
  - `models` prints every shipped role of each host with its lists and layer; one role; an invalid
    configuration exits 2;
  - `set`: surface file and, with no surface, the repository's root file (created; existing comments
    and keys kept; `.yml` kept; BOM kept); `--escalation`; `--inherit`; a stronger layer's
    `overridden by`;
  - refusals, each leaving the file's bytes unchanged: unknown role, unknown model on Claude Code,
    duplicate, `inherit` in a list, `escalation` on a role without one, `default`, both file names;
  - the command table of the store (`test_store_command_table.py`): the surface write checks before
    it writes;
  - `config.put` with a list: written, dry run, empty list refused, a reorder that keeps the first
    entry still appends its `config@1` line; a text value still accepted.
- Host and default matrix, quoted from the worktree:

| Host | Shipped list | User list | `models set` accepts | Board "add" |
|---|---|---|---|---|
| Claude Code | `(defaults)` | its layer | Claude Code's models | catalogue select |
| T3 Code | three columns, `(defaults)` | its layer | `<model>`, `<provider>/<model>`, `inherit` alone | typed |
| Copilot | lists of one, `(defaults)` | its layer | catalogue or any well-formed id | select or typed |

| Planning | `models set` writes | Board |
|---|---|---|
| External surface | the surface's project file | editable, same file |
| In-project | the root `chantier.yaml`, uncommitted | read-only |

- A real run of `models`, `models set` and `models set --inherit` from the worktree, once with a
  surface and once in a throwaway in-project repository, the file's diff quoted.
- The board in a real browser on a throwaway surface: add, reorder, remove, Save and inherit on one
  role, with the file's diff, at desktop and phone width; screenshots show no username or home
  folder.
- Known gaps for the PR: `set` through a profile if not tried for real; no start on a list set this
  way if none was seen.

## Question for the Chief of Staff

1. Should `/chantier:configure` now write the lists with `chantier models set` instead of its own
   file edit? The answers do not say. As specified it is unchanged (CR-584's rule). Recommended:
   leave it; it also writes effort and context size, which the command does not.
