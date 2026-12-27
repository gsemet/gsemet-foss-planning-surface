# CR-128 investigation (base 74cae2f)
Smallest change: new `okfreq/move.py` (read-only plan of text-span edits, then apply with backup), a thin `move` command,
four helpers cut out of `core.py` (scope/ID allocation, marker pattern and file walk, retired_ids edit, log append),
the mapping reader and `compare_traces` of `trace_compare.py` reused, then the docs, skills, guideline, showcase, SwRS-022, tests.
open: no question for the user. Risks:
- R1 path values need path rewriting before ID substitution
- R2 re-serialising frontmatter breaks "differ only by" and the listed line numbers
- R3 marker rewrite must see what `marker_scan` sees, on exact bytes
- R4 `_atomic_write` changes line endings and mode of a moved requirement
- R5 restore must survive read-only files and Ctrl-C
- R6 one file reached by two roles (bundle inside a scanned folder)
- R7 reused readers give the wrong message for an empty `--from` file
- R8 base lacks CR-126; CR-127 touches the same files

## Files and entry points
Code (`src/okf_schema/okfreq/`):
- `move.py` (new, `@implements_req SwRS-OKFSCHEMA-OKFREQ-022`; `source_dirs` of okfreq already covers it): `plan_move(root, moves, mapping)` reads only and returns, per real path, the new bytes, plus creations, removals, refusals and the report; `apply_move(plan)`. A few named write functions, so that C13 can fail each step.
- `cli.py`: `okfreq move` next to `trace-compare` (line 560). `RequirementError` already exits 1 in `_HelpGroup.invoke`; reuse `_UnusableInput` (exit 2, line 549) for the `--from` table; `click.Path(exists=True, dir_okay=False)` for `--from`.
- `core.py`:
  - `create_requirement` (1862-1912): cut out "scope name, scope config, token, number, folder". `new` keeps accepting an unknown scope; only `move` refuses it. `_next_number` gets existing + retired + already given.
  - `marker_scan` (2207-2269): cut out the compiled pattern and the walk of scope files. The walk for `move` ignores the source/test kind (all three verbs are rewritten).
  - `retire_requirement` (2036-2050): cut out the round-trip `retired_ids` append.
  - `_log_retirement` (1926): split into "append this entry under this date"; `today` is computed once for log and mapping name.
- `trace_compare.py`: `_json_pairs`, `_yaml_pairs`, `compare_traces`, `Comparison.summary`, `read_mapping` (C9). Only change: a `_not_a_mapping` subclass of `TraceCompareError`, so that `move` can reword it.
- Reused as they are: `load_requirements`, `owner_policy`, `lifecycle_field`, `_id_pattern`, `requirement_projector` (create it after the new files exist: it caches stems and titles), `resolve_path_value`, `slash_path`, `_split_blocks`, `_render_frontmatter` (for `scope` only). Index block delimiters: `navigation.py` 25-26.

Order in apply: backup to `okfreq-move-*`, `retired_ids`, new files, other files, markers, removals, log, mapping, projection, then check (`marker_scan` compared with `compare_traces`, plus no old ID left in `load_requirements`).

Elsewhere: the files of spec sections 6-8; `showcase.py` (one outcome) with `examples/okfreq-examples/README.md`; `requirements/config.yml` `test_dirs`; regenerated guideline copies (`okfreq init --force`, `just refresh-okfreq-examples`). Passages to reword: `skills/okfreq-gardening/SKILL.md:53`, `skills/okfreq/SKILL.md:152` and `:335`, `operations.md:393-405`, `docs/spec/okf-rec.md:98` and `:537`, `docs/source/specifications/okf-rec.md:94`, `okfreq-cli.md:22`, `okfreq-frontmatter.md:13`, `okfreq-configuration.md:87`, tutorial `:198`, guideline "Identities" (line 70). The new command row also goes in the `okfreq-cli.md` table. `okfreq/__init__.py` exports nothing more.

Design points the spec leaves to the code:
- Bulk preview: one block per moved requirement, then one shared "Requirements that name it" (non-moved), "Markers", "Cited elsewhere".
- Comments in requirement frontmatter: leave them (spec: comments stay); they then show under "Cited elsewhere", as do `external_id`/`external_url` and web addresses.

## Risks
**R1.** `superseded_by` and schema path fields (`x-okf-link` `document-relative`, `path-field`, `bundle-relative`, `bundle-relative-stem`, `project-relative`) in every requirement, not only moved ones: an ID substitution alone renames the file and keeps the old folder. Resolve each value first, rewrite it as a path (same form), then substitute IDs in the remaining text. Same for body links: inline, reference definitions, `<...>`, `#fragment`, percent-encoding, targets outside `tiers/` (`resolve_path_value` returns None for those, so compute them with `os.path` in `move`).

**R2.** `rewrite_frontmatter` re-dumps a whole key block (long texts may refold). Substituting on the raw text, skipping the `external_id` and `external_url` blocks and URL spans, meets C2. Keeping every edit as a span of the original also gives "Cited elsewhere" its `file:line` (every ID match outside an edit span; Links sections and generated index blocks excluded). One `re.sub` pass, boundaries `[A-Za-z0-9_-]`, longest ID first.

**R3.** `marker_scan` reads with universal newlines and `errors="ignore"`, and `\s+` may cross a line, so no per-line rewrite. Decode with `surrogateescape`, match on a same-length view where a lone `\r` is `\n`, splice the identifier span into the original. It does not see a marker on the first line of a file with a BOM (U+FEFF is not `\s`): such an ID is listed, not rewritten. A marker touching an invalid byte differs too: the trace check then fails and restores. With a custom `id_pattern` without an end boundary, `marker_scan` counts `SwRS-A-0010` for `SwRS-A-001`; "whole IDs only" wins and the check fails cleanly.

**R4.** `_atomic_write` takes line endings from the destination, so the new file of a CRLF requirement comes out LF; `mkstemp` also gives mode 0600 on POSIX. Carry the old file's newline and mode to the new one. Source and test files: write in place (keeps mode, links), never with `_atomic_write`.

**R5.** Restore in place from `shutil.copy2` copies, skip files already equal to their copy (a read-only file that never changed must not be reported), catch `BaseException`, and hold back a second Ctrl-C while restoring.

**R6.** With `source_dirs: [.]` a requirement, `tiers/log.md`, `config.yml` or a mapping is also a scanned file: keep one planned content per real path, never rewrite `log.md` or `mappings/`.

**R7.** An empty or comment-only YAML composes to None ("not a mapping", exit 2) and an empty JSON file is "cannot be read" (exit 2); the spec wants "names no requirement to move" (exit 1). Test for emptiness before parsing.

**R8.** The branch sits on CR-125, not on CR-126 (`de93a04`), which changes the shipped guideline and its copies, `operations.md`, `SwRS-...-002`, `core.py`, `cli.py`, two docs pages: expect conflicts at rebase, and regenerate copies rather than merge them. CR-127 (parallel) also adds a showcase outcome: `tests/test_examples.py:39` asserts `len(outcomes) == 15`, 16 here, 17 once both are in (no other copy of the count found). Also shared: `core.py`, `tiers/log.md`.

**Also.** In `tests/test_okfreq_move.py`, keep fixture marker lines off line start, or this repository's own trace reads them as unknown IDs.

## Evidence plan
Kind: a new CLI command and its documentation; text output, nothing graphical. No screenshot guideline in the project rules: text transcripts in `evidence/`, with home-folder paths removed.

Before (base): `okfreq move` is an unknown command (exit 2); today's way (`new` + `supersede`) leaves a superseded file.

After, run with Python 3.12 (`uv run --python 3.12`, `UV_PYTHON=3.12` for `just`):
1. Disposable demo project under `work/scratch/`: preview, `git status` empty, `--yes`, `git diff --stat` and the moved file's diff, log entry, mapping file, one refusal, one unusable `--from` (exit 2).
2. C17 on a clone of the head in `work/scratch/`: move `SwRS-OKFSCHEMA-CORE-010` to `okfreq`; counts per file of old and new ID before and after (at 74cae2f: 2 `@implements_req` in 2 files, 26 `@tests_req` in 4, as the spec says), trace check OK, the feature-coverage row listed, the worktree unchanged.
3. C1-C16, C23-C26: `tests/test_okfreq_move.py`. C21: `new`/`retire` tests unedited against the base and green. C18, C27: text search plus the three shipped-file test modules. C19: `okfreq install-skills` into a scratch folder. C20: `just refresh-okfreq-examples` twice, no diff the second time. C22: `just preflight`, generated diffs reviewed.

Cannot be shown before the PR targets `main`: the Linux cases of C15 (executable bit, LF/CRLF on Linux) and the Windows CI job, because this host has no Linux (WSL absent) and CI runs only for pull requests against `main`. Symlink cases run here only if Windows allows links. A process killed from outside: documented limit, not tested. macOS never blocks.
