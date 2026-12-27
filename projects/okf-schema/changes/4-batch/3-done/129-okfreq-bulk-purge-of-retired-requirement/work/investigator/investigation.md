# CR-129 okfreq purge: investigation
Smallest change: a new `src/okf_schema/okfreq/purge.py` (read-only plan, then apply) that imports `move.py`'s helpers where
they are (`_mapping_target` takes a name prefix, `_cited` accepts a purge plan), a thin `purge` command in `cli.py`,
SwRS-OKFSCHEMA-OKFREQ-025, `tests/test_okfreq_purge.py` and spec sections 8 to 10. No new dependency, no change of behaviour elsewhere.
Questions for the user: none.
R1 Command lists and counts pinned by tests: boundary table 15 to 16, showcase outcomes 19 to 20.
R2 Null in the mapping file: the library writes `ID:`, not `ID: null`, and overriding its representer is process-wide.
R3 `move`'s reference finder misses references to a file that is not renamed.
R4 Re-projecting a requirement that stays can change more than `derived_by` and `supersedes`.
R5 Killed run: the replacement lookup returns nothing for an already deleted file.
R6 `move`'s tests patch names inside `move.py`: relocating its write and restore code breaks them (C25).
R7 Scale (C21): no file read or per-file pass per purged ID.
R8 Local gates on Windows: do not commit the example's diagram SVG; the Linux half of C20 shows in CI only.

## Base

Worktree head is `c8af681`, rebased onto `origin/main` on 2026-12-27 at 11:32. Its tree is identical to `63b7f56`
(CR-128's head), so the CR is no longer stacked.

## Files and entry points

Code (`src/okf_schema/okfreq/`):

- `purge.py`, new: `plan_purge`, `apply_purge`.
- `cli.py`: command beside `move` / `retire`, with `--scope --mapping --path --yes` and the `@implements_req` marker.
  `_HelpGroup.invoke` (line 76) already turns `RequirementError` into stderr and exit 1, and the boundary refusal into exit 2.
- `move.py`, reused: `_id_regex`, `_scalars`, `_destinations`, `_as_scanned`, `_scan_markers`, `_cited`,
  `_project_files`, `_mapping_target`, `_write`, `_create`, `_remove`, `_restore`, `_discard`, and the
  backup / restore / check shape of `apply_move`.
- `core.py`, reused: `load_config`, `load_requirements`, `lifecycle_field`, `_find_scope`, `_replacements`,
  `_supersession_cycles` (give it the `superseded_by` edges only), `_config_with_retired`, `_with_log_entry`,
  `_render_frontmatter`, `requirement_projector`, `marker_scan`, `natural_key`.
  Do not use `RETIRED_LIFECYCLES`: it holds `archived`, which purge never takes.
- `trace_compare.py`: `compare_traces` already takes a `None` target. No change.

Tests and requirements:

- `tests/test_okfreq_purge.py`, new; the helpers of `tests/test_okfreq_move.py` (lines 101 to 240, 1106, 1293) are the model.
- `requirements/config.yml`: add it to `scopes.okfreq.test_dirs`. New SwRS through `okfreq new swrs` (next free number
  is 025), then indexes, `tiers/log.md`. This repository has no superseded or deprecated requirement (C18).
- `examples/okfreq-examples/showcase.py` (outcome `purge_retired`), its README, `tests/test_examples.py:40`.

Docs, skills, shipped data: the files of spec sections 8 and 9, plus the two command lists of R1. No screenshot
guideline. CI `preflight` (Ubuntu, 3.12 and 3.13) and `cross-platform` (Windows) both run `just preflight`, so a new
test file needs no CI edit.

## Risks

### R1 Command lists and counts pinned by tests
`purge` loads requirements, so a link leaving `tiers/` must refuse it. Add it to `OKFREQ_COMMANDS`
(`tests/test_okfreq_boundary.py:160`), to the table row of `docs/spec/okf-rec.md:479` and change
`assert len(commands) == 15` (`tests/test_public_specs.py:1104`) to 16. The list at
`docs/source/reference/okfreq-cli.md:70-72` needs it too. Spec section 8 names neither list.
`tests/test_examples.py:40` asserts 19 showcase outcomes.

### R2 Null in the mapping file
Checked with `ruamel.yaml`: a `None` value is written `SwRS-C:`, and with a comment `SwRS-D:  # also replaced by X`.
The spec shows `: null`. `representer.add_representer` changes the class for the whole process, so it would also touch
frontmatter dumps. Use a representer subclass local to purge, or write the lines directly. `_mapping_bytes` of `move`
handles neither `None` nor comments; leave it unchanged.

### R3 `move`'s reference finder
`_Requirements.path_value` returns `None` when the new path equals the old one. Passing `{old: same file}` therefore
hides `superseded_by` paths and body links to a purged file. Give it a different target, or detect links in `purge.py`.
`_Edit.olds` / `authored` separate authored from generated fields. `_scan_markers` returns edits, not `(file, line, id)`,
and with `{id: id}` its problem list is meaningless. `_cited` must be told to skip the purged files and the
`derived_by`, `supersedes` and Links spans.

### R4 Re-projection
`requirement_projector` also derives `status` and `verified`, and `move` restores one newline style per file. On a
stale or mixed-newline requirement, purge would change more than the two generated fields. Follow `move` (the "writing
rules of move") and test C12 on a generated bundle. Never recompute `derived_by` / `supersedes` as `update_coverage`
does: only remove purged IDs, and keep `[]` for an emptied list. Include a requirement whose Links section alone names
a purged ID, as `move` does (`stale`).

### R5 Killed run
`_replacements` resolves `superseded_by` by file; a deleted target gives no main ID. Take the ID from the file name of
the value and accept it only if `retired_ids` lists it; otherwise the refusal of section 6.

### R6 Shared code
`move`'s tests patch `move_module._write`, `_create`, `_remove`, `_put_back`, `compare_traces` and `shutil.which`.
Keep these in `move.py`. Purge's failure tests patch the names where `purge.py` looks them up.

### R7 Scale
C21 compares open counts between 1 and 672 retired requirements. Build one `_id_regex` for all IDs, run each scan once.

### R8 Local gates
Use `--python 3.12`. `just preflight` reformats, refreshes examples and the changelog. The justfile says
`requirements-use-case-diagram.svg` is byte-exact on Linux only. The showcase test needs Chromium (`just dev`).

## Evidence plan

Kind of change: a new CLI command (text output, exit code, files written and deleted). Nothing graphical, no image.

Before: `okfreq purge` on the prepared project exits 2 (no such command), and by hand only one draft at a time can be
retired. After: command transcripts, byte snapshots of the project and `okfreq trace --json` compared by
`okfreq trace-compare`, plus `tests/test_okfreq_purge.py` and `just preflight`.

Scratch folders, under `work/scratch/` (disposable projects, one per line):

| Folder | Shows |
|---|---|
| `before/` | the command is absent on the base |
| `demo/` | C1 to C7, C12 to C14: preview of section 5, snapshot unchanged, `--yes`, log, mapping, gates, trace compare |
| `refusals/` | C8 to C11, C15, C27, C29: exact stderr, exit 1, snapshot unchanged |
| `c19-default/`, `c19-custom/` | the C19 matrix below |
| `c20-windows/` | the Windows row of C20 |
| `c21-scale/` | 1336 requirements, 672 retired: open counts equal to the one-retired run |
| `c28-killed/` | chain A, B, C left half done; second run; first mapping unchanged |
| `c23-installed/` | `okfreq install-skills`: the procedure reads without `docs/` or `src/` |

C19 (each cell by test, one transcript per column):

| Retired requirement | default field `req_lifecycle`, default keywords | custom `lifecycle.field`, custom keywords |
|---|---|---|
| superseded or deprecated, no marker | purged | purged |
| with a marker, each of the three verbs | refused, file and line | refused, file and line |
| marker with a verb its folder does not count | refused | refused |
| custom value `archived` | kept | kept |

C20 (failure of section 7: exit 1, "Nothing was changed.", same bytes, no temporary folder left):

| System | Cause | Where it runs |
|---|---|---|
| Windows | requirement file held open (a Python `open` blocks deletion); read-only file as a second case | this host and CI `cross-platform` |
| Linux | folder without write permission; skipped as root, then an injected `_remove` failure | CI `preflight` only |

C16 and C17 use injected failures at each step (settings, mapping, requirement, log, deletion), a failed trace check
and Ctrl-C. C24: `just refresh-okfreq-examples` twice, second run without diff. C25: `tests/test_okfreq_move.py` and
the retire tests unmodified and green.

Transcripts kept in the CR folder must not hold the home path: `okfreq init` prints an absolute path and the
"Restore ... from COPY" line names the temporary folder. Replace them with `<project>` / `<temp>`.

Cannot be shown: a process really killed mid-write (its state is built by hand, C28), Linux behaviour from this host
(CI only), macOS (its job never blocks).
