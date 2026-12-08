# chantier models command and the board's model list editor

## Goal

The user reads and sets each role's model list without writing yaml by hand: with a command,
`chantier models`, and on the web board's Configuration page, where a role's models are added,
removed and reordered.

Second half of `model-lists-per-role` (CR-584, `depends.json`), which delivers the list format, the
shipped lists, the choice of a model and the read-only display of a list. This CR is stacked above
it, both in batch-34, and no release holds CR-584 without this one.

**Read the code at CR-584's head.** This specification was written while CR-584 was being coded
(main at `076a3dce`, CR-584's worktree not committed). Names it takes from CR-584 (the `list` and
`layers` fields, `playbook/lists.py`, "applies at the next start", the removal of the `fallback`
files) are read as built; where the built code differs, the behaviour below stands.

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
6. The removal flag is `--reset`. `set <role> inherit` writes the model `inherit` (the parent's
   model); on T3 Code the board has a distinct action for it (models-Q3).
7. `models set` requires `--host`; a read uses the detected host, or shows every host when none is
   detected (models-Q4).
8. The board's editor starts from the project's own list, else the weaker layers' list, never the
   overriding one, and shows "overridden by"; `models set` writes no `config@1` journal line, and
   `AGENTS.md`'s board-only wording about that line stays; `/chantier:configure` is unchanged
   (models-Q5).

A role's lists are its `model` list and, where CR-584 gives it one, its `escalation` list: both the
command and the board cover both.

## What changes

Paths under `skills/chantier/scripts/cli/src/chantier/` unless said.

### 1. The command `chantier models`

```text
chantier models [<role>] [--host claude|copilot|t3code]
chantier models set <role> <model> [<model> ...] --host <host> [--escalation]
chantier models set <role> --reset --host <host> [--escalation]
```

- New `commands/models.py` and `declare/models.py`, registered in `cli.py` (`_MODULES`,
  `FULL_OUTPUT`) and in `commands/registry.py` (`GROUPS`, group `session`, next to `playbook`). It
  needs no batch, seat, epoch or lease.
- Roles are read as data from the plugin's files, as `playbook` does; the CLI names no role in its
  code.

**Read** (`models`, or `models <role>`):

- The host is `--host`, else the detected one (`plugin_files.detect_host`). With none detected
  (no `--host`, no `CHANTIER_HOST`, no host's environment), every host is shown, one block each,
  and nothing is refused. A `CHANTIER_HOST` naming an unknown host stays refused as today. With
  `<role>` and every host shown, a host that has no such role is left out; a role no host has is
  refused.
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
- It writes nothing, `.gitignore` files included (`Repo.find(readonly=True)` or the same effect).

**Set**:

- `--host` is required: without it the command is a usage refusal and writes nothing, even when a
  host is detected.
- `set` replaces the whole list of one role on one host, in the order typed. One model is written as
  a list of one or as one value, either of which CR-584 reads the same. `--escalation` sets the
  escalation list instead of `model`.
- `inherit` is a model like the others here: `set <role> inherit --host t3code` writes it (the
  parent's model). CR-584's checks still apply (it stands alone; Claude Code and Copilot refuse it).
- `--reset` removes the key from the file written, so the weaker layers apply again; it takes no
  model. Models and `--reset` together, or neither, is a usage refusal. When the file does not hold
  the key (or does not exist), nothing is written or created, and the output says so, then the list
  in effect.
- The file:
  - with an external planning surface, the project's file in the surface
    (`projects/<name>/chantier.yaml`, or the `.yml` present), the one the board writes;
  - with none, the code repository's root `chantier.yaml` (or the `.yml` present), in the main
    checkout (`repo.root`), also when typed from a worktree. The command commits nothing.
  - The file is created with the changed key only when absent. Both names present: refused, nothing
    written.
- With an external surface whose writer is not running, `set` is refused before anything changes,
  as the board's save is: `check_publish([], config=True)` raises the store's writer refusal
  (`store/surface.py`), exit 2, the line naming the command. With no surface there is no such check.
- The write keeps the file's other keys, their comments and its byte-order mark, with LF line
  endings, as the board's does (`playbook/edit_text.py`; a list is written as a block sequence),
  under the store's lock. It writes no other configuration file; the store's lock may create the
  planning folder and its own files.
- It checks exactly what the board's save checks, by the same function: CR-584's rules (not empty,
  each a model of that host, none twice, `inherit` alone, `escalation` only where the shipped
  defaults carry one) and the existing ones (unknown role). A refusal prints the problem lines with
  file and line and writes nothing. The literal model `default` is refused with a line naming
  `--reset`. A problem in another layer's file neither blocks the write nor is caused by it; it is
  printed after.
- Output, short:

  ```text
  wrote <file>
  coder: gemini-4-neon, claude-opus-5-5 (surface project)
  applies at the next start
  ```

  - the list line is the one in effect after the write, with its layer;
  - when a stronger layer holds the key, one line `overridden by <path>`; no second file is edited;
  - with no surface, one line saying the file is in the code repository, is the user's to commit,
    and that until it is committed the main checkout may not be fast-forwarded after a merge;
  - a start the configuration then refuses on that host (the user's own agent with a model on
    Copilot) prints its refusal line, as the board shows it;
  - the context-limit warnings are not repeated here.
- The command appends no line to `forge-journal.jsonl` (no `config@1`: the user typed it) and
  records nothing in a batch: lists are read live (CR-584).
- Through a profile (`chantier login`), `models` runs on the server like any command
  (`core/remote_wire.py` is not changed): `set` then writes the file on the server's machine, the
  code repository's root file included when there is no surface. A read-only profile is refused as
  today.

**The shared write.** `playbook/edit.py` (`edit_surface_file`, `_target`, `_writable`,
`_candidate`, `_shape`) is generalised so one function checks and writes either the surface's
project file or the repository's root file, the latter judged as the `repository` layer. The board
still writes only the surface's file: with no surface the page stays read-only, as today. The
command's write in the surface calls `check_publish(config=True)` and `store.write_config`, as the
board's does; the repository's root file is outside the store and is written directly.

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
  - **Where editing starts:** the project file's own list; when it holds none, the list the weaker
    layers give (`surface`, else `defaults`; a `default` reset there gives the shipped one). Never
    the list of a stronger layer (`repository`), even when that one is in effect. The first change
    writes the whole resulting list into the project's file. Where the weaker layers give no list
    that applies (the user's own agent with no model), the editor starts empty.
  - When a stronger layer holds the key, the cell shows `overridden by <path>`, and the list in
    effect with its layer stays shown (`.eff`), apart from the list being edited.
  - When the project's file holds a list, the weaker layers' list shows greyed with its layer, and
    **use the inherited value** removes the key.
  - **T3 Code only:** a distinct action, worded as the parent's model (not as "inherited"), writes
    the list `inherit` in place of the whole list. Adding a model to a list that is `inherit` alone
    replaces `inherit` with it (the two cannot stand together).
  - Remove is disabled on the last entry: an empty list is never written.
  - The refusal lines and the escalation notes stay shown. A session row (`foreman`) edits its
    `model` list and has no escalation. With no surface, every control is disabled.
- Each control sends the project's whole new list through the view's `judge` (a dry run, then
  **Save**), like the other changes of the tab. After a refused change the cell shows what the page
  still holds.
- It stays usable at phone width.

### 3. The published API (protocol 1)

`playbook/edit.py`, `board/config_api.py`, `board/api/protocol.py` where it types the arguments,
`docs/server-api.md`.

- `config.put`: for `model` and `escalation`, `value` is a text (as today), a list of one or more
  texts, or `null` to inherit (remove the key). The text or entry `inherit` writes the model
  `inherit`; it is not `null`. An empty list is a bad request. An entry `default` is refused like the
  text. `agent` stays a text or `null`. The `fallback` change stays refused as CR-584 refuses it.
- `config.get`: the editor reads what each layer holds from the `layers` field (a text, or the texts
  of a list of several, or `reset`) and the list in effect from `list`. No field changes its meaning
  and none is removed; a field is added only if the built view cannot give the above.
- A board save that changes a list anywhere (an order, a second entry) appends one `config@1` line
  for that key, `old` and `new` being the whole lists joined by ", " (`config_api._held` compares
  the list, not its first entry). The board's journal line words the list the same way. Its wording
  of when it applies stays CR-584's "applies at the next start".

### 4. Rules, cards and documentation

- `AGENTS.md`:
  - the write rule ("chantier writes only in the planning folder ...") names `models set`: the
    project's `chantier.yaml` in an external surface's project folder, and, with no surface, the
    code repository's root `chantier.yaml`, which chantier neither commits nor pushes; through a
    profile, the same file on the server's machine;
  - the CLI's scope names `models` as an exception: built on the user's answers model-lists-Q2, Q6
    and models-Q1 to Q5 (2026-12-08), with no measured cost; an agent runs `models set` only on the
    user's word;
  - the board's rules say it edits each role's model and escalation lists; the wording that a
    configuration save appends `config@1` stays about the board only.
- `README.md`, the write statement of "Respect the project's rules" (lines 38-41 at `076a3dce`):
  it also names `chantier models set`, and its file with no surface.
- `CONTRIBUTING.md`, the write statement of the paragraph on the CLI (lines 47-49 at `076a3dce`):
  the same; and any other sentence of these two files that says the lists are set by yaml alone.
- `references/topics/config.md`: name the command; `models set` is run only on the user's word.
  Add the same limit wherever CR-584's cards send an agent to edit the lists. Keep the added text
  short; move pinned byte figures only as needed.
- `references/concepts.md`, the list of commands whose output exceeds ten lines: add `models`.
- `references/configure.md` and `/chantier:configure` are not changed: it keeps writing by the
  agent's own file edit, as CR-584 leaves it.
- The command's help text says it sets the user's configuration.
- `docs/agents-and-models.md`: the command, `--host`, `--reset` against the model `inherit`, its two
  files, its output; that setting a list replaces the shipped one, so later shipped changes no
  longer reach that role until `--reset`; that with an external surface `set` is refused while the
  surface's writer is not running; that with no surface, until the root `chantier.yaml` is
  committed, the main checkout may not be fast-forwarded after a merge.
- `docs/web-board.md` (the editor, the T3 Code action), `docs/server-api.md`,
  `docs/protective-rules.md` where it lists what chantier writes.
- `clients/web/DESIGN.md`: the Models tab paragraph describes the list editor.

## Out of scope

- The list format, the shipped lists, the choice of a model, `brief`'s start block, host rows
  (CR-584).
- Editing `agent`, `effort`, `skills`, `tools`, prices or limits by command.
- Editing a single entry by command (add, remove, move): `set` gives the whole list.
- A command writing another layer than the one named above (the surface's root file, or the
  repository's file when there is a surface).
- Making the board editable without a planning surface.
- A `config@1` line or any journal line from `models set`.
- Any change to `/chantier:configure`.
- Showing the chosen model on the board or in `models`; showing or editing effort on the board.
- Checking that an identifier exists on a host or provider.
- A new protocol version.

## Evidence

- `just check` (Linux, macOS, Windows) and `just eval-dry-run` in the worktree; the pipeline's
  `just scenario (ubuntu-latest)`; the local `scenario` long gate as the project's rules ask by
  batch mode.
- Tests (`skills/chantier/scripts/cli/tests/`), few and parametrized, reading the shipped
  `config/chantier.defaults.yml` at the head under test:
  - `models` prints every shipped role of a host with its lists and layer; one role; no host
    detected prints every host; an invalid configuration exits 2; a read leaves the tree unchanged;
  - `set`: surface file and, with no surface, the repository's root file (created; existing comments
    and keys kept; `.yml` kept; BOM kept; the commit and fast-forward line); `--escalation`;
    `inherit` on T3 Code written as the model; `--reset` (key removed; absent key writes nothing); a
    stronger layer's `overridden by`; no `forge-journal.jsonl` line;
  - refusals, each leaving the file's bytes unchanged: `set` with no `--host`, unknown role, unknown
    model on Claude Code, duplicate, `inherit` in a list or on Claude Code, `escalation` on a role
    without one, `default` (naming `--reset`), models with `--reset`, both file names, and, with an
    external surface, the writer not running;
  - the command table of the store (`test_store_command_table.py`): the surface write checks before
    it writes;
  - `config.put` with a list: written, dry run, empty list refused, a reorder that keeps the first
    entry still appends its `config@1` line; a text value still accepted.
- Host and default matrix, quoted from the worktree:

| Host | Shipped list | User list | `models set` accepts | Board "add" |
|---|---|---|---|---|
| Claude Code | `(defaults)` | its layer | Claude Code's models | catalogue select |
| T3 Code | three columns, `(defaults)` | its layer | `<model>`, `<provider>/<model>`, `inherit` alone | typed, and the parent's model action |
| Copilot | lists of one, `(defaults)` | its layer | catalogue or any well-formed id | select or typed |

| Planning | `models set` writes | Board |
|---|---|---|
| External surface, writer running | the surface's project file | editable, same file |
| External surface, writer not running | refused, nothing | save refused, as today |
| In-project | the root `chantier.yaml`, uncommitted | read-only |

- A real run of `models`, `models set` and `models set --reset` from the worktree, once with a
  surface and once in a throwaway in-project repository, the file's diff quoted.
- The board in a real browser on a throwaway surface: add, reorder, remove, Save and "use the
  inherited value" on one role, the T3 Code parent's model action, and one role overridden by the
  repository's file, with the file's diff, at desktop and phone width; screenshots show no username
  or home folder.
- Known gaps for the PR: `set` through a profile if not tried for real; no start on a list set this
  way if none was seen.

## Questions for the Chief of Staff

None.
