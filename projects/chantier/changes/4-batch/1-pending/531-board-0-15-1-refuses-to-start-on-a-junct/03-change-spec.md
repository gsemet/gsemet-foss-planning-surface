# A link in a CR folder never stops the board; done removes links

Code read: `main` at `5776b305` (chantier 0.15.1). Short forms: `src/` is
`skills/chantier/scripts/cli/src/chantier/`; `tests/` is `skills/chantier/scripts/cli/tests/`.
Windows is the case that failed; the rules below hold for a symlink and for a junction, on every
system. Issue: none. Destination: running batch batch-33. This CR also carries the junction half of
the inbox item `watcher-ends-after-2-h-with-no-event-don` (answer 1); that item's watcher half is
not here.

## Goal

The owner's words (answer 1, 2026-12-01): a junction or link in a CR's work folder never stops the
board from starting. The scan ignores a link that leaves the folder; writes keep their refusal.
Cleaning links at the move of a CR to done is part of this CR.

What happened (seen 2026-11-23, 0.15.1): `chantier serve` exited at start with
`error: path must be inside the planning folder: 4-batch/3-done/<cr>/work/scratch/b/node_modules`.
That path is a Windows junction, made by a Driver of another project of the same surface
(batch-09, CR-469), to the project's `node_modules`. The 0.15.0 board ran with it for a day. The
board stayed down until the junction was removed by hand.

## Cause, found at `5776b305`

- The board's fingerprint (`board/fingerprint.py`, `_deep`) walks the stage folders with
  `store.walk` and then calls `store.stat` on every entry. `FolderStore.walk`
  (`store/folder.py`) is `os.walk`, which on Windows does not treat a junction as a link: the
  junction is listed among the folders and entered. Its docstring ("A symlinked folder is listed,
  never entered") is true of a symlink only.
- `FolderStore._r` (every read: `stat`, `exists`, `is_file`, `is_dir`, `read_*`, `listdir`,
  `glob`, `walk`) sees the link (an `lstat` with the symlink or reparse-point bit) and hands the
  path to `_p`, whose `guard` resolves it and raises `ChantierError: path must be inside the
  planning folder` when it resolves outside the root. `stat` catches only `OSError`, so the
  refusal climbs to `serve`'s start. Any scan of the surface that meets such a link dies the same
  way (the board's state, its file tree `board/files.py:_listed`, `count_files`, `layout_check`,
  `links.py`, the index's file counts).
- A second hazard, same cause, found on the way: the Griller's own folder scan
  (`board/griller_files.py`, `listing` and the cleanup that follows) uses a bare `os.walk` and
  `Path.stat`; it enters a junction, lists the target's files as the CR's, and its cleanup may
  `unlink` files and `rmdir` folders through the link, inside the link's target.

## What changes

### 1. Reads and scans skip a link that leaves the folder, silently

A link here is a symlink (file or folder) or a Windows junction or other reparse point (the test
`_r` already uses: `S_ISLNK`, or `st_file_attributes & FILE_ATTRIBUTE_REPARSE_POINT`). A link
leaves the folder when its resolved target is not inside the planning folder's resolved root (a
dangling junction's resolved path is outside, so it leaves). Rules, one for all reads:

- `FolderStore` (`store/folder.py`; `SurfaceStore` in `store/surface.py` inherits it): a read of a
  rel that is, or goes through, a link that leaves the folder answers as an absent path, the
  answer the store already gives for a missing one: `exists`, `is_file`, `is_dir` are false, `stat`
  is `None`, `read_text`, `read_bytes`, `listdir`, `glob` raise `FileNotFoundError` (the `PlanStore`
  protocol's own missing-path error, `store/base.py`), `walk` yields nothing for that rel. No
  refusal, no message.
- `listdir`, `glob` and `walk` leave out of their lists an entry that is a link leaving the folder
  (a file symlink too). `walk` never enters a link folder, whether it leaves the folder or not: a
  junction is treated as a symlink is (listed when it stays inside the root, never entered), so the
  walk costs no tree it does not own (a `node_modules` is never walked). Its docstring says so.
- A link that stays inside the folder, and every plain path, behave as today. A rel that is not
  plain (`..`, an absolute path, a drive, NUL, a backslash) keeps today's refusal on every
  method, read included: only a link leaving the folder turns from a refusal into "absent".
- The cost of a read pass does not grow: the board refreshes on every file change, and `_r` was
  made cheap on purpose (one `lstat` per component, a folder checked once per `reading()` pass).
  A plain entry costs no call it did not cost; only an entry that is a link pays one resolve.
  Where the code needs "is this entry a link" in more than one module, it is one small helper in
  `core/files.py` (next to `inside` and `rel_in`), not a copy per module.

### 2. Writes keep the refusal

`write_text`, `write_json`, `write_bytes`, `make_folder`, `move`, `remove`, `published`,
`check_publish` and the lock keep `_p` and `guard` unchanged: a path that resolves outside the
folder, a link out included, raises `path must be inside the planning folder: <path>`
(`EXIT_USAGE`). The one new write is the link cleanup of section 4, which acts on a link entry
and never on its target.

### 3. The Griller's folder scan skips links

`board/griller_files.py` (`listing`, and the loop that `rmdir`s empty folders): neither lists nor
enters a link folder, and neither lists a file symlink that leaves the folder. It uses the same
helper as section 1. Nothing under a link, in or out of the folder, is ever listed, unlinked or
`rmdir`ed through the link. (`tests/test_store_reads.py` exempts this module's direct reads; the
exemption stays true.)

### 4. The move of a CR to done removes its links

- `lifecycle/stages.py`: `done_cr` (merged, or a release CR released) and `abandoned_cr` (an
  abandoned release goes to `3-done` too) remove every link in the CR's folder, at any depth
  (`work/scratch/<x>/node_modules` is the case), as part of the move: after `relocate`, in the
  folder's new place, so the rename is never held by a link. A CR that already left stays as
  today (`moving` false) and its folder is not cleaned: only the call that records the move
  removes links, so a link made after the move is never removed (the reads of section 1 already
  keep the board up). The whole CR folder, not only `work/`, one rule: no link outlives the move
  (the spec-critic's Q5, answered for the owner).
- What is removed is the link itself, never its target: an `os.unlink` or `os.rmdir` of the entry
  (never `shutil.rmtree`, never a walk into the link). A junction, a directory symlink and a file
  symlink each go by the call that removes that kind of entry on Windows and on POSIX. The target
  keeps every file, including a `node_modules` it holds.
- The folder is found by a scan that never enters a link (section 1's `walk`, which already lists
  a link without entering it). Because `FolderStore.remove` and `_p` refuse a link that leaves the
  folder, the removal is a new `PlanStore` method on the link entry (name left to the Driver, for
  instance `remove_links(rel)`), guarded by the entry's own place: its parent resolves inside the
  root and the entry is a link; it refuses a regular file or folder, and it is a write like the
  others (`_p`-style refusal for a rel outside the folder, the lock not required beyond what the
  `done` move already holds). The `PlanStore` protocol in `store/base.py` gains the method; both
  stores (`FolderStore`, and `SurfaceStore` through it) have it, and `tests/test_store_command_table.py`
  / `tests/test_store_reads.py` (the structure tests) stay true.
- A removal that the OS refuses (a held junction) does not undo or block the merge record: the
  command prints one line naming the link and the OS's error, and goes on. The line is shown on
  all three paths that reach the move: `order merged` (`commands/driver.py`, `done_cr`), the
  release record (`rails_release.py`, `done_cr`) and `order abandon` (`commands/orders_abandon.py`,
  `abandoned_cr`) (the critic's Q4, answered for the owner). The functions report the failed link
  to their caller, which prints the line; how is the Driver's.
- `trash_cr` (dropped) and `close`'s move to `5-archives` are out of scope: the request names done.

### 5. Texts

No card, `AGENTS.md` rule or doc sentence says that a link out is refused, so none becomes false;
none is edited. The code's own texts that become false are fixed: `store/base.py`'s `PlanStore`
docstring ("only a path outside the root raises the store's refusal") and `guard`'s ("a symlink
out"), `store/folder.py`'s `_r` and `walk` docstrings, and `core/files.py`'s `inside` docstring
("symlinks out refused": `inside` is unchanged, it still returns `None` for a link out, which the
board's file endpoint answers as `404`).

## Decisions of the answers

1. A junction or link in a CR's work folder never stops the board from starting (answer 1).
2. The scan ignores a link that leaves the folder; writes keep their refusal (answer 1; defaults).
3. The watcher item's link cleanup (junction half) is part of this CR (answer 1): section 4.
4. Reads and scans skip a link that leaves the folder, silently (defaults): sections 1 and 3.
5. The move of a CR to done removes links, the link itself, never its target (defaults): section 4;
   every link in the CR folder, one rule; only the recording call cleans (critic Q3, Q5); the
   one-line report of a refused removal on all three paths (critic Q4).
6. Tests use a symlink, and a junction on Windows where one can be made, skipped otherwise
   (defaults): see Evidence.
7. No board restart on a branch build (defaults): the proof below starts no board, and the CR
   restarts none; the owner's restart onto the merged build is a later, separate step.
8. General rules of the batch's stack: a card sentence only where an old one becomes false (none
   does); an `AGENTS.md` edit only where a rule becomes false (none does); tests parametrized in
   existing files within the 30 s allowance of `just test`; a cause that stays unfound after a
   time-boxed look is said in Known gaps and the rest ships (the cause here is found).

## Out of scope

- The watcher's 2 h end and its slow heartbeat (the other half of `watcher-ends-after-2-h-...`).
- The surface server's file-notification watch (`board/watch_files.py`) and the writer's git
  commands: `work/scratch/` is already ignored by the surface's `.gitignore`; no change.
- Links of `trash`, `5-archives` and any folder other than the CR's own at the move.
- A new card, a new CLI command or a new flag; no change to the web client.
- Restarting the board (answer 7); a fix for the junction a Driver makes (the Driver's own
  `node_modules` junction stays allowed; only chantier's reading and its done cleanup change).

## Evidence that proves it

All in existing files, parametrized, each skipped with the files' own `link_folder` skip when the
OS lets the test make no link (a junction on Windows through `mklink /J` where a symlink is
refused):

- `tests/test_store_conformance.py` (run on both stores): rewrite
  `test_a_symlinked_folder_leaf_out_of_the_root_is_refused` into two parts, one parametrized over
  the read methods and the rels `leaf`, `a/leaf`, `leaf/secret.md`, `a/leaf/secret.md` (absent:
  false, `None`, `FileNotFoundError`, an empty walk, no `ChantierError`), one over the write
  methods on the same rels (still `must be inside the planning folder`, `EXIT_USAGE`, and the
  outside folder untouched). Rewrite the last lines of
  `test_a_reading_pass_checks_again_in_the_next_pass` the same way (`listdir("a")` on a link out
  raises `FileNotFoundError` in the next pass). `test_every_method_refuses_a_path_outside_the_root`
  stays as it is: `..`, absolute, drive and NUL keep the refusal on reads.
- The same file: `walk` and `listdir` of a folder holding a link out to a folder, a link that
  stays inside, a dangling link (a junction on Windows whose target was removed) and a plain
  folder: the link out and the dangling link are absent from both lists, the link inside is listed
  and not entered, the plain entries are unchanged; a junction to a folder holding a thousand
  names is never walked (count the entries `walk` yields).
- The file-symlink case is its own test, apart from the folder cases: a file symlink that leaves
  the folder is absent from `listdir`, `walk` and `glob`, and a read of it answers absent. It is
  skipped where the OS lets the test make no file symlink (Windows without the symlink
  privilege: a junction is a folder link only); the folder cases above still run there through a
  junction (`link_folder`). The file case needs a small `link_file` helper beside `link_folder`
  in `tests/test_store_conformance.py`, with that skip.
- The board's state: one case in the existing board test that builds a state or a fingerprint
  (`tests/test_board_prs.py` builds the context; the Driver picks the file that already holds a
  `fingerprint(` call): a surface with a link out under `4-batch/3-done/<cr>/work/scratch/b/`
  gives a fingerprint and a state, with no error, and the same fingerprint as without the link;
  the same with a dangling link (a junction whose target was removed) in that place. This is the
  report's case, stated as a test; no board is started.
- The Griller's scan: a case in `tests/test_board_griller.py` (or the file that covers
  `griller_files`): `listing` and the cleanup, on a folder holding a link out to a folder with
  files, list none of the target's files, unlink and `rmdir` nothing in the target.
- The move: a case in `tests/test_batch_end.py` (or the file that covers `done_cr`): a CR with
  `work/scratch/b/node_modules` linked to a folder holding a file; `order merged` moves it to
  `3-done`; the link is gone from the new folder, the target and its file are intact, a regular
  file and folder next to the link are intact; a CR with no link moves as before; a CR already in
  `3-done` with a link made after the move keeps that link (the call cleans nothing); a failing
  removal (monkeypatched to raise `PermissionError`) leaves the merge recorded and prints the one
  line, on each of the three paths (`order merged`, the release record, `order abandon`).
- `just check` passes on Linux, macOS and Windows; `just test` stays within its allowance. The
  change is under the CLI's `src/`, so the Driver also runs `just eval-dry-run` in the worktree
  before the first push (AGENTS.md). The long gate `scenario` is owed (a CLI change); its Windows
  run is the Driver's before "ready to merge".

## Known gaps

- No real board is restarted on a branch build (answer 7): the report's start failure is proved by
  the fingerprint and state tests, not by `serve`. The owner restarts the board on the merged
  build and confirms it starts on the batch-09 junction, if one still stands.
- The web client's pane was not changed; no screenshot is owed.

## Questions for the Chief of Staff

One point is still open; it took the default of the owner's night rules and does not block the
Driver. The spec-critic's questions 3, 4 and 5 were answered by the Chief of Staff for the owner
(02-answers.md) and are in the text above.

1. A content read of a named path through a link out (`read_text` of `leaf/secret.md`) answers
   "absent" like every read, by the defaults' "reads skip". It could keep the refusal, since it
   names a path and does not scan. Taken: absent, one rule.
