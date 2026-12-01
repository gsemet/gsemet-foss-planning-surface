# CR-531 verification

Head: 9e738ecdbb01513e82550265a699b3cd66d94c7c

Machine: Windows 11, Python via `uv run --no-sync --project <worktree>`; symlinks and `mklink /J`
junctions both made for real (no link case skipped; only the `dedicated-branch` backend is
skipped, "a later CR").

Where the probe ran, and why: the live board (server.json: pid 15260, 0.15.1, source = the main
checkout at the pre-fix code) deep-walks `4-batch/`, the CR folder included. A link in the CR's
`work/scratch` would expose that running board to the very bug this CR fixes. So the scratch copy
of the planning folder (`git init`'d surface, the live project's `changes/` copied without any
`scratch/` folder, archives and trash shallow) and its link targets lived in an untracked
`.verify-probe/` folder of the worktree (a `writes:` path), removed at the end (links removed
first with `remove_link`, then the folder; `git status --short` empty after). No board started; the
live planning folder was only read (copied), and this note and `work/verifier/evidence/` written.
Probe scripts and outputs: `work/verifier/evidence/probe{,2,3}.py`, `probe{1,2,3}.out.txt` (home
folder replaced by `~`).

## Claim 1: reads and scans skip a link that leaves the folder; the board's fingerprint and state run

SHA 9e738ec. Command: `uv run --no-sync --project . python .verify-probe/probe.py` (scratch copy;
under `4-batch/3-done/527-long-gate-after-any-cr-leaves/work/scratch/b/`: a junction `node_modules`
to a 1000-file folder outside, a folder symlink `sym_out` out, a junction `dangling` whose target
was then removed, a file symlink `file_out.js` out, a junction `in_link` to `inner/` inside).
Output (excerpt, `evidence/probe1.out.txt`):

```text
fingerprint with links: OK, no error
project_state: OK, batch: batch-33
walk:
   4-batch/3-done/527-.../work/scratch/b ['in_link', 'inner'] ['keep.md']
   4-batch/3-done/527-.../work/scratch/b/inner [] ['t.md']
listdir: ['in_link', 'inner', 'keep.md']
glob *: ['in_link', 'inner', 'keep.md']
read node_modules: exists/is_dir/is_file/stat/glob/walk=[False, False, False, None, [], []] read_text/read_bytes/listdir=['FileNotFoundError', 'FileNotFoundError', 'FileNotFoundError']
(same line for sym_out, dangling, file_out.js, node_modules/n1.js, sym_out/pkg/index.js)
in_link listed, read through: True t
outside big count: 1000 nm file: x
```

The link inside is listed and never entered (no `b/in_link` row in the walk); the 1000-file target
is never walked; no `ChantierError` on any read.

Fingerprint equality, SHA 9e738ec, `probe2.py` (links out only: junction, folder symlink, dangling
junction, file symlink, in `528-.../work/scratch/b/`):

```text
equal as is: False | folder b own size 0 -> 0 mtime moved: True
b own stat after restoring mtime: 0 True
equal with folder b's own time restored: True
project_state OK, batch batch-33
```

Why "as is" differs: adding the four link entries moves folder `b`'s own modification time (a new
directory entry, an OS fact, not a read through the link); with only that time put back, the
fingerprint equals the one without the links. The spec's test does the same (`os.utime`, and on
macOS a placeholder for the folder's size).

Tests, SHA 9e738ec, command `uv run --no-sync --project . python -m pytest
skills/chantier/scripts/cli/tests/test_links.py skills/chantier/scripts/cli/tests/test_batch_end.py
skills/chantier/scripts/cli/tests/test_store_conformance.py skills/chantier/scripts/cli/tests/test_store_reads.py
skills/chantier/scripts/cli/tests/test_store_command_table.py -v -rs`: `161 passed, 38 skipped in
61.64s` (all skips `dedicated-branch backend: a later CR` or the backend's undeclared feature).
Among the passes, on both `folder` and `surface` stores, symlink and junction:
`test_a_read_through_a_link_out_of_the_root_answers_absent` (4 rels),
`test_a_scan_leaves_out_a_link_out_and_enters_no_link` (link out, dangling, 1000-name target, link
inside), `test_a_file_symlink_out_of_the_root_is_absent`,
`test_a_reading_pass_checks_again_in_the_next_pass`,
`test_every_method_refuses_a_path_outside_the_root` (`..`, absolute, drive, NUL keep the refusal),
`test_a_link_out_in_a_done_crs_scratch_never_stops_the_state[symlink|junction-False|True]`.

Note: `glob` through a link out answers `[]`, not `FileNotFoundError` as section 1's list says;
the same section's rule is "the answer the store already gives for a missing one", and `glob` of a
missing folder gives `[]` (as `Path.glob`). The PR states it under Autonomous decisions. Judged
consistent with the spec's rule; not a failure.

## Claim 2: writes keep the refusal

SHA 9e738ec, `probe.py` (excerpt):

```text
write write_text node_modules/x.md: refused: path must be inside the planning folder: 4-batch/3-done/527-.../work/scratch/b/node_modules/x.md (code 1)
write remove node_modules/x.md: refused: ... (code 1)
write make_folder node_modules/x.md: refused: ... (code 1)
(same for sym_out/x.md and file_out.js)
```

Code 1 is `EXIT_USAGE` (`core/errors.py:5`). Tests: `test_a_write_through_a_link_out_of_the_root_is_refused`
(every write, `move` both ways, `published`, `check_publish`; target tree unchanged) passed on
both stores, symlink and junction.

## Claim 3: the Griller's scan lists and touches nothing under a link

SHA 9e738ec, `probe.py` on the scratch CR folder `527-...` with the five links above:

```text
griller listing under work/scratch: [..., 'work/scratch/b/inner/t.md', 'work/scratch/b/keep.md', ...]
griller clean: new.md removed: True | target files after: 1000 True | links still there: True
```

No file of `node_modules`, `sym_out` or `in_link` listed; the cleanup removed the new file and
nothing in any target. Test `test_the_turns_folder_scan_lists_and_cleans_nothing_through_a_link[symlink|junction]` passed.

## Claim 4: the move of a CR to done removes its links, never their targets

SHA 9e738ec, `probe3.py` (`drop_links`, the move's cleanup, on the scratch CR folder):

```text
before: ['dangling', 'file_out.js', 'in_link', 'inner', 'keep.md', 'node_modules', 'sym_out']
drop_links -> []
after: ['inner', 'keep.md'] | inner/t.md: t | keep.md: k
targets: big 1000 files; nm/pkg/index.js: x
```

The real commands, on a prepared batch (the in-process CLI of `test_batch_end.py`, a full
repository and batch per case; no real batch of this surface could be merged):
`test_the_move_to_done_removes_the_crs_links_never_their_targets` passed for `merged`, `released`
and `abandon` x `symlink`, `junction`, and the refused-removal case (`remove_link` raising
`PermissionError`) on all three paths: the CR is recorded merged/abandoned in `3-done`, the link
is gone, `keep.md` and `sub/` stay, the target's `pkg/index.js` stays; refused: exit 0, exactly one
`link not removed: .../work/scratch/b/node_modules (... held ...)` line, the link kept; a link
made after the move is kept (`done_cr` returns `[]`); a CR with no link moves as before. Code read:
`done_cr`/`abandoned_cr` call `drop_links` only when `moving`, after `relocate`;
`remove_link` does `os.rmdir` for a Windows directory reparse point else `os.unlink`, never
`rmtree`; the lines reach the output in `orders_apply._merged` (`*lines[1:]`),
`driver._handback_locked` (`*kept`) and `orders_abandon.abandon` (`*kept`).
`test_store_reads.py` and `test_store_command_table.py` passed (structure tests stay true; the
spy gained `remove_link`).

## Claim 5: texts

SHA 9e738ec. `git diff origin/main...HEAD -- skills/chantier/scripts/cli/src` shows the corrected
docstrings: `PlanStore` (store/base.py), `guard`, `FolderStore._r`, `walk` (store/folder.py),
`inside` (core/files.py). Search `(symlink|junction|link) (out|that leaves)|symlinks? out|reparse`
(case-insensitive) over the worktree outside tests: no hit in `skills/chantier/references/`,
`AGENTS.md` or `docs/`; the hits are the new code's own docstrings and two unrelated
`hooks/register.test.tsx` comments (links out of the checkout in the pane). No card or doc
sentence became false.

## Claim 6: the PR description

SHA 9e738ec, `gh pr view 502 --json headRefOid,isDraft,body,statusCheckRollup`: head
`9e738ecdbb01513e82550265a699b3cd66d94c7c`, draft; checks `just check (ubuntu-latest)`,
`(macos-latest)`, `(windows-latest)`, `just scenario (ubuntu-latest)`, `just eval-dry-run
(ubuntu-latest)`: all SUCCESS. Its table, choices, known gaps and two autonomous decisions (glob's
`[]`; the tests in a new `test_links.py` because of the 400-line cap, the cases the specified ones)
match the code and the runs above. Its Test plan's "Verified at" and "CI green at" boxes are still
`<sha7>` placeholders (the Driver's to fill).

Long gate: waived for this CR (O-11, stack; validated by CR-546 per the brief), so none run here.

VERIFIED
