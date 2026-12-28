# Set a role's models once for every project of a surface

## Goal

The owner sets a role's model list once, at the planning surface's root, and every project of the
surface follows it. Today the only command that writes a list, `chantier models set`, writes one
project's file, so a setting meant for all projects is copied into each.

## Decisions

Not grilled: there is no `02-answers.md`. The owner kept the point "Configuration à la racine" and
added the CR to the running batch. The defaults below are the spec-writer's, to be reviewed at the
PR.

- **D1.** `models set` gets a `--surface` flag that writes the surface root's `chantier.yaml`.
  Without the flag, nothing changes.
- **D2.** `/chantier:configure` asks whether a change is for this project or for all of them.
- **D3.** The board's Configuration page is unchanged: it still writes roles in the project's file.
- **D4.** The existing copies are not touched by this CR. Their removal is the owner's step, below.
- **D5.** No root `chantier.yaml` is created on the owner's surface: the copies now repeat the
  shipped defaults, so there is nothing to share there today.

## Facts read on 2026-12-24

- **What wrote the copies.** On 2026-12-22 a session's script looped over the surface's projects
  and ran `models set` in each, to move them to the 5.6 models before chantier shipped them. The
  board's Configuration page writes the same file, one project at a time.
- **A new project gets no copy.** Nothing writes a `chantier.yaml` when a project is initialised.
- **The root layer already works.** `playbook/layers.py` reads the root file, under the project's
  file and the code repository's. The planning sync already publishes it. Only a writer for the
  roles is missing: the board writes the root file for the `surface` key alone.
- **CR-660 is merged** (PR 698). Compared by value with its `config/chantier.defaults.yml`, for
  `hosts.t3code.roles`:

  | Project's file | Differs from the shipped defaults |
  | --- | --- |
  | `agentic-planning-surface`, `markdown-okf-schema-studio`, `mcp-router`, `print-family-photo` | nothing, and the file holds nothing else |
  | `okf-schema` | `coder.model` has a fourth entry, `claude-opus-5-6` |
  | `chantier` | `escalation` of `coder`, `conflict-resolver` and `debugger` is `claude-opus-5-6` alone; the file also holds `board.host: network` |

## What changes

Code paths are under `skills/chantier/scripts/cli/src/chantier/`.

### The command: `declare/models.py`, `commands/models.py`

- New form: `chantier models set <role> <model>... --host <host> --surface`, also with
  `--escalation` and `--reset`. Add it to `USAGE`, `SET_FORMS` and the option's help.
- It writes the surface root's `chantier.yaml` (`chantier.yml` when that is the one present),
  created when absent, with the checks, comment-keeping and "nothing written" case of today's
  write.
- `--surface` on a read is refused as `--reset` and `--escalation` are (exit 1).
- `--surface` for a project that plans in its own repository is refused, exit 2, nothing written:
  `models set --surface: this project plans in its own repository; it has no planning surface`.
- The planning sync must be running, as for the project's file: same refusal.
- Output: `wrote <file>` and the "nothing written" line name the root file, not the project's.
  Then come the list in effect for the current project with its layer, `overridden by <file>` when
  that project's file or the code repository's holds the same key (the strongest one is named), and
  `applies at the next start`. It neither reads nor names the other projects' overrides.

### The write: `playbook/edit_write.py`, `playbook/edit.py`

- `edit_file` takes the target: `edit.surface_target(repo)` with `--surface`, else
  `edit.command_target(repo)`. The publish check covers both surface files.
- `edit._view` reports the project's file even when the root file was written, so `Edited` carries
  the written file's path, and whether it exists, for the command to print.
- `edit._overridden` looks at the code repository's file only, and the board uses it. Keep its
  result for the board; the command finds the project layer's override from the row's `layers`.

### Cards

- `skills/chantier/references/topics/config.md`: `models set` writes one list in the project's
  file, or with `--surface` in the surface root's, for all its projects. A setting meant for every
  project goes there, never copied into each.
- `skills/chantier/references/configure.md`: with an external planning surface, ask once whether
  the changes are for this project (recommended) or for all the surface's projects. The second
  writes the surface root's `chantier.yaml`, by the same rules. The restatement already names the
  file, and step 5 already covers a stronger layer that holds the key.

### Rules and documents

- `AGENTS.md`, the "no setup" bullet: the surface's root `chantier.yaml` is also written by
  `chantier models set --surface` and, after the user's yes, by a `/chantier:configure` session.
- `CONSTITUTION.md`, "`models`": the `--surface` target, with its reason (six files written by one
  loop on 2026-12-22).
- `docs/agents-and-models.md`, "The `models` command": the flag, its file and its refusals, and how
  to drop a copy (`--reset` in the project, so the weaker layer applies again).
- `docs/protective-rules.md`, row C26, and `CONTRIBUTING.md`, the sentence naming the files
  `models set` writes.

## Out of scope

- Any `chantier.yaml` on the planning surface or in another project: none is created, edited or
  removed by this CR or its Driver.
- Editing the root's roles from the Configuration page.
- `models set` for efforts, agents, limits or timing.
- A warning about copies equal to the defaults, or a command that removes them.
- What initialising a project writes (its own inbox CR).

## The owner's step, after the merge

Once every machine that uses the surface runs a chantier with CR-660 (an older one would go back to
5.5), the copies can go. The Chief of Staff proposes it and acts only on the owner's yes:

- the four identical files: delete them;
- `okf-schema`: keep `coder.model` only, if the fourth entry is wanted;
- `chantier`: keep `board.host` and, if wanted, the three single-entry escalations. Its comment on
  the board's network access now sits inside the `debugger` entry: put it back above `board:`.

## Evidence

Tests use temporary surfaces only. The first five points extend `test_models_command.py`.

1. On a surface, `models set coder opus sonnet --host claude --surface` creates the root
   `chantier.yaml` with that list and leaves the project's file absent. It prints
   `wrote chantier.yaml` and the list with the layer `surface`. A second project of the same
   surface then reads the same list.
2. A root file that already holds `surface.slots` and a comment keeps both.
3. With the key also in the project's file, the output names that file as the override, and the
   list in effect stays the project's.
4. `--reset --surface` removes the root's key; on a key the root does not hold, nothing is written
   and the line names the root file.
5. Refusals, each leaving every file's bytes unchanged: no surface, `--surface` on a read, no
   planning sync running, an unknown model on Claude Code.
6. Where the write goes:

   | Planning | Without `--surface` | With `--surface` |
   | --- | --- | --- |
   | External surface | the project's file, as today | the root file |
   | In the repository | the repository's root file, as today | refused |

7. The existing `models set` and Configuration page tests pass unchanged.
8. The planning surface's `chantier.yaml` files are the same before and after the CR's work.
9. The checks of `AGENTS.md`: the PR's `check` and `eval-dry-run` jobs, and the long gate
   `scenario`, since the CLI and the cards change, with its Windows run as the batch's shape asks.

## Questions for the Chief of Staff

None blocks the work; each has a default above.

1. Is `--surface` still wanted, now that CR-660 has made the copies redundant (D1, D5)? Without it,
   the CR comes down to the owner's step, with no code, and the next shared setting is copied again.
2. Should the Configuration page also write roles at the root (D3)? Default: no, a later CR.
3. Does the owner want the copies removed after the merge, and the `okf-schema` and `chantier`
   differences kept?
