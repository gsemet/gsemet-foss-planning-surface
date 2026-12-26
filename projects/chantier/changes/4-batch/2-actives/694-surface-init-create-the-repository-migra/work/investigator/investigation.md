# CR-694 investigation
Smallest change: `commands/surface_init.py` `_left` (creation lines, migrate line); new `commands/migrate.py` (declared in `declare/intake.py`, `registry.GROUPS`, `cli.FULL_OUTPUT`, refusal in `clients/remote.py`); cards, docs, CONSTITUTION, two byte totals.
Questions for the user: open: none (both spec questions are answered at the end of 02-answers.md).
R1 State files are left out at the planning root and `4-batch/` only, never inside a CR folder.
R2 A dry run can write: the lifecycle lock and `check_publish` have side effects.
R3 Deleting the source on Windows: own lock file, read-only `.git` objects, held cwd.
R4 Links: the store's listing hides a link that leaves the folder; `.agents/changes` may itself be one.
R5 Rollback and conflicts: the target already holds local files.
R6 Board and watcher liveness is read in the clone's git folder, not the surface's.
R7 Moved content can block the surface's planning sync (nested repository, long path).
R8 "Holds a CR" must count `6-trash`; the existing helper does not.
R9 Card totals have 50 bytes (topics) and 799 bytes (references) of headroom.

Paths are under `skills/chantier/scripts/cli/src/chantier/` unless they start at the repository root. Nothing was run but reads and `gh repo create --help`.

## Files and entry points

### init (CR-679)
- `commands/surface_init.py` `_left` (about line 250). The `url is None` branch prints `left: no remote: ...` and, when the clone is absent, `edit repo: and worktrees: in ...`. Creation lines go inside `not clone.exists()`, in order: `gh repo create <name> --private --add-readme`, the `glab` form, `git clone <URL it printed> "<clone>"`, `init` again with `--remote`. An existing path gets no creation line (C2).
- The migrate line (C4) goes in the same function: surface project empty, clone's `.agents/changes/` holds a CR or a batch record. An unreadable or non-git clone must not fail `init`.
- `_proposals(repo)` already builds the `- planning:` line that migrate's `Declaration:` line reuses; `commands/declared_surface.declaration` reads what the instructions say.

### migrate (new)
- `declare/intake.py` (beside `init`, about line 25): `add_command(..., "migrate", "chantier.commands.migrate:migrate", ..., NO_BATCH)`, `--yes`.
- `commands/registry.py` `GROUPS`, `session` group (line 136); `test_command_folds.py` fails without it.
- `cli.py` `FULL_OUTPUT` (line 64), else the output is cut at 10 lines.
- `clients/remote.py` `_not_forwarded` (about line 314) with a text constant beside `GATE` and `PUSH`: refuse `migrate` for any profile, with or without an environment. Do not add it to `NEVER_REMOTE` (that runs it locally without a word).

### Refusals, and what already answers each
| Refusal | Reuse |
|---|---|
| batch running or paused | `Repo.batch_folders` / `open_batches` / `paused_batches` (`core/repo.py` 346-389) on the source |
| CR folder left under `4-batch/` | `lifecycle/stages.cr_folders` (stages pending, actives, done); name the folder |
| target has a CR or a batch trace | `declared_surface._empty` plus `6-trash` (R8) |
| file already in target | compare the planned relative paths (R5) |
| no `--project`, no project folder, no clone, nothing to move | `repo.external`; `Repo.find` without `new_project`; `Repo.missing_clone` |
| clone or surface is a linked worktree | `repo.session_checkout(path).linked`, as `surface_init._check_target` |
| planning sync off | `plansync/lines.refused(git_dir)` and `lines.refusal("migrate", git_dir)`; no `--unpublished` |
| live Board of the clone | `forge/state.live_entry(clone_git_dir, state.BOARD)` |
| watcher of the clone | `forge/lock.watchers(clone_git_dir, <clone folder name>, seatless=True)` |
| spec being written | `lifecycle/stages.specifying_markers(source_repo)` |
| profile | `clients/remote.py`, above |

The source repo is the in-project one: `Repo.find` on the clone's path with no project. Locks: `changes_lock(repo)` = `repo.store.lock()`, for both. The planning sync takes every surface project's lock from `git add` to the commit (`plansync/surface.py` `_locked`), so holding the target's lock keeps a half-copied plan out of a commit.

### Cards, docs, tests
- `skills/chantier/references/init.md`: the surface paragraph of section 1 (line 9), and section 5.1.
- `skills/chantier/references/topics/session-start-surface.md`: a bullet (pointer line with CRs still in `.agents/changes/` leads to `migrate`).
- `skills/chantier/roles.yaml`: `migrate` in the Chief of Staff's `commands`.
- `CONSTITUTION.md`: "The commands", a new `### migrate` after `### init` (about line 799) and its index entry (about line 51); `init`'s section says the creation commands are only printed; "No setup, the files written and the network" ("chantier writes only in the planning folder") gains the deletion of the clone's `.agents/changes/`. `git ls-files` is a read: no git exception.
- `docs/planning-modes.md` ("Setting one up", line 198, and a section on moving), `docs/use-cases.md` (`chantier init`, about line 53).
- `skills/chantier/scripts/cli/tests/test_help_topics.py`: `TOPICS_TOTAL` 396,100 (measured 396,050), `REFERENCES_TOTAL` 749,800 (measured 749,001), each raise with its comment line.
- `tests/test_brief_bytes.py`: no change expected (neither card is a role's brief; that the brief does not print `commands` was checked by search only). `just check-changed` selects both byte tests, since `references/*` and `roles.yaml` are `BYTE_SOURCES`.
- `tests/test_surface_init.py` (about lines 182-184) asserts today's two `left:` lines; new `tests/test_migrate.py`. `test_store_reads.py` does not scan `commands/migrate.py`.

## Risks

### R1 State files are left out at the root only
`STATUS.json`/`STATUS.md` inside an archived or ready CR folder belong to that folder ("moved whole"). Match the not-moved names against the root and `4-batch/`, not by basename anywhere. `.batch-number` and `issues.json` are in `core/files.IGNORED` yet must move, so `IGNORED` is not the exclusion list. The spec does not name `4-batch/events.jsonl` and `4-batch/brief.md`, which are machine state and may remain after a close: treat them as not moved, or "unknown file" moves them.

### R2 A dry run can write
`store.lock()` creates the folder, writes `.gitignore` and `.lifecycle.lock`: take no lock without `--yes`. `check_publish` marks the sync's "written" flag and adds a `not pushed yet` note: a dry run asks `lines.refused` instead. Every refusal is decided before the first lock; re-check under the locks before copying. C5 and C8-C10 compare a fingerprint of both repositories.

### R3 Deleting the source on Windows
The source's own `.lifecycle.lock` is open while held: copy under the lock, then release (or remove it last). A `.git` folder under a CR's `work/` has read-only objects that `shutil.rmtree` cannot delete: clear the attribute and retry. A shell or editor inside `.agents/changes/` blocks the removal: that is C11's "name what remains" path, never "complete".

### R4 Links
`FolderStore.listdir`/`walk` omit a link that leaves the folder, and `links(rel)` only looks below `rel`: enumerate with `os.scandir` and `core/files.entry_is_link`, and remove the entry with `remove_link` before any recursive delete, or the target is at risk. If `.agents/changes/` itself (or a stage folder) is a link, do not follow it: refuse the root case by name, and name the stage case in the link line.

### R5 Rollback and conflicts
The target holds `init`'s `.gitignore` and stage folders, and after a session or Board on the surface `.lifecycle.lock`, `seat.json`, journals, `arrivals-told.json`: none is a conflict, and the source's copies of these are not moved. Rollback removes only the paths this run created. Copy bytes (no rename needed, so another drive works), keep empty folders, and keep modification times (`core/review_copies.py` picks by mtime).

### R6 Board and watcher liveness
The clone's git common folder holds its `board.json` and `watch-<project>/` locks; the surface's own Board must stay up (planning sync). `project_name` of an in-project repo is the clone folder's name. A stale entry is filtered by `live_entry`. The refusal names the PID or address and the way out (Ctrl-C or the page's stop; an idle watcher-started Board stops after 30 minutes); migrate stops nothing.

### R7 Moved content and the planning sync
A nested git repository in a CR folder outside the ignored `work/scratch/` blocks the sync for every project of the surface, and `projects/<name>/changes/` paths are longer than the source's. Name a nested `.git` in the dry run (spec silent; a refusal would be a new row), and let a copy error roll back.

### R8 "Holds a CR" counts the trash
`declared_surface._empty` leaves `6-trash` out, on purpose for `open`. C4, the target refusal (C9) and the source "nothing to move" check must count it. With batch records and no CR the migrate line should not read `0 CRs`.

### R9 Card totals
See "Cards, docs, tests". CR-694 is in a stack: a rebase below may change the measured totals; set them from the failing test's figure at the head.

## Evidence plan

Kind of change: CLI behaviour and the cards/docs that describe it. Before: on the base, `init` prints only the two `left:` lines and `migrate` is not a command. After: command output and file fingerprints at the head. No screenshot (output is not coloured; no page or diagram changes), so the PR says nothing about screenshots. In-process tests on temporary repositories, parametrized; no network, no real forge. Kept outputs have the temporary root replaced by `<tmp>` (it holds the username on Windows).

| Point | Shown by |
|---|---|
| C1 | test: no remote, nothing at path; exact lines in order, real clone path; a spy shows no `gh`, `glab` or `git clone` run |
| C2 | test: repo at path without origin, and with a remote: no creation line, CR-679's output unchanged |
| C3 | `gh repo create --help` kept beside the printed line (read today: `--private` and `--add-readme` are listed); nothing is created |
| C4 | test, parametrized: clone with CRs and empty project (line with exact command); project with a CR (also trash only); clone with neither |
| C5 | test: dry run output lists moves and deletions; fingerprint of both repositories equal, lock and `.gitignore` files included |
| C6 | test: every stage, trash, batch records, `restored.json`, `.batch-number`, `issues.json`, unknown file, a CR's `STATUS.json`; byte comparison by relative path; source gone; root state files absent |
| C7 | test: `validate` errors before and after; `next_cr_number` and `next_batch_number` equal |
| C8 | test: running, paused (refused, fingerprint equal), then closed (passes) |
| C9 | test: target CR in inbox, archives, trash refuses; a freshly initialised target passes |
| C10 | test, one parameter per other refusal row: exit code, way-out text, fingerprint |
| C11 | test: copy made to fail midway (source identical, no CR in target, rerun passes); deletion made to fail (plan whole in target, remaining paths named, no success line) |
| C12 | test: rename made to raise; a junction (Windows) or symlink in a CR folder is named and its target untouched; also a link leaving the folder at the root |
| C13 | test: tracked and ignored variants; `HEAD`, branch list and index of the clone unchanged by the command |
| C14 | one real run with the worktree's CLI: temporary bare remote, clone of it, temporary surface with its own bare remote and `CHANTIER_CONFIG_HOME` in the temporary folder; its Board on `--port 0`, stopped by its own process handle; `migrate`, `migrate --yes`, removal committed on a branch, merged and pushed to the temporary remote, `git pull --ff-only`; keep the outputs and the final `git status` and listing. Never the owner's repositories or running Board |
| C15 | read `init.md`, `session-start-surface.md` and both CONSTITUTION places at the head against the outputs of C1, C4, C5 and C6 |

Cannot be shown: a real repository creation (needs the owner's yes), the `glab` command (`glab` not installed: the PR says it was not run), a real second drive (simulated). Gates (the Driver's): `just scenario (ubuntu-latest)` at the PR head, and the local Windows scenario if this CR tops its stack.
