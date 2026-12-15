# CR-113 investigation (read only; worktree at ced5465-era code, 0.19.0 + OKF 0.3)

## Files and entry points
- `src/okf_schema/api.py`
  - `index_bundle` (l.613-718): loop over `dirs_with_md`; reads the file with `read_text` (l.689, 707), builds whole content via `_generate_index_content`, compares, writes with `write_text_keeping_newlines` (l.715).
  - `_parse_existing_index` (l.1388), `_generate_index_content` (l.1439-1557), `_extract_introduction` (l.1239), `_get_subdir_description` (l.1325; reads sub `index.md` l.1365 and calls `_extract_introduction`), `_get_concept_files` (1211), `_get_immediate_subdirs_with_content` (1225), `_LIST_ITEM_RE` (l.76).
  - `update_bundle` (l.937) calls `index_bundle(bundle)` and ignores `check`.
- `src/okf_schema/_internal/models.py` l.216: `IndexUpdate(path, action)` -> add `warnings: list[str] = field(default_factory=list)`.
- `src/okf_schema/cli.py` l.950 `index`: prints only the summary through `_echo` (hidden by `--quiet`); warnings must go through `click.echo(..., err=True)` outside `_echo`.
- `src/okf_schema/okfkb/cli.py` l.238-244: `update` counts actions; add the warning print there (also not tied to a `--quiet`).
- `src/okf_schema/_internal/utils.py`: `is_broken_link` (l.365), `_link_path_for_check` (355, private: anchor + unquote), `resolve_link`, `_is_external_link`. Reuse for section 4; the "folder with no concept at any depth" needs a new helper (`has_concept_files` counts index/log, so not usable, per spec).
- `src/okf_schema/_internal/yaml.py` l.37 `write_text_keeping_newlines`: collapses to one line ending (`\r\n` if file has any CRLF). Does not meet byte-exact rule.
- `src/okf_schema/projection.py` l.61 `LINKS_START` and `okfreq/core.py` l.2190: existing marker style to imitate; no code to share.

## Smallest change
1. Add constants `<!-- okf:index:start -->` / `end`, and a scanner that, line by line, tracks fenced code blocks (``` and ~~~, with length/closing rule) and records marker lines that are alone on their line outside fences; returns (start_span, end_span) or a problem code per the section 5 table (priority: lowest row wins; unclosed fence handled when markers are missing/hidden, but not when a complete zone precedes the unclosed block).
2. In `index_bundle`: read the file as bytes (`read_bytes().decode`) or `open(newline="")` so `\r\n`, mixed endings and a missing final newline survive; do splicing on the raw string; write with `write_bytes` (not `write_text_keeping_newlines`). Compare old vs new raw text for `unchanged`. Zone body line breaks: use the file's dominant/first ending for the new zone lines only (spec silent for mixed; decide: newline of the file at the splice point, else `\n`; test with CRLF, mixed, none).
3. Replace `_generate_index_content` by: `_render_zone(dir, bundle, schema_info, ...)` (entries + empty sentence + comments) and `_new_index(...)` (title/intro/frontmatter as today, then zone). Entry code (concepts, subdirs, summary logic, schema precedence) is reused unchanged; `preserved` descriptions now come from the zone text only (parse inside the zone, not whole file).
4. State machine (section 3): missing, empty body, generated-form detector (title, optional intro without heading/list, one `- ` list to EOF with the two exact item forms; root-only empty sentence), else append at the end after one blank line. Generated detection must run on text without frontmatter, with frontmatter kept in place.
5. Warnings (section 4): parse list items outside zone, outside fences and HTML comments, first link only; classify; collect in `IndexUpdate.warnings`; section 5 warnings give action `skipped`. Folder with nothing to list: only update if zone exists or list is replaceable, else `continue` (no update record, as today); skipped-with-markers there still warns.
6. `_extract_introduction`: stop at the start comment line too.
7. CLI: print warnings on stderr as `Warning: <path>: ...` for each update, regardless of `--quiet`; same in `okfkb update`.

## Risks
- Line endings: `read_text` (universal newlines) at l.689/707 and `write_text_keeping_newlines` both normalise; must be bypassed for the splice, or tests 3 fail. `_get_subdir_description` read (l.1365) is fine (reads only).
- Root frontmatter: today kept only for the root and re-serialised via `strip()` plus `---`; now frontmatter anywhere is plain text. Byte-exact needs no re-serialisation. Note: today's `extract_frontmatter` is still needed for the generated-form detector and new-index creation (root only: "empty body, frontmatter or not" applies to any folder).
- Warning path in messages is the bundle-relative `index.md` path (`tables/index.md`), root is `index.md`.
- Order: parent zone summary reads the child's index intro; root is processed before subfolders (`sorted(dirs_with_md)`), existing behaviour keeps (section 6).
- Existing tests that pre-write a parent entry (`test_index_bundle_preserves_existing_descriptions` l.1072, `..._recomputes_a_damaged_summary` l.1503, `..._drops_entry_of_a_folder_without_markdown` l.1533, no_schema_info_preserves_existing l.1278, issue_57 l.1413, damaged summaries 1514-1603, `_parse_existing_index` tests l.1138/1148, `_generate_index_content_empty` l.1128) must be rewritten to use a zone; all private-helper tests change.
- Fixture tests l.977 and l.1063 run `index_bundle` on `tests/fixtures/bundle/valid` itself (would now be modified/left dirty): switch to `shutil.copytree` into `tmp_path`. Other test files call index_bundle (test_integration 4, test_edge_cases 4, test_okf03_rules 3, test_cli_*), to be checked for reliance on rewriting.
- Examples: nine indexes (ai-llm, okfkb-hw) regenerate via `just refresh-all-examples`; generated form qualifies for replacement only if exact (verify with the new detector, including any `README.md` lines).
- Skipped-file semantics: `skipped` is already counted in both CLI summaries, no change in counters.
- Searching for old values: no size/threshold changes; version note `versionchanged:: 0.20.0` (current notes mention 0.19.0; `yaml.py` already uses 0.20.0).
- `check` in `update_bundle` is ignored by `index_bundle` (out of scope; do not rely on it, but warnings will also print under `--check`).

## Questions for the user
None. (Spec leaves one detail: line ending of newly written zone lines in a mixed-ending file; proposed: use the ending found at the start comment, or the file's first ending when there is no zone; document in tests.)

## Evidence plan
Kind: CLI/file behaviour change, no UI, no screenshot.
- Before/after: on a scratch copy of the "Today" bundle (tables/a.md, b.md, sub/s.md), run `okf-schema index` at the base branch and at the head; capture the two `index.md` files (diff) and stderr warnings. Put raw logs in `evidence/` (via the project's capture technique; no home folder or username in paths).
- Tests: new tests in `tests/test_api.py`, `tests/test_cli_remaining.py`, `tests/test_kb_cli.py`, `tests/test_acceptance_core.py`, byte-level comparisons; `just preflight` output (long gate).
- Shipped examples: `just refresh-all-examples` twice; show git diff once, none the second time.
- Not showable: behaviour on host-specific line-ending handling beyond CI's matrix (spec says host independent); `okfkb update --check/--diff` writes (out of scope).
